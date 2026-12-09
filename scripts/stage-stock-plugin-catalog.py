"""Stage a reviewed stock-manager catalog; NEVER extract/install plugin files.

Published packages keep their release URLs. Existing packaged MCP and optional
unpublished XMLTV/SageMC development archives use stock file-URL downloads.
SageTV's actual InstallPlugin flow still owns extraction, dependencies and state.
"""
import argparse
import copy
import hashlib
import re
from pathlib import Path
import tomllib
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT.parent
SERVER_ROOT = '/mnt/user/appdata/sagetv-stock-u26-gpu-j11/server'
PACKAGE_ROOT = '/opt/sagetv/server/SageTVPluginsDev.d/'


def catalog_update(previous, requested, expected):
    """Authorize replacement before *any* remote package/configuration write."""
    if expected and not re.fullmatch(r'[a-f0-9]{64}', expected):
        raise ValueError('Expected catalog SHA256 must be 64 lowercase hexadecimal characters')
    if previous and previous != requested:
        if hashlib.sha256(previous).hexdigest() != expected:
            raise RuntimeError('A different custom catalog exists; require its reviewed expected SHA256')
        return True
    return False


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config', type=Path, required=True)
    p.add_argument('--public-descriptors', type=Path, required=True)
    p.add_argument('--execute', action='store_true')
    p.add_argument('--expected-catalog-sha256', default='',
                   help='Explicit compare-and-swap guard for a reviewed catalog update')
    args=p.parse_args()
    sources=[
        PROJECTS/'opensagetv-vibe-core-MCP-Plugin/output/packages/OpenSageTVVibeCoreMCPPlugin.xml',
        PROJECTS/'opensagetv-vibe-FFmpeg-Plugin/output/packages/SageTVFFmpegPluginLinux.xml',
        PROJECTS/'opensagetv-vibe-FFmpeg-Plugin/output/packages/SageTVFFmpegPluginSTVILinux.xml',
        args.public_descriptors/'VibeClientExtensionPlugin.xml',
        # A local repack may differ from immutable public release bytes even
        # at the same version. Never pair its checksum with a public ZIP URL.
        args.public_descriptors/'opensagetv-vibe-tmdb.plugin.xml',
        args.public_descriptors/'sagetv-webplayer-linux.xml',
        PROJECTS/'opensagetv-vibe-Xmltv-Plugin/output/packages/OpenSageTVVibeXMLTVPlugin-dev.xml',
        PROJECTS/'opensagetv-vibe-sagemc-Plugin/output/opensagetv-vibe-sagemc.xml',
    ]
    local_packages={
      # Unpublished stock-qualification candidate: manager still performs the
      # update. Never point a rebuilt candidate at an immutable public ZIP.
      'SageTVFFmpegPlugin-jar-0.1.8.zip': PROJECTS/'opensagetv-vibe-FFmpeg-Plugin/output/packages/SageTVFFmpegPlugin-jar-0.1.8.zip',
      'SageTVFFmpegPlugin-system-linux-0.1.8.zip': PROJECTS/'opensagetv-vibe-FFmpeg-Plugin/output/packages/SageTVFFmpegPlugin-system-linux-0.1.8.zip',
      'SageTVFFmpegPlugin-STVI-0.1.8.zip': PROJECTS/'opensagetv-vibe-FFmpeg-Plugin/output/packages/SageTVFFmpegPlugin-STVI-0.1.8.zip',
      'OpenSageTVVibeMIMRuntimeLinux-0.4.12.zip': PROJECTS/'opensagetv-vibe-ffmpeg-mim/output/plugin/OpenSageTVVibeMIMRuntimeLinux-0.4.12.zip',
      'OpenSageTVVibeCoreMCPPlugin-jar-0.1.6.zip': PROJECTS/'opensagetv-vibe-core-MCP-Plugin/output/packages/OpenSageTVVibeCoreMCPPlugin-jar-0.1.6.zip',
      'OpenSageTVVibeXMLTVPlugin-jar-3.6.0.zip': PROJECTS/'opensagetv-vibe-Xmltv-Plugin/output/packages/OpenSageTVVibeXMLTVPlugin-jar-3.6.0.zip',
      'OpenSageTV-Vibe-SageMC-v0.1.0-plugin.zip': PROJECTS/'opensagetv-vibe-sagemc-Plugin/output/OpenSageTV-Vibe-SageMC-v0.1.0-plugin.zip',
      'OpenSageTV-Vibe-SageMC-v0.1.0-defaults.zip': PROJECTS/'opensagetv-vibe-sagemc-Plugin/output/OpenSageTV-Vibe-SageMC-v0.1.0-defaults.zip',
    }
    catalog=ET.Element('SageTVPlugins')
    staged={}
    for source in sources:
        node=copy.deepcopy(ET.parse(source).getroot())
        assert node.tag=='SageTVPlugin'
        for package in node.findall('Package'):
            location=package.find('Location')
            name=location.text.rsplit('/',1)[-1]
            if name in local_packages:
                path=local_packages[name]
                digest=hashlib.md5(path.read_bytes()).hexdigest()
                assert digest.lower()==package.findtext('MD5').lower(), f'Package differs: {name}'
                location.text='file:'+PACKAGE_ROOT+name
                staged[name]=path
        catalog.append(node)
        print(node.findtext('Identifier'),node.findtext('Version'),node.findtext('PluginType'),flush=True)
    data=ET.tostring(catalog,encoding='utf-8',xml_declaration=True)
    if not args.execute:
        print('DRY RUN: no plugins installed and no server files written')
        return
    # Read-only catalog validation does not require an SSH dependency/account.
    import paramiko
    cfg=tomllib.loads(args.config.read_text())['servers']['vibe']
    assert cfg['address']=='192.168.10.232'
    ssh=paramiko.SSHClient();ssh.load_system_host_keys();ssh.load_host_keys(str(Path.home()/'.ssh/known_hosts'))
    ssh.set_missing_host_key_policy(paramiko.RejectPolicy())
    ssh.connect(cfg['unraid_host'],username=cfg['unraid_ssh_username'],password=cfg['unraid_ssh_password'],look_for_keys=False,allow_agent=False,timeout=15)
    try:
        with ssh.open_sftp() as sftp:
            assert sftp.stat(SERVER_ROOT+'/.stock-container')
            target=SERVER_ROOT+'/SageTVPluginsDev.xml'
            try:
                with sftp.open(target,'rb') as old: previous=old.read()
            except FileNotFoundError: previous=b''
            replace=catalog_update(previous,data,args.expected_catalog_sha256)
            directory=SERVER_ROOT+'/SageTVPluginsDev.d'
            try:sftp.stat(directory)
            except FileNotFoundError:sftp.mkdir(directory)
            for name,path in staged.items():
                package_target=directory+'/'+name
                sftp.put(str(path),package_target)
                with sftp.open(package_target,'rb') as remote:
                    assert hashlib.sha256(remote.read()).digest()==hashlib.sha256(path.read_bytes()).digest()
                sftp.chmod(package_target,0o644)
            # Never silently replace unrelated manager configuration.
            if replace:
                # Retain only the immediately replaced descriptor, never
                # overwrite unrelated configuration on a guessed catalog.
                backup=target+'.'+args.expected_catalog_sha256+'.previous'
                try:
                    with sftp.open(backup,'rb') as old:
                        assert old.read()==previous, 'Existing backup differs'
                except FileNotFoundError:
                    with sftp.open(backup,'wb') as old: old.write(previous)
                    sftp.chmod(backup,0o644)
            with sftp.open(target,'wb') as stream:stream.write(data)
            sftp.chmod(target,0o644)
        print('STAGED: descriptors/verified ZIP downloads only; not installed until the real SageTV plugin manager selects them',flush=True)
    finally:ssh.close()


if __name__=='__main__':main()
