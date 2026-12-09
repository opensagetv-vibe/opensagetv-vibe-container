from pathlib import Path
import unittest


class LocalAutologin(unittest.TestCase):
    def test_only_normal_local_getty_command_changes(self):
        source=(Path(__file__).resolve().parents[1]/'deploy/ubuntu225/local-autologin.conf').read_text()
        self.assertIn('ExecStart=\nExecStart=-/usr/sbin/agetty --autologin jzhvymetal',source)
        self.assertNotIn('sshd_config',source)
        self.assertNotIn('PasswordAuthentication',source)
        self.assertNotIn('sudoers',source)


if __name__=='__main__':unittest.main()
