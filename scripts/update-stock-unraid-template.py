"""Persist only the commissioned .232 stock image/appdata in its Unraid template.

Dry-run by default; preserve media/IP/GPU and unrelated configuration. No Docker
restart, plugin installation, Core edit or production-template mutation.
"""
import argparse
import datetime
import json
from pathlib import Path
import tomllib
import xml.etree.ElementTree as ET

NAME = 'sagetv-vibe-server-u26-gpu-j11'
TAG = 'ghcr.io/opensagetv-vibe/opensagetv-vibe-server:u26-gpu-j11-stock'
APPDATA = '/mnt/user/appdata/sagetv-stock-u26-gpu-j11'
TEMPLATE = '/boot/config/plugins/dockerMan/templates-user/my-'+NAME+'.xml'
HISTORY = '/mnt/user/appdata/docker-images/stock-9.2.17-u26/history'


def revised(data):
    root = ET.fromstring(data)
    if root.findtext('Name') != NAME or root.findtext('MyIP') != '192.168.10.232':
        raise ValueError('Refusing a different container/IP template')
    root.find('Repository').text = TAG
    root.find('Privileged').text = 'false'
    root.find('Project').text = 'https://github.com/opensagetv-vibe/opensagetv-vibe-container'
    root.find('Overview').text = ('Official stock SageTV9.2.17 on Ubuntu26/Java11. '
        'OS/GPU libraries only; install application add-ons through SageTV plugins. '
        'Separate stock appdata; old Vibe appdata is preserved, not migrated.')
    appdata = [n for n in root.findall('Config') if n.get('Target') == '/opt/sagetv']
    if len(appdata) != 1:
        raise ValueError('Expected exactly one appdata mapping')
    appdata[0].text = APPDATA
    appdata[0].set('Default', APPDATA)
    # Obsolete application-seeding toggles must not reappear after Unraid Apply.
    obsolete = {'MIM_ENABLED', 'XMLTV_IMPORT_PLUGIN', 'OPT_GENTUNER', 'OPT_COMMANDIR',
                'OPT_COMSKIP', 'OPT_LIRC', 'HARDWARE_DECODE', 'GPU_VENDOR', 'LICENCE_DATA'}
    for node in list(root.findall('Config')):
        if node.get('Type') == 'Variable' and node.get('Target') in obsolete:
            root.remove(node)
    ET.indent(root)
    return ET.tostring(root, encoding='utf-8', xml_declaration=True)


def main():
    import paramiko  # Deployment-only; pure template tests need no SSH package.
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', required=True, type=Path)
    parser.add_argument('--execute', action='store_true')
    args = parser.parse_args()
    cfg = tomllib.loads(args.config.read_text())['servers']['vibe']
    assert cfg['address'] == '192.168.10.232' and cfg['unraid_container_name'] == NAME
    ssh = paramiko.SSHClient(); ssh.load_system_host_keys()
    ssh.load_host_keys(str(Path.home()/'.ssh/known_hosts'))
    ssh.set_missing_host_key_policy(paramiko.RejectPolicy())
    ssh.connect(cfg['unraid_host'], username=cfg['unraid_ssh_username'],
                password=cfg['unraid_ssh_password'], look_for_keys=False,
                allow_agent=False, timeout=15)
    try:
        _, out, err = ssh.exec_command('docker inspect '+NAME, timeout=20)
        container = json.loads(out.read())[0]
        assert container['Config']['Labels']['org.opensagetv.vibe.core.flavor'] == 'stock'
        assert any(m['Source'] == APPDATA and m['Destination'] == '/opt/sagetv'
                   for m in container['Mounts'])
        with ssh.open_sftp() as sftp:
            with sftp.open(TEMPLATE, 'rb') as stream: original = stream.read()
            updated = revised(original)
            if not args.execute:
                print('DRY RUN: exact .232 template reviewed; no changes')
                return
            backup = HISTORY+'/template-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'.xml'
            with sftp.open(backup, 'wx') as stream: stream.write(original)
            sftp.chmod(backup, 0o600)
            with sftp.open(TEMPLATE, 'wb') as stream: stream.write(updated)
            with sftp.open(TEMPLATE, 'rb') as stream: assert stream.read() == updated
            print('PASS: .232 template persisted; private backup '+backup)
            print('No server restarted; original Vibe appdata and other templates untouched')
    finally:
        ssh.close()


if __name__ == '__main__': main()
