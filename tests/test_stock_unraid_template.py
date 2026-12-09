import importlib.util
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('stock_template', ROOT/'scripts/update-stock-unraid-template.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class StockTemplateTests(unittest.TestCase):
    def test_exact_target_and_preservation(self):
        data = b'''<Container><Name>sagetv-vibe-server-u26-gpu-j11</Name>
          <MyIP>192.168.10.232</MyIP><Repository>old</Repository>
          <Privileged>true</Privileged><Project>old</Project><Overview>old</Overview>
          <Config Target="/opt/sagetv" Type="Path" Default="old">old</Config>
          <Config Target="/dev/dri" Type="Device">/dev/dri</Config>
          <Config Target="/var/media" Type="Path">/mnt/user/media</Config>
          <Config Target="JAVA_MEM_MB" Type="Variable">2048</Config>
          <Config Target="OPT_COMSKIP" Type="Variable">Y</Config></Container>'''
        updated = module.revised(data)
        root = ET.fromstring(updated)
        self.assertEqual(module.TAG, root.findtext('Repository'))
        self.assertEqual('false', root.findtext('Privileged'))
        values = {n.get('Target'): n.text for n in root.findall('Config')}
        self.assertEqual(module.APPDATA, values['/opt/sagetv'])
        self.assertEqual('/dev/dri', values['/dev/dri'])
        self.assertEqual('/mnt/user/media', values['/var/media'])
        self.assertEqual('2048', values['JAVA_MEM_MB'])
        self.assertNotIn('OPT_COMSKIP', values)
        self.assertEqual(updated, module.revised(updated))
        with self.assertRaises(ValueError): module.revised(data.replace(b'.232', b'.175'))


if __name__ == '__main__': unittest.main()
