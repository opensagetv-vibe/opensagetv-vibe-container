"""Image upgrades can preserve an older supported installed stock release."""
from pathlib import Path
import unittest


class InstalledStockReference(unittest.TestCase):
    def test_verifier_uses_installed_release_not_baked_default(self):
        source=(Path(__file__).resolve().parents[1]/'scripts/verify-ubuntu225.py').read_text()
        self.assertIn('sha256sum -c .sagetv-gpu-stock/protected.sha256',source)
        self.assertIn('cat .sagetv-gpu-stock/release.json',source)
        self.assertNotIn('sha256sum -c /usr/local/share/sagetv-stock/protected.sha256',source)
        self.assertIn("stock.count(': OK') != 20",source)

    def test_native_amd_inventory_keeps_owned_output_boundary(self):
        source=(Path(__file__).resolve().parents[1]/'scripts/verify-ubuntu225.py').read_text()
        self.assertIn("(ROOT/'artifacts/active/STOCK-013').resolve()",source)
        self.assertIn("(ROOT/'artifacts/results/STOCK-013').resolve()",source)
        self.assertIn('any(output.is_relative_to(p) for p in allowed)',source)


if __name__=='__main__':unittest.main()
