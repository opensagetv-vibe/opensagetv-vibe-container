"""Explicit stock Windows226 WSL2/Docker commissioning with enrolled SSH identity.

Read-only inspect is safe during existing native tests. Mutating stages must
preserve native appdata and use independent activity/cutover guards.
"""
import argparse,hashlib,importlib.util,json,time,uuid,stat,warnings
from contextlib import contextmanager
import paramiko
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def verified_resume_offset(sftp,remote,package,resume):
 """Read-only prefix verification before appending an interrupted owned upload."""
 try:metadata=sftp.lstat(remote)
 except FileNotFoundError:
  if resume:raise RuntimeError('No interrupted archive exists at the exact owned path')
  return 0
 if not resume:raise RuntimeError('Owned archive already exists; inspect before explicit resume')
 if not stat.S_ISREG(metadata.st_mode) or metadata.st_size>package.stat().st_size:
  raise RuntimeError('Preserve non-regular/oversized remote archive')
 with sftp.open(remote,'rb') as existing,package.open('rb') as original:
  remaining=metadata.st_size
  while remaining:
   block=existing.read(min(1024*1024,remaining))
   if not block or block!=original.read(len(block)):raise RuntimeError('Remote archive prefix differs; do not overwrite or duplicate')
   remaining-=len(block)
  if existing.read(1):raise RuntimeError('Archive changed during prefix verification')
 return metadata.st_size

def upload_verified_prefix(sftp,remote,package,resume=False,bytes_per_second=2*1024*1024):
 """Bound sustained commissioning traffic; never replay an unverified prefix.

 This is a transfer safeguard, not a claim to repair a host NIC/driver defect.
 The caller must verify the final remote package hash before installation.
 """
 if type(bytes_per_second) is not int or not 1<=bytes_per_second<=16*1024*1024:
  raise ValueError('Explicit bounded upload rate required')
 offset=verified_resume_offset(sftp,remote,package,resume)
 started=time.monotonic();sent=0
 # Exclusive creation or a verified existing file, never silent truncation.
 with sftp.open(remote,'ab' if resume else 'wx') as target,package.open('rb') as source:
  source.seek(offset)
  while True:
   block=source.read(min(256*1024,bytes_per_second))
   if not block:break
   target.write(block);sent+=len(block)
   pause=sent/bytes_per_second-(time.monotonic()-started)
   if pause>0:time.sleep(pause)
 if sftp.lstat(remote).st_size!=package.stat().st_size:
  raise RuntimeError('Incomplete upload; inspect before explicit verified-prefix resume')
 return {'resumedBytes':offset,'uploadedBytes':sent,'limitBytesPerSecond':bytes_per_second}
def windows_helper_path(owner, mounted=Path('/project')):
 relative=Path('code/mim/tests/windows_qualification.py')
 for path in (owner.parent/'opensagetv-vibe-ffmpeg-mim'/relative,mounted/relative):
  if path.is_file():return path
 raise RuntimeError('Commissioned Windows transport source is not mounted')

def windows():
 path=windows_helper_path(ROOT)
 spec=importlib.util.spec_from_file_location('windows226',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 # The unified container mounts MIM at /project and this owner at
 # /workspace/container. Enrolment still belongs to this project, never a
 # guessed sibling of the mounted MIM root or a different server identity.
 def enrolled_configuration():
  cfg=json.loads((ROOT/'config/windows226.local.json').read_text())
  if cfg.get('host')!='192.168.10.226' or cfg.get('stock') is not True:
   raise RuntimeError('Exact commissioned Windows226 identity required')
  return cfg
 m.configuration=enrolled_configuration
 return m

@contextmanager
def bounded_sftp(connection):
 """A lost host must not hang the controller while retiring its OS script."""
 previous=connection.channel_timeout;connection.channel_timeout=12
 try:
  with paramiko.SFTPClient.from_transport(connection) as sftp:
   sftp.get_channel().settimeout(12)
   yield sftp
 finally:connection.channel_timeout=previous

def retire_remote_script(connection,path):
 try:
  with bounded_sftp(connection) as sftp:sftp.remove(path)
 except (OSError,EOFError,paramiko.SSHException) as error:
  warnings.warn('Owned commissioning script remains at '+path+'; retire after host recovery ('+type(error).__name__+')',RuntimeWarning)

def remote_powershell(connection,script,timeout=90):
 # Windows OpenSSH bounds the command line and does not reliably forward EOF
 # to a PowerShell Console.In reader. Stage this owned non-secret script only.
 remote='C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/command-'+uuid.uuid4().hex+'.ps1'
 with bounded_sftp(connection) as sftp:
  with sftp.open(remote,'wx') as stream:stream.write(("$ErrorActionPreference='Stop'\n$ProgressPreference='SilentlyContinue'\n"+script).encode('utf-8-sig'))
 try:
  return windows().powershell(connection,"Set-ExecutionPolicy -Scope Process Bypass -Force;& '"+remote+"'",timeout=timeout)
 finally:
  retire_remote_script(connection,remote)

def remote_bash(connection,script,timeout=90):
 """Stage a non-secret OS script; do not flatten Bash quotes through PowerShell5."""
 name='command-'+uuid.uuid4().hex+'.sh'
 remote='C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/'+name
 with bounded_sftp(connection) as sftp:
  with sftp.open(remote,'wx') as stream:stream.write(script.replace('\r\n','\n').encode('utf-8'))
 try:
  command=r'''$previous=$ErrorActionPreference
try{$ErrorActionPreference='Continue'; & wsl.exe -d SageTV-GPU -u root --exec bash /mnt/c/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/__NAME__;$nativeExit=$LASTEXITCODE}finally{$ErrorActionPreference=$previous}
exit $nativeExit
'''.replace('__NAME__',name)
  return remote_powershell(connection,command,timeout)
 finally:
  retire_remote_script(connection,remote)
def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--run-windows226',action='store_true',required=True);parser.add_argument('--action',choices=('inspect','install-wsl','install-status','runtime-state','install-msi','resume-msi-local','wsl-info','hypervisor-inspect','enable-hypervisor-boot','stage-ubuntu','import-ubuntu','bootstrap-docker','network-keeper','apply-network','stage-image','load-image','wsl-state'),required=True);parser.add_argument('--retry-confirmed-path-failure',action='store_true');parser.add_argument('--resume-confirmed-bootstrap-error',action='store_true');parser.add_argument('--resume-partial-image',action='store_true');args=parser.parse_args()
 assert not args.retry_confirmed_path_failure or args.action=='import-ubuntu'
 assert not args.resume_confirmed_bootstrap_error or args.action=='bootstrap-docker'
 assert not args.resume_partial_image or args.action=='stage-image'
 w=windows();cfg=w.configuration();assert cfg['host']=='192.168.10.226';connection=w.connect(cfg)
 connection.set_keepalive(15)
 if args.action=='apply-network':
  script=r'''
$names=@(((& wsl.exe --list --quiet) -join "`n").Replace([string][char]0,'') -split "`n"|ForEach-Object {$_.Trim()}|Where-Object {$_})
if($LASTEXITCODE -ne 0 -or $names.Count -ne 1 -or $names[0] -ne 'SageTV-GPU'){throw 'Preserve other WSL distributions'}
$workloads=(& wsl.exe -d SageTV-GPU -u root --exec docker ps -aq) -join ''
if($LASTEXITCODE -ne 0 -or $workloads.Trim()){throw 'Preserve existing containers'}
$config=Join-Path $env:USERPROFILE '.wslconfig'
if([IO.File]::ReadAllText($config) -ne "[wsl2]`nnetworkingMode=mirrored`n"){throw 'Unexpected WSL network configuration'}
$task=Get-ScheduledTask -TaskName Vibe226-SageTV-WSL
if(@($task.Actions).Count -ne 1 -or $task.Actions[0].Execute -ne (Join-Path $env:SystemRoot 'System32\wsl.exe') -or $task.Actions[0].Arguments -ne '-d SageTV-GPU -u root --exec /bin/sleep infinity'){throw 'Keeper identity differs'}
Stop-ScheduledTask -TaskName Vibe226-SageTV-WSL
& wsl.exe --terminate SageTV-GPU
if($LASTEXITCODE -ne 0){throw 'Dedicated distribution termination failed'}
# Do not immediately relaunch into the existing NAT VM: wait for actual VM
# exit, not merely a Stopped distribution. Never shut down unrelated distros.
$deadline=[DateTime]::UtcNow.AddSeconds(70)
while(Get-Process -Name vmmemWSL -ErrorAction SilentlyContinue){
 if([DateTime]::UtcNow -gt $deadline){throw 'WSL VM still active; inspect instead of forcing global shutdown'}
 Start-Sleep -Seconds 2
}
Start-ScheduledTask -TaskName Vibe226-SageTV-WSL
Start-Sleep -Seconds 5
$mode=((& wsl.exe -d SageTV-GPU -u root --exec wslinfo --networking-mode) -join '').Trim()
@{task='STOCK-011';networking=$mode;observedUtc=[DateTime]::UtcNow.ToString('o');nativeServiceChanged=$false;keeperState=[string](Get-ScheduledTask -TaskName Vibe226-SageTV-WSL).State}|ConvertTo-Json -Compress
if($mode -ne 'mirrored'){throw 'Mirrored networking has not taken effect'}
'''
  try:code,out,error=remote_powershell(connection,script,timeout=100);print(out);assert code==0,error
  finally:connection.close()
  return
 if args.action=='wsl-state':
  script=r'''
$config=Join-Path $env:USERPROFILE '.wslconfig'
@{observedUtc=[DateTime]::UtcNow.ToString('o');wslConfig=$(if(Test-Path -LiteralPath $config){[IO.File]::ReadAllText($config)}else{$null});keeper=Get-ScheduledTask -TaskName Vibe226-SageTV-WSL -ErrorAction SilentlyContinue|Select-Object TaskName,State;keeperInfo=Get-ScheduledTaskInfo -TaskName Vibe226-SageTV-WSL -ErrorAction SilentlyContinue|Select-Object LastRunTime,LastTaskResult;ethernet=Get-NetAdapter -Name 'Ethernet 2'|Select-Object Name,Status,LinkSpeed;statistics=Get-NetAdapterStatistics -Name 'Ethernet 2'|Select-Object ReceivedBytes,SentBytes,ReceivedPacketErrors,OutboundPacketErrors;nativeService=Get-Service SageTV64|Select-Object Status,StartType}|ConvertTo-Json -Depth 4 -Compress
$previous=$ErrorActionPreference
try{$ErrorActionPreference='Continue'; & wsl.exe -d SageTV-GPU -u root --exec bash -lc 'wslinfo --networking-mode; ip -4 -brief addr; docker ps -a --format "{{.Names}} {{.Status}}"; docker image ls --no-trunc; nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader';$nativeExit=$LASTEXITCODE}finally{$ErrorActionPreference=$previous}
exit $nativeExit
'''
  try:
   code,out,error=remote_powershell(connection,script,timeout=60)
   print(json.dumps({'exit':code,'output':out.replace('\x00',''),'error':error.replace('\x00','')},ensure_ascii=True));assert code==0
  finally:connection.close()
  return
 if args.action=='load-image':
  script=r'''
$root='C:\ProgramData\OpenSageTVVibe\commissioning\STOCK-011';$receipt=Join-Path $root 'image-load.json'
if(Test-Path -LiteralPath $receipt){Get-Content -LiteralPath $receipt -Raw;throw 'Inspect existing image load; never replay an uncertain operation'}
$archive=Join-Path $root 'sagetv-java11-gpu-wsl226.tar'
if((Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash.ToLower() -ne '5928f62617130fc16ff6010742541bc43f4383dafbd7a2a19e48877ec8b03ffe'){throw 'Image archive hash mismatch'}
$containers=(& wsl.exe -d SageTV-GPU -u root --exec docker ps -aq) -join ''
if($LASTEXITCODE -ne 0 -or $containers.Trim()){throw 'Preserve existing WSL workloads'}
$record=@{task='STOCK-011';phase='submitted';submittedUtc=[DateTime]::UtcNow.ToString('o');passed=$false;expectedImage='sha256:282dfac80dedb7adad6904f1488237e066800857adc0a5e2b0cbaadf406b029c'}
$reserve=[IO.File]::Open($receipt,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
try{$bytes=[Text.Encoding]::UTF8.GetBytes(($record|ConvertTo-Json -Compress));$reserve.Write($bytes,0,$bytes.Length)}finally{$reserve.Dispose()}
try{
 $previous=$ErrorActionPreference
 try{$ErrorActionPreference='Continue';$record.output=((& wsl.exe -d SageTV-GPU -u root --exec docker load -i /mnt/c/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/sagetv-java11-gpu-wsl226.tar 2>&1) -join "`n");$record.exit=$LASTEXITCODE}finally{$ErrorActionPreference=$previous}
 if($record.exit -ne 0){throw 'Docker load failed; inspect before retry'}
 $record.actualImage=((& wsl.exe -d SageTV-GPU -u root --exec docker image inspect sagetvopen/sagetv-server-java11-gpu:review004-final --format '{{.Id}}') -join '').Trim()
 if($LASTEXITCODE -ne 0 -or $record.actualImage -ne $record.expectedImage){throw 'Loaded image identity differs'}
 $record.passed=$true;$record.phase='loaded'
}catch{$record.error=$_.Exception.Message}finally{$record.finishedUtc=[DateTime]::UtcNow.ToString('o');$record|ConvertTo-Json -Depth 4|Set-Content -LiteralPath $receipt -Encoding UTF8}
$record|ConvertTo-Json -Depth 4 -Compress
if(!$record.passed){exit 1}
'''
  try:code,out,error=remote_powershell(connection,script,timeout=240);print(out);assert code==0,error
  finally:connection.close()
  return
 if args.action=='stage-image':
  package=ROOT.parent.parent/'artifacts/temp/sagetv-java11-gpu-wsl226.tar'
  digest='5928f62617130fc16ff6010742541bc43f4383dafbd7a2a19e48877ec8b03ffe'
  with package.open('rb') as source:assert hashlib.file_digest(source,'sha256').hexdigest()==digest
  try:
   with paramiko.SFTPClient.from_transport(connection) as sftp:
    remote='C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/sagetv-java11-gpu-wsl226.tar'
    offset=verified_resume_offset(sftp,remote,package,args.resume_partial_image)
    with sftp.open(remote,'r+b' if args.resume_partial_image else 'wx') as stream:
     # Keep writes bounded and acknowledged on Windows OpenSSH. Never create
     # a second archive to work around a dropped transfer.
     stream.seek(offset)
     with package.open('rb') as source:
      source.seek(offset)
      while block:=source.read(256*1024):stream.write(block)
   code,out,error=w.powershell(connection,"(Get-FileHash -LiteralPath '"+remote+"' -Algorithm SHA256).Hash.ToLower()",timeout=60)
   assert code==0 and out.strip()==digest,'Remote archive hash mismatch; preserve and inspect'
   print(json.dumps({'staged':True,'bytes':package.stat().st_size,'resumedOffset':offset,'sha256':digest,'remote':remote}))
  finally:connection.close()
  return
 if args.action=='network-keeper':
  script=r'''
$identity=[Security.Principal.WindowsIdentity]::GetCurrent()
$names=@(((& wsl.exe --list --quiet) -join "`n").Replace([string][char]0,'') -split "`n"|ForEach-Object {$_.Trim()}|Where-Object {$_})
if($LASTEXITCODE -ne 0 -or @($names).Count -ne 1 -or $names[0] -ne 'SageTV-GPU'){throw 'Preserve unrelated WSL distributions; global networking change refused'}
$workloads=(& wsl.exe -d SageTV-GPU -u root --exec docker ps -aq) -join ''
if($LASTEXITCODE -ne 0 -or $workloads.Trim()){throw 'Preserve existing Docker workloads before WSL networking restart'}
$config=Join-Path $env:USERPROFILE '.wslconfig';$contents="[wsl2]`nnetworkingMode=mirrored`n"
if(Test-Path -LiteralPath $config){if([IO.File]::ReadAllText($config) -ne $contents){throw 'Preserve existing WSL configuration; review before merging'}}else{
 $stream=[IO.File]::Open($config,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
 try{$bytes=[Text.Encoding]::UTF8.GetBytes($contents);$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
}
$taskName='Vibe226-SageTV-WSL';$execute=Join-Path $env:SystemRoot 'System32\wsl.exe';$arguments='-d SageTV-GPU -u root --exec /bin/sleep infinity'
$existing=Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue
if($existing){
 if(@($existing.Actions).Count -ne 1 -or $existing.Actions[0].Execute -ne $execute -or $existing.Actions[0].Arguments -ne $arguments){throw 'Preserve unrelated existing task'}
 if($existing.State -eq 'Running'){throw 'Keeper is already running; inspect networking instead of replaying termination'}
}
# Terminate only this empty dedicated distribution, never all WSL workloads.
& wsl.exe --terminate SageTV-GPU
if($LASTEXITCODE -ne 0){throw 'Dedicated WSL termination failed'}
Start-Sleep -Seconds 9
if(!$existing){
 $action=New-ScheduledTaskAction -Execute $execute -Argument $arguments
 $principal=New-ScheduledTaskPrincipal -UserId $identity.User.Value -LogonType S4U -RunLevel Highest
 $settings=New-ScheduledTaskSettingsSet -ExecutionTimeLimit ([TimeSpan]::Zero) -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1) -StartWhenAvailable
 $null=Register-ScheduledTask -TaskName $taskName -Action $action -Principal $principal -Settings $settings -Trigger (New-ScheduledTaskTrigger -AtStartup)
}
Start-ScheduledTask -TaskName $taskName
$creator='{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}';$ports=@('31099','8080','8270','31910')
if(!(Get-NetFirewallHyperVRule -Name 'OpenSageTVVibe-WSL-TCP' -ErrorAction SilentlyContinue)){
 $null=New-NetFirewallHyperVRule -Name 'OpenSageTVVibe-WSL-TCP' -DisplayName 'SageTV WSL test LAN TCP' -Direction Inbound -VMCreatorId $creator -Protocol TCP -LocalPorts $ports -RemoteAddresses '192.168.10.0/24' -Action Allow
}
if(!(Get-NetFirewallRule -Name 'OpenSageTVVibe-WSL-TCP' -ErrorAction SilentlyContinue)){
 $null=New-NetFirewallRule -Name 'OpenSageTVVibe-WSL-TCP' -DisplayName 'SageTV WSL test LAN TCP' -Direction Inbound -Protocol TCP -LocalPort $ports -RemoteAddress '192.168.10.0/24' -Action Allow -Profile Any
}
@{task='STOCK-011';networking='mirrored';keeper=$taskName;principalSid=$identity.User.Value;passwordStored=$false;nativeServiceChanged=$false;observedUtc=[DateTime]::UtcNow.ToString('o');keeperState=[string](Get-ScheduledTask -TaskName $taskName).State}|ConvertTo-Json -Compress
'''
  try:code,out,error=remote_powershell(connection,script,timeout=90);print(out);assert code==0,error
  finally:connection.close()
  return
 if args.action=='bootstrap-docker':
  assert w.activity(cfg).get('safeToRestart') is True,'Preserve active native recordings/clients'
  bootstrap=ROOT/'deploy/windows226/bootstrap-wsl.sh';payload=bootstrap.read_bytes().replace(b'\r\n',b'\n');digest=hashlib.sha256(payload).hexdigest()
  script=r'''
$root='C:\ProgramData\OpenSageTVVibe\commissioning\STOCK-011';$receipt=Join-Path $root 'docker-bootstrap.json'
if(Test-Path -LiteralPath $receipt){Get-Content -LiteralPath $receipt -Raw;throw 'Bootstrap already submitted; inspect receipt/process before retry'}
if((Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending') -or (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired') -or (Get-Process TiWorker,SetupHost,WindowsUpdateBox -ErrorAction SilentlyContinue)){throw 'Windows maintenance must settle first'}
if(!(Get-CimInstance Win32_ComputerSystem).HypervisorPresent){throw 'Hypervisor is not running'}
$payload=Join-Path $root 'bootstrap-wsl.sh'
if((Get-FileHash -LiteralPath $payload -Algorithm SHA256).Hash.ToLower() -ne '__SHA__'){throw 'Bootstrap payload hash mismatch'}
$record=@{task='STOCK-011';phase='submitted';submittedUtc=[DateTime]::UtcNow.ToString('o');scriptSha256='__SHA__';passed=$false;distro='SageTV-GPU';automaticReboot=$false}
$reserved=[IO.File]::Open($receipt,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
try{$bytes=[Text.Encoding]::UTF8.GetBytes(($record|ConvertTo-Json -Compress));$reserved.Write($bytes,0,$bytes.Length)}finally{$reserved.Dispose()}
try{
 $previousPreference=$ErrorActionPreference
 try{
  # Windows PowerShell5 treats even ordinary native stderr (gpg notices) as
  # ErrorRecords. Bash owns exit policy; do not abort a good installer on text.
  $ErrorActionPreference='Continue'
  & wsl.exe -d SageTV-GPU -u root --exec bash /mnt/c/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/bootstrap-wsl.sh --commission-sagetv-wsl > (Join-Path $root 'docker-bootstrap.stdout.log') 2> (Join-Path $root 'docker-bootstrap.stderr.log')
  $record.exit=$LASTEXITCODE
 }finally{$ErrorActionPreference=$previousPreference}
 if($record.exit -ne 0){throw ('Dedicated WSL Docker bootstrap failed '+$record.exit)}
 $record.passed=$true;$record.phase='installed'
}catch{$record.error=$_.Exception.Message}finally{$record.finishedUtc=[DateTime]::UtcNow.ToString('o');$record|ConvertTo-Json -Depth 5|Set-Content -LiteralPath $receipt -Encoding UTF8}
$record|ConvertTo-Json -Depth 5 -Compress
if(!$record.passed){exit 1}
'''.replace('__SHA__',digest)
  if args.resume_confirmed_bootstrap_error:
   script=script.replace("'docker-bootstrap.json'","'docker-bootstrap-resume.json'",1)
   script=script.replace("'docker-bootstrap.stdout.log'","'docker-bootstrap-resume.stdout.log'").replace("'docker-bootstrap.stderr.log'","'docker-bootstrap-resume.stderr.log'")
   witness=r'''
$previous=Get-Content -LiteralPath (Join-Path $root 'docker-bootstrap.json') -Raw|ConvertFrom-Json
if($previous.passed -or !$previous.finishedUtc -or $previous.error -notmatch "gpg: directory.*gnupg.*created"){throw 'Previous bootstrap is not the inspected native-stderr failure'}
$processNames=((& wsl.exe -d SageTV-GPU -u root --exec ps -eo comm=) -join "`n")
if($LASTEXITCODE -ne 0 -or @($processNames -split "`n"|Where-Object {$_.Trim() -in @('apt','apt-get','dpkg','gpg')}).Count){throw 'Inspect active Linux package operations; do not replay'}
'''
   script=script.replace("if(!(Get-CimInstance",witness+"\nif(!(Get-CimInstance",1)
  try:
   with paramiko.SFTPClient.from_transport(connection) as sftp:
    remote='C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/bootstrap-wsl.sh'
    try:
     with sftp.open(remote,'rb') as stream:existing=stream.read(65537)
    except FileNotFoundError:
     with sftp.open(remote,'wx') as stream:stream.write(payload)
    else:assert len(existing)<=65536 and hashlib.sha256(existing).hexdigest()==digest,'Preserve different existing bootstrap payload'
   code,out,error=remote_powershell(connection,script,timeout=1200);print(out);assert code==0,error
  finally:connection.close()
  return
 if args.action=='import-ubuntu':
  # A timeout is ambiguous, not permission to repeat an import. Reserve the
  # receipt BEFORE invoking WSL and preserve any partial installation for review.
  script=r'''
$root='C:\ProgramData\OpenSageTVVibe\commissioning\STOCK-011';$receipt=Join-Path $root 'ubuntu-import.json'
if(Test-Path -LiteralPath $receipt){Get-Content -LiteralPath $receipt -Raw;throw 'Import already submitted; inspect WSL state and receipt, never replay'}
if(!(Get-CimInstance Win32_ComputerSystem).HypervisorPresent){throw 'A running Windows hypervisor is required'}
if((Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending') -or (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired')){throw 'Windows maintenance requires a reboot; leave it alone'}
if(Get-Process TiWorker,SetupHost,WindowsUpdateBox -ErrorAction SilentlyContinue){throw 'Windows maintenance is active; leave it alone'}
$name='SageTV-GPU';$location='C:\ProgramData\OpenSageTVVibe\WSL\SageTV-GPU'
$distributions=((& wsl.exe --list --quiet) -join "`n").Replace([string][char]0,'')
if($LASTEXITCODE -ne 0){throw 'Cannot inspect existing WSL distributions'}
if(($distributions -split "`n"|ForEach-Object {$_.Trim()}) -contains $name){throw 'Existing distribution must be inspected, not overwritten'}
if(Test-Path -LiteralPath $location){throw 'Existing installation directory must not be reused'}
$package=Join-Path $root 'ubuntu-24.04.5-wsl-amd64.wsl';$hash=(Get-FileHash -LiteralPath $package -Algorithm SHA256).Hash.ToLower()
if($hash -ne 'bb415d824822c4b878125729af451a5d18fb13d1cf5cbed9a7393ad64ac6039e'){throw 'Canonical WSL rootfs hash mismatch'}
$record=@{task='STOCK-011';phase='submitted';distro=$name;location=$location;sha256=$hash;submittedUtc=[DateTime]::UtcNow.ToString('o');user=[Security.Principal.WindowsIdentity]::GetCurrent().Name;passed=$false;automaticReboot=$false}
$reserved=[IO.File]::Open($receipt,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
try{$bytes=[Text.Encoding]::UTF8.GetBytes(($record|ConvertTo-Json -Compress));$reserved.Write($bytes,0,$bytes.Length)}finally{$reserved.Dispose()}
try{
 $null=New-Item -ItemType Directory -Path $location -ErrorAction Stop
 $record.output=((& wsl.exe --import $name $location $package --version 2 2>&1) -join "`n").Replace([string][char]0,'');$record.exit=$LASTEXITCODE
 if($record.exit -ne 0){throw ('WSL import failed '+$record.exit)}
 $record.phase='imported';$record.passed=$true
}catch{$record.error=$_.Exception.Message}finally{$record.finishedUtc=[DateTime]::UtcNow.ToString('o');$record|ConvertTo-Json -Depth 5|Set-Content -LiteralPath $receipt -Encoding UTF8}
$record|ConvertTo-Json -Depth 5 -Compress
if(!$record.passed){exit 1}
'''
  if args.retry_confirmed_path_failure:
   # Only the observed terminal path error may use this explicit second
   # receipt. All live-distribution/directory/maintenance guards still apply.
   script=script.replace("'ubuntu-import.json'","'ubuntu-import-path-retry.json'",1)
   witness=r'''
$previous=Get-Content -LiteralPath (Join-Path $root 'ubuntu-import.json') -Raw|ConvertFrom-Json
if($previous.passed -or $previous.exit -ne -1 -or $previous.output -notmatch 'Wsl/ERROR_PATH_NOT_FOUND' -or $previous.location -ne 'C:\ProgramData\OpenSageTVVibe\WSL\SageTV-GPU' -or !$previous.finishedUtc){throw 'Original import is not the inspected terminal path failure'}
'''
   script=script.replace("if(!(Get-CimInstance",witness+"\nif(!(Get-CimInstance",1)
  try:code,out,error=remote_powershell(connection,script,timeout=210);print(out);assert code==0,error
  finally:connection.close()
  return
 if args.action=='stage-ubuntu':
  package=ROOT.parent.parent/'artifacts/temp/ubuntu-24.04.5-wsl-amd64.wsl'
  assert hashlib.sha256(package.read_bytes()).hexdigest()=='bb415d824822c4b878125729af451a5d18fb13d1cf5cbed9a7393ad64ac6039e'
  try:
   with paramiko.SFTPClient.from_transport(connection) as sftp:
    remote='C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/ubuntu-24.04.5-wsl-amd64.wsl'
    with sftp.open(remote,'wx') as stream:
     stream.set_pipelined(True)
     with package.open('rb') as source:
      while block:=source.read(1024*1024):stream.write(block)
   print(json.dumps({'staged':True,'sha256':'bb415d824822c4b878125729af451a5d18fb13d1cf5cbed9a7393ad64ac6039e','source':'Microsoft WSL DistributionInfo.json / Canonical Ubuntu release','path':remote}))
  finally:connection.close()
  return
 if args.action=='enable-hypervisor-boot':
  script=r'''
$root='C:\ProgramData\OpenSageTVVibe\commissioning\STOCK-011';$receipt=Join-Path $root 'hypervisor-boot.json'
if(Test-Path -LiteralPath $receipt){Get-Content -LiteralPath $receipt -Raw;exit 0}
$before=(& bcdedit.exe /enum '{current}') -join "`n";if($LASTEXITCODE -ne 0){throw 'BCD read failed'}
$result=& bcdedit.exe /set '{current}' hypervisorlaunchtype auto;if($LASTEXITCODE -ne 0){throw 'BCD hypervisor setting failed'}
$record=@{task='STOCK-011';before=$before;changedOnly='hypervisorlaunchtype=auto';observedUtc=[DateTime]::UtcNow.ToString('o');rebootPerformed=$false;lastBoot=(Get-CimInstance Win32_OperatingSystem).LastBootUpTime.ToUniversalTime().ToString('o')};$record|ConvertTo-Json|Set-Content -LiteralPath $receipt -Encoding UTF8;$record|ConvertTo-Json -Compress
'''
  try:code,out,error=w.powershell(connection,script,timeout=25);assert code==0,error;print(out)
  finally:connection.close()
  return
 if args.action=='hypervisor-inspect':
  script=r'''
@{bcdAll=((& bcdedit.exe /enum all) -join "`n");features=@(Get-WindowsOptionalFeature -Online -FeatureName Microsoft-Windows-Subsystem-Linux,VirtualMachinePlatform -ErrorAction SilentlyContinue);services=@(Get-Service vmcompute,WslService -ErrorAction SilentlyContinue|Select-Object Name,Status,StartType);dep=(Get-CimInstance Win32_OperatingSystem|Select-Object DataExecutionPrevention_Available,DataExecutionPrevention_Drivers);logs=@(Get-WinEvent -ListLog '*Hyper*' -ErrorAction SilentlyContinue|Select-Object LogName,RecordCount,IsEnabled)}|ConvertTo-Json -Depth 5 -Compress
'''.replace('Get-WindowsOptionalFeature -Online -FeatureName Microsoft-Windows-Subsystem-Linux,VirtualMachinePlatform -ErrorAction SilentlyContinue',"@('Microsoft-Windows-Subsystem-Linux','VirtualMachinePlatform')|ForEach-Object {Get-WindowsOptionalFeature -Online -FeatureName $_|Select-Object FeatureName,State}")
  try:code,out,error=w.powershell(connection,script,timeout=40);assert code==0,error;print(out)
  finally:connection.close()
  return
 if args.action=='wsl-info':
  try:
   code,out,error=w.powershell(connection,'wsl.exe --version; wsl.exe --status; wsl.exe --help',timeout=45)
   print(json.dumps({'exit':code,'output':out.replace('\x00',''),'error':error.replace('\x00','')}))
  finally:connection.close()
  return
 if args.action=='install-status':
  try:
   with paramiko.SFTPClient.from_transport(connection) as sftp:
    try:print('MSI bytes: '+str(sftp.stat('C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/wsl.3.0.5.0.x64.msi').st_size))
    except FileNotFoundError:pass
    for name in ('install-wsl.json','install-wsl.stdout.log','install-wsl.stderr.log','install-msi-start.json','install-msi-result.json','install-msi.stderr.log'):
     try:
      with sftp.open('C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/'+name,'rb') as stream:raw=stream.read()
     except FileNotFoundError:continue
     print(name+': '+raw.decode('utf-16' if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig',errors='replace').replace('\x00',''))
  finally:connection.close()
  return
 if args.action=='resume-msi-local':
  package=ROOT.parent.parent/'artifacts/temp/wsl.3.0.5.0.x64.msi'
  assert hashlib.sha256(package.read_bytes()).hexdigest()=='2313efc5873e3f8552f42e77f950fabd913c0289078fa89d2100f3421a525eaa'
  try:
   code,out,error=w.powershell(connection,r'''
$root='C:\ProgramData\OpenSageTVVibe\commissioning\STOCK-011';$receipt=Get-Content -LiteralPath (Join-Path $root 'install-msi-start.json') -Raw|ConvertFrom-Json
if((Test-Path -LiteralPath (Join-Path $root 'resume-msi-start.json')) -or (Test-Path -LiteralPath (Join-Path $root 'install-msi-result.json'))){throw 'Inspect existing installer result before resubmission'}
if(Test-Path -LiteralPath (Join-Path $root 'wsl.3.0.5.0.x64.msi')){throw 'Remote download exists; inspect it first'}
if(Get-Process msiexec -ErrorAction SilentlyContinue){throw 'An MSI installation is active'}
$process=Get-CimInstance Win32_Process -Filter ('ProcessId='+$receipt.pid)
if($process){
 if($process.CommandLine -notlike '*STOCK-011\install-msi.ps1*' -or [Math]::Abs(($process.CreationDate.ToUniversalTime()-[DateTime]::Parse($receipt.startedUtc).ToUniversalTime()).TotalMilliseconds) -gt 10){throw 'Original owned downloader identity mismatch'}
 Stop-Process -Id $process.ProcessId -ErrorAction Stop
}
@{stoppedOwnedDownload=[bool]$process;originalPid=$receipt.pid;originalProcessAbsent=!$process;reason='SSH child did not survive session close; use verified local package and bounded SYSTEM task'}|ConvertTo-Json -Compress
''',timeout=25);assert code==0,error;print(out,flush=True)
   with paramiko.SFTPClient.from_transport(connection) as sftp:
    remote='C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/wsl.3.0.5.0.x64.msi'
    with sftp.open(remote,'wx') as stream:
     stream.set_pipelined(True)
     with package.open('rb') as source:
      while block:=source.read(1024*1024):stream.write(block)
   code,out,error=w.powershell(connection,r'''
$root='C:\ProgramData\OpenSageTVVibe\commissioning\STOCK-011'
$taskName='Vibe226-WSLInstall'
if(Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue){throw 'Existing install task must be inspected, not replayed'}
$action=New-ScheduledTaskAction -Execute "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" -Argument ('-NoProfile -NonInteractive -ExecutionPolicy Bypass -File "'+(Join-Path $root 'install-msi.ps1')+'"')
$settings=New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Minutes 20)
$null=Register-ScheduledTask -TaskName $taskName -Action $action -Settings $settings -User SYSTEM -RunLevel Highest
$record=@{task='STOCK-011';scheduledTask=$taskName;submittedUtc=[DateTime]::UtcNow.ToString('o');automaticReboot=$false};$record|ConvertTo-Json -Compress|Set-Content -LiteralPath (Join-Path $root 'resume-msi-start.json') -Encoding UTF8
Start-ScheduledTask -TaskName $taskName;$record|ConvertTo-Json -Compress
''',timeout=30);assert code==0,error;print(out)
  finally:connection.close()
  return
 if args.action=='runtime-state':
  script=r'''
@{hypervisorPresent=(Get-CimInstance Win32_ComputerSystem).HypervisorPresent;bcd=((& bcdedit.exe /enum '{current}') -join "`n");installTask=(Get-ScheduledTaskInfo -TaskName Vibe226-WSLInstall -ErrorAction SilentlyContinue|Select-Object LastRunTime,LastTaskResult);installTaskState=[string](Get-ScheduledTask -TaskName Vibe226-WSLInstall -ErrorAction SilentlyContinue|Select-Object -ExpandProperty State);hypervisorEvents=@(Get-WinEvent -FilterHashtable @{LogName='System';ProviderName='Microsoft-Windows-Hyper-V-Hypervisor';StartTime=(Get-Date).AddHours(-2)} -MaxEvents 5 -ErrorAction SilentlyContinue|Select-Object TimeCreated,Id,Message);processes=@(Get-CimInstance Win32_Process|Where-Object {$_.Name -match 'wsl|msiexec|powershell'}|Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine);software=@(Get-ItemProperty 'HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*' -ErrorAction SilentlyContinue|Where-Object {$_.DisplayName -match 'Windows Subsystem for Linux'}|Select-Object DisplayName,DisplayVersion)}|ConvertTo-Json -Depth 5 -Compress
'''
  try:code,out,error=w.powershell(connection,script,timeout=25);assert code==0,error;print(out)
  finally:connection.close()
  return
 if args.action=='install-msi':
  remote='C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/install-msi.ps1'
  installer=r'''
$ErrorActionPreference='Stop';$ProgressPreference='SilentlyContinue'
$root='C:\ProgramData\OpenSageTVVibe\commissioning\STOCK-011'
$record=@{task='STOCK-011';stage='wsl-msi';version='3.0.5.0';startedUtc=[DateTime]::UtcNow.ToString('o');passed=$false}
try{
 $package=Join-Path $root 'wsl.3.0.5.0.x64.msi'
 if(!(Test-Path -LiteralPath $package)){Invoke-WebRequest -UseBasicParsing -Uri 'https://github.com/microsoft/WSL/releases/download/3.0.5/wsl.3.0.5.0.x64.msi' -OutFile $package}
 $hash=(Get-FileHash -LiteralPath $package -Algorithm SHA256).Hash.ToLower()
 if($hash -ne '2313efc5873e3f8552f42e77f950fabd913c0289078fa89d2100f3421a525eaa'){throw 'Official release MSI hash mismatch'}
 $signature=Get-AuthenticodeSignature -LiteralPath $package
 if($signature.Status -ne 'Valid' -or $signature.SignerCertificate.Subject -notmatch 'O=Microsoft Corporation'){throw 'Microsoft MSI signature invalid'}
 $record.sha256=$hash;$record.signer=$signature.SignerCertificate.Subject
 $log=Join-Path $root 'install-msi.log'
 $process=Start-Process msiexec.exe -ArgumentList @('/i',('"'+$package+'"'),'/qn','/norestart','/L*v',('"'+$log+'"')) -WindowStyle Hidden -Wait -PassThru
 $record.exit=$process.ExitCode;$record.restartRequired=$process.ExitCode -eq 3010
 if($process.ExitCode -notin @(0,3010)){throw ('MSI failed '+$process.ExitCode)}
 $record.passed=$true
}catch{$record.error=$_.Exception.Message}finally{$record.finishedUtc=[DateTime]::UtcNow.ToString('o');$record|ConvertTo-Json -Depth 5|Set-Content -LiteralPath (Join-Path $root 'install-msi-result.json') -Encoding UTF8}
'''
  try:
   with paramiko.SFTPClient.from_transport(connection) as sftp:
    with sftp.open(remote,'wx') as stream:stream.write(installer.encode('utf-8-sig'))
   script=r'''
$root='C:\ProgramData\OpenSageTVVibe\commissioning\STOCK-011'
$receipt=Join-Path $root 'install-msi-start.json'
if(Test-Path -LiteralPath $receipt){throw 'MSI already submitted; inspect result/log before resubmission'}
$process=Start-Process powershell.exe -ArgumentList @('-NoProfile','-NonInteractive','-ExecutionPolicy','Bypass','-File',(Join-Path $root 'install-msi.ps1')) -WindowStyle Hidden -RedirectStandardOutput (Join-Path $root 'install-msi.stdout.log') -RedirectStandardError (Join-Path $root 'install-msi.stderr.log') -PassThru
$record=@{task='STOCK-011';pid=$process.Id;startedUtc=$process.StartTime.ToUniversalTime().ToString('o');automaticReboot=$false};$record|ConvertTo-Json -Compress|Set-Content -LiteralPath $receipt -Encoding UTF8;$record|ConvertTo-Json -Compress
'''
   code,out,error=w.powershell(connection,script,timeout=30);assert code==0,error;print(out)
  finally:connection.close()
  return
 if args.action=='install-wsl':
  # One persistent, exclusive install receipt prevents ambiguous SSH timeouts
  # from launching a second installer. Inspect the receipt/process, never replay.
  script=r'''
$root='C:\ProgramData\OpenSageTVVibe\commissioning\STOCK-011'
$null=New-Item -ItemType Directory -Path $root -Force
$receipt=Join-Path $root 'install-wsl.json'
if(Test-Path -LiteralPath $receipt){Get-Content -LiteralPath $receipt -Raw;exit 0}
$cpu=Get-CimInstance Win32_Processor
if(@($cpu|Where-Object {!$_.VirtualizationFirmwareEnabled -or !$_.SecondLevelAddressTranslationExtensions}).Count){throw 'Firmware virtualization/SLAT required'}
foreach($name in @('Microsoft-Windows-Subsystem-Linux','VirtualMachinePlatform')){if((Get-WindowsOptionalFeature -Online -FeatureName $name).State -ne 'Enabled'){throw 'Enable WSL/VMP first'}}
$stdout=Join-Path $root 'install-wsl.stdout.log';$stderr=Join-Path $root 'install-wsl.stderr.log'
$reserve=[IO.File]::Open($receipt,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
try{
 $process=Start-Process -FilePath "$env:SystemRoot\System32\wsl.exe" -ArgumentList @('--install','--no-distribution','--web-download') -WindowStyle Hidden -RedirectStandardOutput $stdout -RedirectStandardError $stderr -PassThru
 $record=@{task='STOCK-011';action='install-wsl';pid=$process.Id;startedUtc=$process.StartTime.ToUniversalTime().ToString('o');arguments='--install --no-distribution --web-download';stdout=$stdout;stderr=$stderr;automaticReboot=$false}
 $bytes=[Text.Encoding]::UTF8.GetBytes(($record|ConvertTo-Json -Compress));$reserve.Write($bytes,0,$bytes.Length)
}finally{$reserve.Dispose()}
$record|ConvertTo-Json -Compress
'''
  try:
   code,out,error=remote_powershell(connection,script,timeout=45);assert code==0,error
   print(out)
  finally:connection.close()
  return
 script=r'''
$service=Get-CimInstance Win32_Service -Filter "Name='SageTV64'"
$features=@('Microsoft-Windows-Subsystem-Linux','VirtualMachinePlatform')|ForEach-Object {$feature=Get-WindowsOptionalFeature -Online -FeatureName $_;@{name=$_.ToString();state=$feature.State.ToString()}}
$computer=Get-CimInstance Win32_ComputerSystem
@{hostName=$env:COMPUTERNAME;hypervisorPresent=$computer.HypervisorPresent;os=(Get-CimInstance Win32_OperatingSystem|Select-Object Caption,Version,BuildNumber,LastBootUpTime);cpu=@(Get-CimInstance Win32_Processor|Select-Object Name,VirtualizationFirmwareEnabled,SecondLevelAddressTranslationExtensions);memoryBytes=$computer.TotalPhysicalMemory;systemDisk=(Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='C:'"|Select-Object Size,FreeSpace);nativeService=($service|Select-Object Name,State,StartMode,StartName);features=@($features);gpu=@(Get-CimInstance Win32_VideoController|Select-Object Name,DriverVersion);wslVersion=((& wsl.exe --version) -join "`n").Replace([string][char]0,'')}|ConvertTo-Json -Depth 5 -Compress
'''
 try:code,out,error=w.powershell(connection,script,timeout=45);assert code==0,error;host=json.loads(out)
 finally:connection.close()
 report={'task':'STOCK-011','action':args.action,'observedUtc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'host':host,'readOnly':True}
 folder=ROOT/'artifacts/active/STOCK-011';folder.mkdir(parents=True,exist_ok=True);path=folder/(time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())+'-preflight.json');assert not path.exists();path.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));print('REPORT '+str(path))
if __name__=='__main__':main()
