"""Explicit .232 stock commissioning: strict SSH, verified image, clean appdata.

No application plugin is seeded. Use the normal SageTV manager after startup.
First deployment requires separate stock appdata. A live stock update requires
explicit resume and two fresh independently idle activity checks. Never infer
idle from a failed MCP request. Credentials stay in the ignored shared TOML.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shlex
import tomllib
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
NAME = 'sagetv-vibe-server-u26-gpu-j11'
TAG = 'ghcr.io/opensagetv-vibe/opensagetv-vibe-server:u26-gpu-j11-stock'
APPDATA = '/mnt/user/appdata/sagetv-stock-u26-gpu-j11'
REMOTE = '/mnt/user/appdata/docker-images/stock-9.2.17-u26'


def verified_idle(server):
    """Fail closed on unavailable activity; never infer idle from zero UIs."""
    request = urllib.request.Request(server['core_mcp_base_url'] + '/v1/control',
        data=urllib.parse.urlencode({'action': 'server.activity'}).encode(),
        headers={'Authorization': 'Bearer ' + server['core_mcp_token']})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(request, timeout=10) as response:
        value = json.load(response)
    if value.get('ok') is not True or value.get('safeToRestart') is not True or any(
            type(value.get(key)) is not int or value[key] != 0
            for key in ('recordingCount', 'uiContextCount', 'connectedClientCount')):
        raise RuntimeError('Activity is unknown or not independently idle; no restart')
    return value


def main():
    import paramiko
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, required=True)
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--resume-stock-appdata', action='store_true')
    parser.add_argument('--bootstrap-restart', action='store_true',
                        help='deprecated compatibility flag; never bypasses the live activity guard')
    args = parser.parse_args()
    server = tomllib.loads(args.config.read_text())['servers']['vibe']
    assert server['address'] == '192.168.10.232' and server['unraid_container_name'] == NAME
    archive = ROOT/'output/releases/stock-9.2.17-u26/images/sagetv-stock-u26-gpu-j11.tar.gz'
    expected = archive.with_suffix(archive.suffix+'.sha256').read_text().split()[0]
    with archive.open('rb') as stream:
        assert hashlib.file_digest(stream, 'sha256').hexdigest() == expected
    client = paramiko.SSHClient()
    client.load_system_host_keys()
    client.load_host_keys(str(Path.home()/'.ssh/known_hosts'))
    client.set_missing_host_key_policy(paramiko.RejectPolicy())
    client.connect(server['unraid_host'], port=server['unraid_ssh_port'],
                   username=server['unraid_ssh_username'], password=server['unraid_ssh_password'],
                   timeout=15, look_for_keys=False, allow_agent=False)
    try:
        def run(command, timeout=60, stream=False):
            _, stdout, stderr = client.exec_command(command, timeout=timeout)
            data = ''
            for line in stdout:
                data += line
                if stream: print(line, end='', flush=True)
            error = stderr.read().decode()
            if stdout.channel.recv_exit_status() != 0:
                raise RuntimeError(error or data[-2000:])
            return data
        prior = json.loads(run('docker inspect '+NAME))[0]
        live = prior['State']['Status'] not in ('exited', 'created')
        if live:
            assert args.resume_stock_appdata, 'Live stock update requires explicit resume'
            assert prior['Config']['Labels']['org.opensagetv.vibe.core.flavor']=='stock'
            print('Fresh authoritative activity guard: ' + json.dumps(verified_idle(server)), flush=True)
        configured = (prior['NetworkSettings']['Networks']['br0'].get('IPAMConfig') or {}).get('IPv4Address')
        assert configured == '192.168.10.232'
        print(json.dumps({'mode': 'execute' if args.execute else 'dry-run', 'oldState': prior['State']['Status'],
                          'oldImage': prior['Image'], 'targetImage': TAG, 'newAppdata': APPDATA,
                          'archiveSha256': expected, 'migratingUserData': False}), flush=True)
        if not args.execute: return
        # These are exact owned package/history targets, not server appdata or
        # a database/configuration migration. The helper enforces empty appdata.
        run('mkdir -p '+shlex.quote(REMOTE))
        with client.open_sftp() as sftp:
            for source in (archive, archive.with_suffix(archive.suffix+'.sha256'),
                           ROOT/'scripts/recreate-unraid-test-container.py'):
                target = REMOTE+'/'+source.name
                try:
                    remote_digest = run('sha256sum '+shlex.quote(target)).split()[0]
                except RuntimeError:
                    remote_digest = ''
                with source.open('rb') as stream:
                    local_digest = hashlib.file_digest(stream, 'sha256').hexdigest()
                if remote_digest != local_digest:
                    sftp.put(str(source), target)
                assert run('sha256sum '+shlex.quote(target)).split()[0] == local_digest
        run('cd '+shlex.quote(REMOTE)+' && sha256sum -c '+shlex.quote(archive.name+'.sha256'))
        run('docker load --input '+shlex.quote(REMOTE+'/'+archive.name), timeout=180, stream=True)
        image = json.loads(run('docker image inspect '+TAG))[0]
        labels = image['Config']['Labels']
        pin = json.loads((ROOT/'config/stock-core.json').read_text())
        assert labels['org.opensagetv.vibe.core.flavor'] == 'stock'
        assert labels['org.opensagetv.vibe.core.jar.sha256'] == pin['sage_jar_sha256']
        command = ['python3', REMOTE+'/recreate-unraid-test-container.py', '--container', NAME,
                   '--image', TAG, '--expected-ip', '192.168.10.232', '--allow-stopped',
                   '--stock-appdata', APPDATA, '--backup-dir', REMOTE+'/history',
                   '--verification-soak-seconds', '45', '--health-timeout', '900']
        if args.resume_stock_appdata:
            command.append('--resume-stock-appdata')
        # Upload/load may take minutes. Recheck immediately before interruption,
        # not just before staging, and never fall back to UNKNOWN bootstrap once
        # this deployment has the supported activity plugin.
        if live:
            print('Pre-replacement activity guard: ' + json.dumps(verified_idle(server)), flush=True)
        run(shlex.join(command), timeout=1050, stream=True)
        final = json.loads(run('docker inspect '+NAME))[0]
        assert final['State']['Health']['Status'] == 'healthy'
        assert final['NetworkSettings']['Networks']['br0']['IPAddress'] == '192.168.10.232'
        assert final['HostConfig']['Privileged'] is False
        assert any(m['Source'] == APPDATA and m['Destination'] == '/opt/sagetv' for m in final['Mounts'])
        print('PASS: stock232 base deployed; existing manager-owned plugins preserved' if args.resume_stock_appdata
              else 'PASS: stock232 base deployed; real plugin installation/configuration remains required', flush=True)
    finally:
        client.close()


if __name__ == '__main__':
    main()
