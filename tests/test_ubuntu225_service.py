"""Image retirement must not leave a boot dependency on the old GPU tag."""
from pathlib import Path
import unittest


class ComposeService(unittest.TestCase):
    def test_service_checks_actual_compose_without_hardcoded_image(self):
        root=Path(__file__).resolve().parents[1]/'deploy/ubuntu225'
        source=(root/'sagetv225.service').read_text()
        self.assertIn('ExecStartPre=/usr/bin/docker compose config --quiet',source)
        self.assertNotIn('docker image inspect',source)
        self.assertIn('WorkingDirectory=/srv/sagetv225',source)
        self.assertIn('RequiresMountsFor=/mnt/sagetv175 /mnt/sagetv175-guide',source)
        self.assertIn('pull_policy: never',(root/'compose.yaml').read_text())


if __name__=='__main__':unittest.main()
