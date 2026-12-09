"""Guarded, explicit STOCK-008 stock-to-stock image replacement on Ubuntu .225.

Does not install plugins, copy Core, change shares/tuners or prune Docker.
The old container survives until health/stock/storage/activity/stability pass.
Credentials and private deployment backups remain outside public evidence.
"""
import argparse, base64, hashlib, json, re, shlex, stat, time
from pathlib import Path
from urllib.request import Request, build_opener, ProxyHandler
from urllib.parse import urlencode
import paramiko

ROOT=Path(__file__).resolve().parents[1]
OLD='sagetv-stock-test225'
NEW='sagetvopen-sagetv-server-java11-gpu'
ROLLBACK=OLD+'-stock008-rollback'
IMAGE='sagetvopen/sagetv-server-java11-gpu:stock008-05ee6f6'
DEPLOY=Path('/srv/sagetv225')

def require_idle(reply):
    if not (reply.get('ok') is True and reply.get('safeToRestart') is True
            and all(reply.get(k)==0 for k in ('recordingCount','uiContextCount','connectedClientCount'))):
        raise RuntimeError('Independent recording/client activity is not verified idle')

def require_old(info):
    mounts={m['Destination']:m for m in info['Mounts']}
    if info['Name']!='/'+OLD or info['HostConfig']['Privileged']:
        raise RuntimeError('Exact isolated old container required')
    if mounts['/opt/sagetv']['Source']!='/srv/sagetv225/appdata' or mounts['/var/media']['RW']:
        raise RuntimeError('Unexpected appdata or writable shared library')
    if info['Config'].get('Labels',{}).get('org.opensagetv.vibe.core.flavor')!='stock':
        raise RuntimeError('Explicit stock-to-stock replacement only')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--archive',type=Path,required=True)
    p.add_argument('--gpu-uuid',required=True)
    p.add_argument('--execute',action='store_true')
    args=p.parse_args()
    if not re.fullmatch(r'GPU-[0-9a-f-]{36}',args.gpu_uuid):raise ValueError('Exact NVIDIA UUID required')
    archive=args.archive.resolve()
    if not archive.is_file() or archive.is_symlink():raise ValueError('Regular owned image archive required')
    cfg=json.loads((ROOT/'config/ubuntu225.local.json').read_text())
    if cfg['host']!='192.168.10.225':raise ValueError('Exact commissioned host only')
    http=build_opener(ProxyHandler({}))
    def activity():
        request=Request('http://192.168.10.225:8270/v1/control',data=urlencode({'action':'server.activity'}).encode(),headers={'Authorization':'Bearer '+cfg['core_mcp_token']})
        with http.open(request,timeout=10) as r:return json.load(r)
    c=paramiko.SSHClient();c.load_host_keys(str(ROOT/'config/ssh_known_hosts.local'))
    c.set_missing_host_key_policy(paramiko.RejectPolicy())
    c.connect(cfg['host'],username=cfg['username'],password=cfg['password'],look_for_keys=False,allow_agent=False,timeout=15)
    def run(command,sudo=False,timeout=120):
        cmd="sudo -S -p '' -- bash -c "+shlex.quote(command) if sudo else command
        i,o,e=c.exec_command(cmd,timeout=timeout)
        if sudo:i.write(cfg['password']+'\n');i.flush()
        data=o.read().decode(errors='replace');error=e.read().decode(errors='replace');code=o.channel.recv_exit_status()
        if code:raise RuntimeError('Host operation failed: '+error[-1000:]+data[-1000:])
        return data
    def stock(name):
        result=run('docker exec -w /opt/sagetv/server '+name+' sha256sum -c /usr/local/share/sagetv-stock/protected.sha256')
        if result.count(': OK')!=20:raise RuntimeError('Protected stock verification incomplete')
    try:
        old=json.loads(run('docker inspect '+OLD))[0];require_old(old);stock(OLD)
        require_idle(activity())
        actual=run('nvidia-smi --query-gpu=uuid --format=csv,noheader').strip().splitlines()
        if args.gpu_uuid not in actual:raise RuntimeError('Requested GPU absent')
        # Validate paths before any deployment backup/upload.
        for directory in ('/srv','/srv/sagetv225','/srv/sagetv225/appdata','/srv/sagetv225/appdata/server'):
            if run('readlink -e '+directory).strip()!=directory:raise RuntimeError('Refuse path indirection')
        report={'task':'STOCK-008','host':cfg['host'],'oldContainerId':old['Id'],'oldImage':old['Image'],
                'newImage':IMAGE,'gpuUuid':args.gpu_uuid,'stockBefore':20,'executed':args.execute}
        if not args.execute:print(json.dumps(report,indent=2));return
        backup='/srv/sagetv225/.commissioning/STOCK-008'
        run('test ! -e '+backup+' && mkdir -m 700 -p '+backup)
        remote_archive=backup+'/image.tar.gz'
        with c.open_sftp() as f:f.put(str(archive),remote_archive)
        local_sha=hashlib.file_digest(archive.open('rb'),'sha256').hexdigest()
        if run('sha256sum '+remote_archive).split()[0]!=local_sha:raise RuntimeError('Image transfer hash mismatch')
        run('gzip -dc '+remote_archive+' | docker image load',timeout=240)
        image=json.loads(run('docker image inspect '+IMAGE))[0]
        if image['Config']['Labels'].get('org.sagetv.core.flavor')!='stock' or image['Config']['Labels'].get('org.opencontainers.image.revision')!='05ee6f63c85628de97a2ca7400c9976d4d040950':
            raise RuntimeError('Unexpected replacement provenance')
        report.update(newImageId=image['Id'],archiveSha256=local_sha)
        require_idle(activity());stock(OLD)
        run('systemctl stop sagetv225',sudo=True)
        renamed=False;preserved={}
        try:
            if json.loads(run('docker inspect '+OLD))[0]['State']['Running']:raise RuntimeError('Old server still running')
            run('cp -a /srv/sagetv225/compose.yaml '+backup+'/compose.yaml')
            run('cp -a /etc/systemd/system/sagetv225.service '+backup+'/sagetv225.service',sudo=True)
            run('tar -czf '+backup+'/settings-database.tar.gz -C /srv/sagetv225/appdata/server Sage.properties Wiz.bin')
            preserved={}
            with c.open_sftp() as f:
                for filename in ('compose.override.yaml','.env'):
                    path='/srv/sagetv225/'+filename
                    try:
                        info=f.lstat(path)
                        if not stat.S_ISREG(info.st_mode):raise RuntimeError('Non-regular prior deployment input')
                        with f.open(path,'rb') as stream:data=stream.read()
                        with f.open(backup+'/previous-'+filename,'wb') as stream:stream.write(data)
                        preserved[filename]=True
                    except FileNotFoundError:preserved[filename]=False
            # No Core or installed plugin payload in this deployment operation.
            with c.open_sftp() as f:
                for local,dest in [('compose.yaml','compose.yaml'),('compose.nvidia.yaml','compose.override.yaml'),('sagetv225.service','sagetv225.service')]:
                    target=backup+'/new-'+dest
                    f.put(str(ROOT/'deploy/ubuntu225'/local),target)
                with f.open(backup+'/new.env','w') as stream:stream.write('NVIDIA_GPU_UUID='+args.gpu_uuid+'\n')
            run('docker rename '+OLD+' '+ROLLBACK);renamed=True
            run('cp '+backup+'/new-compose.yaml /srv/sagetv225/compose.yaml')
            run('cp '+backup+'/new-compose.override.yaml /srv/sagetv225/compose.override.yaml')
            run('cp '+backup+'/new.env /srv/sagetv225/.env')
            run('install -m 644 '+backup+'/new-sagetv225.service /etc/systemd/system/sagetv225.service && systemctl daemon-reload && systemctl start sagetv225',sudo=True)
            deadline=time.monotonic()+180;stable=None
            while True:
                try:
                    current=json.loads(run('docker inspect '+NEW))[0]
                    healthy=current['State']['Running'] and current['State'].get('Health',{}).get('Status')=='healthy' and current['Image']==image['Id']
                    if healthy:
                        # A renamed Compose container still has its original
                        # project/service labels. The separate new project
                        # name must preserve this actual rollback through gate.
                        rollback=json.loads(run('docker inspect '+ROLLBACK))[0]
                        if rollback['Id']!=old['Id'] or rollback['State']['Running']:
                            raise RuntimeError('Rollback must survive replacement stability')
                        stock(NEW);require_idle(activity())
                        run('mountpoint -q /mnt/sagetv175 && mountpoint -q /mnt/sagetv175-guide')
                        stable=stable or time.monotonic()
                        if time.monotonic()-stable>=45:break
                    else:stable=None
                except Exception:stable=None
                if time.monotonic()>deadline:raise RuntimeError('Replacement failed health/stock/idle/storage stability')
                time.sleep(3)
            if current['HostConfig']['Privileged'] or current['HostConfig']['Runtime']!='nvidia':raise RuntimeError('Unexpected runtime/security')
            if run('ip -4 -o address show').find('192.168.10.225/')<0:raise RuntimeError('Expected host IP absent')
            report.update(stockAfter=20,stabilitySeconds=45,newContainerId=current['Id'],health='healthy',rollbackRestored=False)
        except Exception:
            run('systemctl stop sagetv225',sudo=True)
            if renamed:
                # Remove only our exact failed new container, never appdata/volumes.
                exists=run('docker ps -aq --filter name=^/'+NEW+'$').strip()
                if exists:run('docker rm '+NEW)
                run('docker rename '+ROLLBACK+' '+OLD)
            run('cp '+backup+'/compose.yaml /srv/sagetv225/compose.yaml')
            for filename,present in preserved.items():
                if present:run('cp '+backup+'/previous-'+filename+' /srv/sagetv225/'+filename)
                else:run('test ! -e /srv/sagetv225/'+filename+' || mv /srv/sagetv225/'+filename+' '+backup+'/failed-'+filename)
            run('cp '+backup+'/sagetv225.service /etc/systemd/system/sagetv225.service && systemctl daemon-reload && systemctl start sagetv225',sudo=True)
            raise
        # Recheck exact stopped owner and references; never global prune or force.
        previous=json.loads(run('docker inspect '+ROLLBACK))[0]
        if previous['Id']!=old['Id'] or previous['State']['Running']:raise RuntimeError('Rollback ownership/state changed')
        run('docker rm '+ROLLBACK)
        refs=run('docker ps -aq --filter ancestor='+old['Image']).strip()
        if refs:raise RuntimeError('Old image still referenced; do not remove')
        prior_image=json.loads(run('docker image inspect '+old['Image']))[0]
        tags=prior_image.get('RepoTags') or []
        if any(not t.startswith('ghcr.io/opensagetv-vibe/opensagetv-vibe-server:') for t in tags):raise RuntimeError('Unrecognized old image tag; preserve')
        for tag in tags:run('docker image rm '+shlex.quote(tag))
        if not tags:run('docker image rm '+old['Image'])
        report['oldContainerAndUnreferencedImageRemoved']=True
        # Host archive is a verified duplicate, not unique user work.
        run('test "$(readlink -e '+remote_archive+')" = '+remote_archive+' && rm -- '+remote_archive)
        output=ROOT/'artifacts/active/STOCK-008'
        output.mkdir(parents=True,exist_ok=True)
        path=output/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-replacement.json')
        path.write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps(report,indent=2))
    finally:c.close()

if __name__=='__main__':main()
