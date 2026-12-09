"""Read-only Compose/systemd contracts for STOCK-006; no deployment mutation."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
DEPLOY = ROOT / 'deploy/ubuntu225'


class UbuntuDeploymentTest(unittest.TestCase):
    def config(self, extra=None):
        if not shutil.which('docker'):
            self.skipTest('Docker Compose unavailable; not runtime qualification')
        probe = subprocess.run(['docker', 'compose', 'version'], capture_output=True,
                               text=True, timeout=10)
        if probe.returncode:
            self.skipTest('Docker CLI has no Compose plugin; not runtime qualification')
        cmd = ['docker', 'compose', '-f', str(DEPLOY/'compose.yaml')]
        if extra:
            cmd += ['-f', str(DEPLOY/extra)]
        env=dict(os.environ,NVIDIA_GPU_UUID='GPU-00000000-0000-0000-0000-000000000001')
        result = subprocess.run(cmd + ['config', '--format', 'json'], env=env,
                                capture_output=True, text=True, check=True)
        return json.loads(result.stdout)['services']['sagetv']

    def test_stock_host_nonprivileged(self):
        cfg = self.config()
        self.assertEqual(cfg['image'], 'sagetvopen/sagetv-server-java11-gpu:stock008-05ee6f6')
        self.assertEqual(cfg['container_name'], 'sagetvopen-sagetv-server-java11-gpu')
        self.assertEqual(cfg['network_mode'], 'host')
        self.assertFalse(cfg.get('privileged', False))
        self.assertEqual(cfg['restart'], 'no')
        self.assertNotIn('devices', cfg)
        self.assertNotIn('runtime', cfg)
        self.assertEqual(cfg['environment']['NVIDIA_VISIBLE_DEVICES'], 'void')

    def test_storage_isolation(self):
        cfg = self.config()
        mounts = {v['target']: v for v in cfg['volumes']}
        self.assertTrue(mounts['/var/media']['read_only'])
        self.assertTrue(mounts['/guide']['read_only'])
        self.assertEqual(mounts['/var/tv']['source'], '/mnt/sagetv175/OpenSageTV_Vibe_Test225_Recordings')
        self.assertEqual(mounts['/opt/sagetv']['source'], '/srv/sagetv225/appdata')
        self.assertNotIn('/var/run/docker.sock', mounts)

    def test_amd_is_explicit(self):
        cfg = self.config('compose.amd.yaml')
        self.assertEqual(cfg['environment']['GPU_VENDOR'], 'amd')
        self.assertEqual(cfg['devices'][0]['source'], '/dev/dri')
        # An omitted runtime could inherit a host's NVIDIA default after a
        # physical card swap. The dedicated AMD profile must override it.
        self.assertEqual(cfg['runtime'], 'runc')
        self.assertEqual(cfg['environment']['NVIDIA_VISIBLE_DEVICES'], 'void')

    def test_nvidia_is_explicit(self):
        cfg = self.config('compose.nvidia.yaml')
        self.assertEqual(cfg['runtime'], 'nvidia')
        self.assertEqual(cfg['environment']['NVIDIA_VISIBLE_DEVICES'], 'GPU-00000000-0000-0000-0000-000000000001')

    def test_service_requires_mounted_storage(self):
        service = (DEPLOY/'sagetv225.service').read_text()
        self.assertIn('RequiresMountsFor=/mnt/sagetv175 /mnt/sagetv175-guide', service)
        self.assertIn('ExecStartPre=/usr/bin/mountpoint -q /mnt/sagetv175\n', service)
        self.assertIn('ExecStartPre=/usr/bin/mountpoint -q /mnt/sagetv175-guide\n', service)
        self.assertIn('--abort-on-container-exit --exit-code-from sagetv', service)
        self.assertIn('Restart=always', service)


if __name__ == '__main__':
    unittest.main()
