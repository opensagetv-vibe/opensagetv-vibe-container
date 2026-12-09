import importlib.util
from pathlib import Path
import unittest
from unittest.mock import Mock

path = Path(__file__).resolve().parents[1] / 'deploy/windows226/wait-exclusive-ports.py'
spec = importlib.util.spec_from_file_location('exclusive_ports', path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ExclusivePorts(unittest.TestCase):
    def test_ready_does_not_wait(self):
        sleep = Mock()
        module.wait_for_ports(probe=Mock(), clock=lambda: 0, sleep=sleep)
        sleep.assert_not_called()

    def test_transient_bind_is_bounded_observation_not_lifecycle_replay(self):
        probe = Mock(side_effect=[OSError('busy'), None])
        sleep = Mock()
        module.wait_for_ports(probe=probe, clock=lambda: 0, sleep=sleep)
        self.assertEqual(probe.call_count, 2)
        sleep.assert_called_once_with(1)

    def test_busy_refuses_startup_at_deadline(self):
        with self.assertRaises(TimeoutError):
            module.wait_for_ports(timeout=0, probe=Mock(side_effect=OSError('busy')),
                                  clock=lambda: 0, sleep=Mock())

    def test_shared_ports_are_explicit(self):
        self.assertEqual(module.PORTS, (7818, 8080, 8270, 31099, 31910, 42024))

    def test_mirrored_port_release_can_exceed_sixty_seconds(self):
        elapsed = [0]
        def probe():
            if elapsed[0] < 120:
                raise OSError('mirrored Windows port not released')
        module.wait_for_ports(probe=probe, clock=lambda: elapsed[0],
                              sleep=lambda seconds: elapsed.__setitem__(0, elapsed[0] + seconds))
        self.assertEqual(elapsed[0], 120)
        service = (path.parent / 'sagetv226-wsl.service').read_text()
        self.assertIn('TimeoutStartSec=240', service)


if __name__ == '__main__':
    unittest.main()
