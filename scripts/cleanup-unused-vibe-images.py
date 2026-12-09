#!/usr/bin/env python3
"""Remove explicit unused Vibe image IDs only; dry-run unless --execute.

Never prune Docker globally, remove containers, use force, or infer ownership
merely from an absent tag. Recheck all container references before each remove.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import re

spec = importlib.util.spec_from_file_location('vibe_recreate', Path(__file__).with_name('recreate-unraid-test-container.py'))
recreate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(recreate)

SOURCE = 'https://github.com/opensagetv-vibe/opensagetv-vibe-container'
NAME = 'sagetv-vibe-server-u26-gpu-j11'


def positively_owned(image):
    tags = [tag for tag in image.get('RepoTags') or [] if tag != '<none>:<none>']
    labels = image.get('Config', {}).get('Labels') or {}
    digests = image.get('RepoDigests') or []
    return (recreate.image_is_vibe_owned(image)
            and (bool(tags) or labels.get('org.opencontainers.image.source') == SOURCE)
            and all(digest.startswith('ghcr.io/opensagetv-vibe/opensagetv-vibe-server@') for digest in digests))


def container_inventory():
    ids = recreate.run('docker', 'ps', '--all', '--quiet', '--no-trunc').stdout.split()
    return json.loads(recreate.run('docker', 'inspect', *ids).stdout) if ids else []


def cleanup(image_ids, expected_ip, execute=False):
    active = recreate.wait_stably_healthy(NAME, expected_ip, 0)
    record = {'execute': execute, 'activeId': active['Id'], 'activeImage': active['Image'],
              'activeStartedAt': active['State']['StartedAt'], 'images': []}
    for image_id in image_ids:
        if not re.fullmatch(r'sha256:[a-f0-9]{64}', image_id):
            raise ValueError('Require full immutable sha256 image IDs')
        image = json.loads(recreate.run('docker', 'image', 'inspect', image_id).stdout)[0]
        if image['Id'] != image_id or not positively_owned(image):
            raise RuntimeError('Image ownership is not exclusively Vibe: ' + image_id)
        if image_id == active['Image'] or any(item['Image'] == image_id for item in container_inventory()):
            raise RuntimeError('Image is referenced by a running or stopped container: ' + image_id)
        row = {'id': image_id, 'tags': image.get('RepoTags') or [], 'virtualBytes': image['Size']}
        if execute:
            # No force: Docker also rejects a concurrent new reference or
            # dependent child. Shared layers remain in use by active images.
            row['removal'] = recreate.run('docker', 'image', 'rm', image_id).stdout.strip()
        record['images'].append(row)
    after = recreate.wait_stably_healthy(NAME, expected_ip, 0)
    if after['Id'] != record['activeId'] or after['Image'] != record['activeImage'] or after['State']['StartedAt'] != record['activeStartedAt']:
        raise RuntimeError('Active container identity changed during cleanup')
    record['activeUnchangedHealthy'] = True
    return record


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image', action='append', required=True)
    parser.add_argument('--expected-ip', required=True)
    parser.add_argument('--execute', action='store_true')
    args = parser.parse_args()
    print(json.dumps(cleanup(args.image, args.expected_ip, args.execute), indent=2))
