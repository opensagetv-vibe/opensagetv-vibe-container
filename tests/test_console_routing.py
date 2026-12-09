import importlib.util
from pathlib import Path
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / 'deploy/ubuntu225/console-routing.py'
spec = importlib.util.spec_from_file_location('console_routing', SOURCE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ConsoleRoutingTests(unittest.TestCase):
    def add(self, root, number, vendor, chip, driver):
        fb = root / ('fb' + str(number))
        (fb / 'device').mkdir(parents=True)
        (fb / 'device/vendor').write_text(vendor)
        (fb / 'device/device').write_text(chip)
        (fb / 'name').write_text(driver)

    def test_identity_not_enumeration(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.add(root, 4, '0x1002', '0x7340', 'amdgpudrmfb')
            self.add(root, 7, '0x1002', '0x9616', 'radeondrmfb')
            (root / 'fb0').mkdir()
            self.assertEqual({'rx5500': 4, 'onboard': 7}, module.identify(root))

    def test_missing_optional_gpu_preserves_available_console(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.add(root, 0, '0x1002', '0x9616', 'radeondrmfb')
            self.assertEqual({'onboard':0},module.identify(root))
            self.add(root, 1, '0x1002', '0xffff', 'amdgpudrmfb')
            self.assertEqual({'onboard':0},module.identify(root))
            self.add(root, 2, '0x1002', '0x7340', 'amdgpudrmfb')
            self.add(root, 3, '0x1002', '0x7340', 'amdgpudrmfb')
            with self.assertRaises(RuntimeError):
                module.identify(root)

    def test_single_or_absent_display_is_not_boot_failure(self):
        self.assertEqual([(1,'rx5500')],module.assignments({'rx5500':0}))
        self.assertEqual([(1,'onboard')],module.assignments({'onboard':0}))
        self.assertEqual([],module.assignments({}))
        self.assertEqual([(1,'rx5500'),(2,'onboard')],module.assignments({'rx5500':4,'onboard':7}))


if __name__ == '__main__':
    unittest.main()
