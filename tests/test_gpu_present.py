import importlib.util
import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SOURCE=Path(__file__).resolve().parents[1]/'deploy/ubuntu225/gpu-present.py'
spec=importlib.util.spec_from_file_location('gpu_present',SOURCE)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)


class HardwarePresence(unittest.TestCase):
    def add(self,root,pci,vendor,kind):
        device=root/pci;device.mkdir()
        (device/'vendor').write_text(vendor);(device/'class').write_text(kind)

    def test_absent_and_amd_only_never_request_nvidia(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            self.assertFalse(module.present('nvidia',root))
            self.add(root,'0000:04:00.0','0x1002','0x030000')
            self.assertTrue(module.present('amd',root))
            self.assertFalse(module.present('nvidia',root))
            self.assertFalse(module.present('intel',root))

    def test_vendor_audio_is_not_a_graphics_card(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.add(root,'0000:04:00.1','0x10de','0x040300')
            self.assertFalse(module.present('nvidia',root))
            self.add(root,'0000:04:00.0','0x10de','0x030200')
            self.assertTrue(module.present('nvidia',root))

    def test_mixed_intel_and_nvidia(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.add(root,'0000:00:02.0','0x8086','0x030000')
            self.add(root,'0000:04:00.0','0x10de','0x030000')
            self.assertTrue(module.present('intel',root));self.assertTrue(module.present('nvidia',root))

    def test_no_vendor_process_or_module_side_effect(self):
        source=SOURCE.read_text()
        self.assertNotIn('import subprocess',source)
        self.assertNotIn('os.system',source)
        self.assertIn("int((device/'class').read_text().strip(),16)>>16==3",source)

    def test_absent_exit_cannot_match_powerd_success_status_one(self):
        with patch('sys.argv',['gpu-present.py','--vendor','nvidia']),patch.object(module,'present',return_value=False):
            self.assertEqual(77,module.main())
        with patch('sys.argv',['gpu-present.py','--vendor','nvidia']),patch.object(module,'present',return_value=True):
            self.assertEqual(0,module.main())

    def test_unreadable_pci_inventory_also_skips_not_powerd_success_one(self):
        for failure in (PermissionError(),FileNotFoundError()):
            message=io.StringIO()
            with patch('sys.argv',['gpu-present.py','--vendor','nvidia']),patch.object(module,'present',side_effect=failure),contextlib.redirect_stderr(message):
                self.assertEqual(77,module.main())
            self.assertIn('presence unavailable',message.getvalue())


if __name__=='__main__':unittest.main()
