import importlib.util
import json
from pathlib import Path
import subprocess
import unittest
from unittest import mock

spec = importlib.util.spec_from_file_location('cleanup_images', Path(__file__).resolve().parents[1] / 'scripts/cleanup-unused-vibe-images.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class CleanupTests(unittest.TestCase):
    def test_untagged_requires_positive_source(self):
        self.assertFalse(module.positively_owned({'RepoTags': []}))
        self.assertTrue(module.positively_owned({'RepoTags': [], 'Config': {'Labels': {'org.opencontainers.image.source': module.SOURCE}}}))

    def test_conflicting_tag_or_digest_refuses_even_with_source(self):
        for extra in ({'RepoTags': ['unrelated:latest']}, {'RepoDigests': ['unrelated@sha256:abc']}):
            self.assertFalse(module.positively_owned({'Config': {'Labels': {'org.opencontainers.image.source': module.SOURCE}}, **extra}))

    def test_tagged_vibe_is_positive(self):
        self.assertTrue(module.positively_owned({'RepoTags': ['ghcr.io/opensagetv-vibe/opensagetv-vibe-server:old']}))

    def run_cleanup(self, execute=False, referenced=False, image_id=None):
        candidate = 'sha256:' + 'a' * 64
        active = {'Id': 'container', 'Image': 'sha256:' + 'b' * 64, 'State': {'StartedAt': 'unchanged'}}
        image = {'Id': candidate, 'RepoTags': ['ghcr.io/opensagetv-vibe/opensagetv-vibe-server:old'], 'Size': 100}
        def run(*args):
            return subprocess.CompletedProcess(args, 0, stdout=json.dumps([image]) if args[1:3] == ('image', 'inspect') else 'deleted', stderr='')
        with mock.patch.object(module.recreate, 'wait_stably_healthy', return_value=active), mock.patch.object(module, 'container_inventory', return_value=[{'Image': candidate}] if referenced else []), mock.patch.object(module.recreate, 'run', side_effect=run) as runner:
            result = module.cleanup([image_id or candidate], '192.0.2.1', execute)
            removed = any(call.args[1:3] == ('image', 'rm') for call in runner.call_args_list)
            self.assertEqual(execute, removed)
            return result

    def test_dry_run_never_removes(self):
        self.assertTrue(self.run_cleanup()['activeUnchangedHealthy'])

    def test_execute_removes_only_exact_id_without_force(self):
        self.assertTrue(self.run_cleanup(execute=True)['activeUnchangedHealthy'])

    def test_stopped_references_also_refuse(self):
        with self.assertRaisesRegex(RuntimeError, 'referenced'):
            self.run_cleanup(execute=True, referenced=True)

    def test_tags_and_short_ids_are_not_deletion_targets(self):
        with self.assertRaises(ValueError):
            self.run_cleanup(execute=True, image_id='old:latest')


if __name__ == '__main__':
    unittest.main()
