"""Catalog updates preserve manager ownership and refuse unreviewed replacement."""
import hashlib
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('stock_catalog', ROOT/'scripts/stage-stock-plugin-catalog.py')
catalog = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(catalog)


class CatalogTests(unittest.TestCase):
    def test_new_and_identical_catalog_are_not_replacements(self):
        self.assertFalse(catalog.catalog_update(b'', b'new', ''))
        self.assertFalse(catalog.catalog_update(b'same', b'same', ''))

    def test_replacement_requires_exact_previous_digest(self):
        with self.assertRaises(RuntimeError):
            catalog.catalog_update(b'original', b'new', '')
        with self.assertRaises(RuntimeError):
            catalog.catalog_update(b'original', b'new', '0'*64)
        self.assertTrue(catalog.catalog_update(b'original', b'new', hashlib.sha256(b'original').hexdigest()))

    def test_malformed_expected_hash_rejected(self):
        for value in ('../other', 'ABC', 'a'*63, 'A'*64):
            with self.subTest(value=value), self.assertRaises(ValueError):
                catalog.catalog_update(b'', b'new', value)

    def test_published_tmdb_uses_published_descriptor_not_local_repack(self):
        source = (ROOT/'scripts/stage-stock-plugin-catalog.py').read_text()
        self.assertIn("args.public_descriptors/'opensagetv-vibe-tmdb.plugin.xml'", source)
        self.assertNotIn("PROJECTS/'opensagetv-vibe-tmdb-Plugin/output", source)
        self.assertLess(source.index('replace=catalog_update('), source.index('sftp.mkdir(directory)'))
        self.assertLess(source.index('replace=catalog_update('), source.index('sftp.put('))
        self.assertNotIn('extractall', source)


if __name__ == '__main__': unittest.main()
