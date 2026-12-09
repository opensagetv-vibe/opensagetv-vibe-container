"""Read-only commissioned225 inventory; strict persisted SSH trust, no secrets."""
import argparse
import base64
import json
from pathlib import Path
import urllib.parse
import urllib.request

import paramiko

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    cfg = json.loads((ROOT/'config/ubuntu225.local.json').read_text())
    if cfg['host'] != '192.168.10.225':
        raise RuntimeError('Exact commissioned Ubuntu host required')
    client = paramiko.SSHClient()
    client.load_host_keys(str(ROOT/'config/ssh_known_hosts.local'))
    client.set_missing_host_key_policy(paramiko.RejectPolicy())
    client.connect(cfg['host'], username=cfg['username'], password=cfg['password'],
                   look_for_keys=False, allow_agent=False, timeout=12)
    def run(command):
        _, out, err = client.exec_command(command, timeout=30)
        result = out.read().decode()
        error = err.read().decode()
        if out.channel.recv_exit_status():
            raise RuntimeError('Read-only inventory failed: '+error[:200])
        return result
    try:
        name='sagetvopen-sagetv-server-java11-gpu'
        container = json.loads(run('docker inspect '+name))[0]
        stock = run('docker exec -w /opt/sagetv/server '+name+' '
                    'sha256sum -c .sagetv-gpu-stock/protected.sha256')
        if stock.count(': OK') != 20:
            raise RuntimeError('Expected twenty protected stock checks')
        plugins = run("grep -E '^sagetv_core_plugins/[^/]+/(version|enabled)=' "
                      '/srv/sagetv225/appdata/server/Sage.properties')
        settings = run("grep -E '^seeker/(video_storage|default_linux_recording_paths|disable_intelligent_recording)=' "
                       '/srv/sagetv225/appdata/server/Sage.properties')
        processes = run('docker exec '+name+' ps -eo comm')
        report = dict(host=cfg['host'], bootId=run('cat /proc/sys/kernel/random/boot_id').strip(),
            image=container['Image'], state=container['State']['Status'],
            health=container['State'].get('Health', {}).get('Status', 'unknown'),
            privileged=container['HostConfig']['Privileged'],
            mounts=[dict(source=m['Source'], target=m['Destination'], writable=m['RW'])
                    for m in container['Mounts']],
            protectedStockFiles=20, stockReference='installed .sagetv-gpu-stock/protected.sha256',
            installedStockRelease=json.loads(run('docker exec -w /opt/sagetv/server '+name+' cat .sagetv-gpu-stock/release.json')),
            plugins=plugins.splitlines(), storage=settings.splitlines(),
            encoderProcesses=[p for p in processes.splitlines()
                              if p.strip() in ['ffmpeg', 'ffmpeg.real', 'SageTVTranscoder']],
            service=run('systemctl is-enabled sagetv225; systemctl is-active sagetv225').splitlines(),
            packages=run("dpkg-query -W -f='${Package} ${Version}\\n' docker-ce docker-compose-plugin "
                         'cifs-utils mesa-va-drivers nvidia-container-toolkit').splitlines(),
            hostDriver=run("lspci -nnk | sed -n '/VGA compatible controller/,+3p'").splitlines(),
            gpuQualification='Physical vendor pipeline/playback gates are not established by this read-only inventory')
        req = urllib.request.Request('http://192.168.10.225:8270/v1/control',
              data=urllib.parse.urlencode({'action': 'server.activity'}).encode(),
              headers={'Authorization': 'Bearer '+cfg['core_mcp_token']})
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=10) as reply:
            report['activity'] = json.load(reply)
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open('http://192.168.10.225:31910/v1/capabilities', timeout=10) as reply:
            report['providerCapabilities'] = json.load(reply)
        auth = base64.b64encode((cfg['web_username']+':'+cfg['web_password']).encode()).decode()
        request = urllib.request.Request('http://192.168.10.225:8080/SageTVWebPlayer/api/health',
                                         headers={'Authorization': 'Basic '+auth})
        with opener.open(request, timeout=10) as reply:
            health = json.load(reply)
            report['web'] = {k: health.get(k) for k in ['ok', 'version', 'sagex', 'ownedProcessStopAvailable']}
    finally:
        client.close()
    text = json.dumps(report, indent=2)
    if args.output:
        output = args.output.resolve()
        allowed = [(ROOT/'artifacts/active/STOCK-006').resolve(),
                   (ROOT/'artifacts/results/STOCK-006').resolve(),
                   (ROOT/'artifacts/active/STOCK-008').resolve(),
                   (ROOT/'artifacts/results/STOCK-008').resolve(),
                   (ROOT/'artifacts/active/STOCK-013').resolve(),
                   (ROOT/'artifacts/results/STOCK-013').resolve()]
        if not any(output.is_relative_to(p) for p in allowed):
            raise ValueError('Inventory output must belong to commissioned225 evidence')
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text, encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
