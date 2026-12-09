"""Read-only commissioning safety contracts; not Windows/WSL hardware proof."""
import ast
import importlib.util
import io
import json
import stat
import tempfile
from types import SimpleNamespace
from pathlib import Path
import unittest
from unittest.mock import patch,Mock

SOURCE=Path(__file__).resolve().parents[1]/'scripts/commission-wsl226.py'
spec=importlib.util.spec_from_file_location('commission_wsl',SOURCE)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)

class PrefixSftp:
 def __init__(self,data,mode=stat.S_IFREG|0o600):self.data=data;self.mode=mode
 def lstat(self,path):
  if self.data is None:raise FileNotFoundError(path)
  return SimpleNamespace(st_mode=self.mode,st_size=len(self.data))
 def open(self,path,mode):
  assert mode=='rb','Verification must not write remote data'
  return io.BytesIO(self.data)

class WslCommissioning(unittest.TestCase):
 def test_mounted_transport_keeps_owner_enrolment_and_exact_identity(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);(root/'config').mkdir()
   config=root/'config/windows226.local.json'
   config.write_text(json.dumps({'host':'192.168.10.226','stock':True,'testIdentity':'owner'}))
   helper=root/'test-transport.py';helper.write_text('def configuration(): return {"testIdentity":"wrong-layout"}\n')
   with patch.object(module,'ROOT',root),patch.object(module,'windows_helper_path',return_value=helper):
    loaded=module.windows()
    self.assertEqual(loaded.configuration()['testIdentity'],'owner')
    for value in ({'host':'192.168.10.185','stock':True},{'host':'192.168.10.226','stock':False}):
     config.write_text(json.dumps(value))
     with self.assertRaises(RuntimeError):loaded.configuration()

 def test_windows_transport_supports_only_known_workspace_layouts(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);owner=root/'container';mounted=root/'project'
   with self.assertRaises(RuntimeError):module.windows_helper_path(owner,mounted)
   candidate=mounted/'code/mim/tests/windows_qualification.py';candidate.parent.mkdir(parents=True);candidate.write_text('# mounted transport')
   self.assertEqual(module.windows_helper_path(owner,mounted),candidate)
   sibling=owner.parent/'opensagetv-vibe-ffmpeg-mim/code/mim/tests/windows_qualification.py';sibling.parent.mkdir(parents=True);sibling.write_text('# native transport')
   self.assertEqual(module.windows_helper_path(owner,mounted),sibling)

 def test_cuda_cache_is_private_scoped_state_not_broad_appdata_repair(self):
  script=(SOURCE.parents[1]/'deploy/windows226/initialize-cuda-cache.sh').read_text()
  for guard in ('--commission-sagetv-wsl','WSL_DISTRO_NAME:-} == SageTV-GPU','realpath /srv/sagetv226/appdata','! -L "$parent"','! -L "$cache"','1000:1000:700'):
   self.assertIn(guard,script)
  self.assertIn('install -d -o 1000 -g 1000 -m 0700',script)
  for forbidden in ('chown -R','chmod -R','Sage.jar','Sage.properties','rm -','--shutdown'):
   self.assertNotIn(forbidden,script)

 def test_vaapi_is_an_explicit_host_only_overlay(self):
  overlay=(SOURCE.parents[1]/'deploy/windows226/compose.vaapi.yaml').read_text()
  for value in ('/dev/dri/renderD128','/dev/dri/card0','GALLIUM_DRIVER: d3d12','LIBVA_DRIVER_NAME: d3d12','MESA_D3D12_DEFAULT_ADAPTER_NAME: NVIDIA','group_add: ["44", "992"]'):
   self.assertIn(value,overlay)
  for forbidden in ('Sage.jar','privileged:','entrypoint:','VERSION:','/var/media','/opt/sagetv'):
   self.assertNotIn(forbidden,overlay)

 def test_amd_profile_is_explicit_standalone_and_preserves_shared_defaults(self):
  profile=(SOURCE.parents[1]/'deploy/windows226/compose.amd.yaml').read_text()
  for value in ('runtime: runc','MESA_D3D12_DEFAULT_ADAPTER_NAME: AMD','LIBVA_DRIVER_NAME: d3d12','GALLIUM_DRIVER: d3d12','/dev/dxg:/dev/dxg','/dev/dri/card0:/dev/dri/card0','/dev/dri/renderD128:/dev/dri/renderD128','${WSL_VIDEO_GID:?','${WSL_RENDER_GID:?','/mnt/sagetv175:/var/media:ro','/srv/sagetv226/appdata:/opt/sagetv','/usr/lib/wsl:/usr/lib/wsl:ro'):
   self.assertIn(value,profile)
  for value in ('driver: nvidia','GPU-4aa88507','privileged:','entrypoint:','Sage.jar','Sage.properties','NVIDIA_DRIVER_CAPABILITIES'):
   self.assertNotIn(value,profile)
  original=(SOURCE.parents[1]/'deploy/windows226/compose.yaml').read_text()
  self.assertIn('GPU-4aa88507-59d0-deeb-28f8-c4553f692ae1',original)
  self.assertNotIn('MESA_D3D12_DEFAULT_ADAPTER_NAME: AMD',original)

 def setUp(self):
  self.text=SOURCE.read_text()
  tree=ast.parse(self.text)
  self.script=next(node.value for node in ast.walk(tree) if isinstance(node,ast.Constant) and isinstance(node.value,str) and 'ubuntu-import.json' in node.value)

 def test_maintenance_guards_precede_import(self):
  for guard in ('HypervisorPresent','Component Based Servicing\\RebootPending','Auto Update\\RebootRequired','Get-Process TiWorker,SetupHost,WindowsUpdateBox'):
   self.assertLess(self.script.index(guard),self.script.index('wsl.exe --import'))

 def test_exact_installation_and_verified_archive(self):
  for token in ("$name='SageTV-GPU'",'OpenSageTVVibe\\WSL\\SageTV-GPU','bb415d824822c4b878125729af451a5d18fb13d1cf5cbed9a7393ad64ac6039e','Get-FileHash','--version 2'):
   self.assertIn(token,self.script)
  self.assertLess(self.script.index('Existing installation directory'),self.script.index('wsl.exe --import'))
  self.assertLess(self.script.index('Existing distribution'),self.script.index('wsl.exe --import'))

 def test_no_ambiguous_replay_or_native_service_mutation(self):
  self.assertIn('Import already submitted',self.script)
  self.assertLess(self.script.index('[IO.FileMode]::CreateNew'),self.script.index('wsl.exe --import'))
  self.assertIn("$record.phase='imported'",self.script)
  for token in ('--unregister','--shutdown','Restart-Computer','Stop-Service','Set-Service','Remove-Item','Sage.properties','Sage.jar'):
   self.assertNotIn(token,self.script)

 def test_bootstrap_is_dedicated_wsl_host_only(self):
  script=(SOURCE.parents[1]/'deploy/windows226/bootstrap-wsl.sh').read_text()
  for token in ('--commission-sagetv-wsl','microsoft-standard-WSL2','WSL_DISTRO_NAME:-} == SageTV-GPU','VERSION_ID == 24.04','/dev/dxg'):
   self.assertIn(token,script)
  self.assertIn('nvidia-container-toolkit',script)
  self.assertNotIn('apt-get install -y nvidia-driver',script)
  self.assertNotIn('Sage.jar',script)
  self.assertNotIn('Sage.properties',script)
  self.assertIn('docker ps -aq',script)

 def test_network_restart_is_scoped_and_firewall_is_bounded(self):
  tree=ast.parse(self.text)
  script=next(node.value for node in ast.walk(tree) if isinstance(node,ast.Constant) and isinstance(node.value,str) and '$taskName=\'Vibe226-SageTV-WSL\'' in node.value)
  self.assertIn('wsl.exe --terminate SageTV-GPU',script)
  self.assertNotIn('--shutdown',script)
  self.assertIn('Preserve unrelated WSL distributions',script)
  self.assertIn('Preserve existing Docker workloads',script)
  self.assertIn('192.168.10.0/24',script)
  self.assertNotIn('DefaultInboundAction Allow',script)
  self.assertIn('-LogonType S4U',script)
  self.assertNotIn('-Password',script)

 def test_archive_resumes_only_an_identical_owned_prefix(self):
  with tempfile.TemporaryDirectory() as folder:
   package=Path(folder)/'owned.tar';package.write_bytes(b'abcdefgh')
   for data in (b'',b'abcd',b'abcdefgh'):
    self.assertEqual(module.verified_resume_offset(PrefixSftp(data),'owned.tar',package,True),len(data))
   for fake in (PrefixSftp(b'abXY'),PrefixSftp(b'abcdefghi'),PrefixSftp(b'ab',stat.S_IFLNK|0o600),PrefixSftp(None)):
    with self.assertRaises(RuntimeError):module.verified_resume_offset(fake,'owned.tar',package,True)
   with self.assertRaises(RuntimeError):module.verified_resume_offset(PrefixSftp(b'ab'),'owned.tar',package,False)
   self.assertEqual(module.verified_resume_offset(PrefixSftp(None),'owned.tar',package,False),0)

 def test_paced_upload_preserves_prefix_and_checks_size(self):
  class DiskSftp:
   def lstat(self,path):return Path(path).lstat()
   def open(self,path,mode):return Path(path).open(mode.replace('wx','xb'))
  with tempfile.TemporaryDirectory() as folder,patch.object(module.time,'sleep'):
   package=Path(folder)/'source.zip';package.write_bytes(b'abcdefgh')
   remote=Path(folder)/'staged.zip';fake=DiskSftp()
   first=module.upload_verified_prefix(fake,str(remote),package,bytes_per_second=4)
   self.assertEqual(first['uploadedBytes'],8);self.assertEqual(remote.read_bytes(),package.read_bytes())
   with self.assertRaises(RuntimeError):module.upload_verified_prefix(fake,str(remote),package)
   remote.write_bytes(b'abcd')
   resumed=module.upload_verified_prefix(fake,str(remote),package,resume=True,bytes_per_second=4)
   self.assertEqual(resumed['resumedBytes'],4);self.assertEqual(resumed['uploadedBytes'],4)
   self.assertEqual(remote.read_bytes(),b'abcdefgh')
   remote.write_bytes(b'WRONG')
   with self.assertRaises(RuntimeError):module.upload_verified_prefix(fake,str(remote),package,resume=True)
   self.assertEqual(remote.read_bytes(),b'WRONG')

 def test_upload_rate_cannot_disable_safeguard(self):
  for rate in (0,-1,True,None,16*1024*1024+1):
   with self.assertRaises(ValueError):module.upload_verified_prefix(None,'unused',Path('unused'),bytes_per_second=rate)

 def test_loaded_image_requires_archive_and_runtime_identity(self):
  tree=ast.parse(self.text)
  script=next(n.value for n in ast.walk(tree) if isinstance(n,ast.Constant) and isinstance(n.value,str) and "'image-load.json'" in n.value)
  self.assertLess(script.index('Get-FileHash'),script.index('docker load'))
  self.assertLess(script.index('[IO.FileMode]::CreateNew'),script.index('docker load'))
  self.assertIn('Inspect existing image load',script)
  self.assertIn('Preserve existing WSL workloads',script)
  self.assertIn('$record.actualImage -ne $record.expectedImage',script)
  for forbidden in ('Stop-Service','Sage.jar','--force','docker run'):
   self.assertNotIn(forbidden,script)

 def test_network_apply_waits_for_actual_vm_exit(self):
  tree=ast.parse(self.text)
  script=next(n.value for n in ast.walk(tree) if isinstance(n,ast.Constant) and isinstance(n.value,str) and 'WSL VM still active' in n.value)
  self.assertIn("$names.Count -ne 1",script)
  self.assertIn('Preserve existing containers',script)
  self.assertIn('Keeper identity differs',script)
  self.assertLess(script.index('Stop-ScheduledTask'),script.index('wsl.exe --terminate SageTV-GPU'))
  self.assertIn('Get-Process -Name vmmemWSL',script)
  self.assertIn('AddSeconds(70)',script)
  self.assertNotIn('--shutdown',script)
  self.assertIn("$mode -ne 'mirrored'",script)

 def test_lost_host_cleanup_is_bounded_and_keeps_original_error(self):
  connection=SimpleNamespace(channel_timeout=3600)
  files=Mock();manager=Mock();manager.__enter__=Mock(return_value=files);manager.__exit__=Mock(return_value=False)
  with patch.object(module.paramiko.SFTPClient,'from_transport',return_value=manager):
   with module.bounded_sftp(connection) as selected:
    self.assertIs(selected,files);self.assertEqual(connection.channel_timeout,12)
   files.get_channel.return_value.settimeout.assert_called_once_with(12)
   self.assertEqual(connection.channel_timeout,3600)
  with patch.object(module.paramiko.SFTPClient,'from_transport',side_effect=TimeoutError('offline')):
   with self.assertWarnsRegex(RuntimeWarning,'command-owned.ps1'):
    module.retire_remote_script(connection,'C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/command-owned.ps1')
   self.assertEqual(connection.channel_timeout,3600)
   with self.assertRaisesRegex(RuntimeError,'original ordered control failure'):
    with self.assertWarns(RuntimeWarning):
     try:raise RuntimeError('original ordered control failure')
     finally:module.retire_remote_script(connection,'C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/command-owned.ps1')

 def test_amd_image_preflight_is_explicit_and_keeps_mount_guards(self):
  text=(SOURCE.parents[1]/'deploy/windows226/sagetv226-amd.conf').read_text()
  self.assertIn('[Service]\nExecStartPre=\n',text)
  self.assertIn('mountpoint -q /mnt/sagetv175\n',text)
  self.assertIn('mountpoint -q /mnt/sagetv175-guide\n',text)
  self.assertIn('ExecStartPre=/usr/bin/docker compose config --quiet',text)
  self.assertNotIn('docker image inspect',text)
  for forbidden in ('ExecStart=','ExecStop=','Sage.jar','nvidia','restart'):
   self.assertNotIn(forbidden,text)

if __name__=='__main__':unittest.main()
