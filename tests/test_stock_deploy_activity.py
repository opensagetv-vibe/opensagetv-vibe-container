import importlib.util
import io
import json
from pathlib import Path
import unittest
from unittest import mock

spec = importlib.util.spec_from_file_location('stock_deploy', Path(__file__).resolve().parents[1] / 'scripts/deploy-stock-unraid.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ActivityTests(unittest.TestCase):
    def probe(self, value):
        opener = mock.Mock()
        opener.open.return_value = io.BytesIO(json.dumps(value).encode())
        with mock.patch.object(module.urllib.request, 'build_opener', return_value=opener):
            return module.verified_idle({'core_mcp_base_url': 'http://192.0.2.1', 'core_mcp_token': 'test-only'})

    def test_independently_idle(self):
        self.assertTrue(self.probe(dict(ok=True, safeToRestart=True, recordingCount=0, uiContextCount=0, connectedClientCount=0))['safeToRestart'])

    def test_unknown_or_nonzero_refuses(self):
        base = dict(ok=True, safeToRestart=True, recordingCount=0, uiContextCount=0, connectedClientCount=0)
        for change in ({'recordingCount': 1}, {'uiContextCount': 1}, {'connectedClientCount': 1}, {'recordingCount': None}, {'recordingCount': False}, {'safeToRestart': False}, {'ok': False}):
            with self.subTest(change=change), self.assertRaises(RuntimeError):
                self.probe(dict(base, **change))

    def test_unavailable_api_does_not_claim_idle(self):
        with mock.patch.object(module.urllib.request, 'build_opener', side_effect=OSError('unavailable')), self.assertRaises(OSError):
            module.verified_idle({'core_mcp_base_url': 'http://192.0.2.1', 'core_mcp_token': 'test-only'})


if __name__ == '__main__':
    unittest.main()
