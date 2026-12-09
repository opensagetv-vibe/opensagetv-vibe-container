"""Pure exact-owner/activity guards; no SSH, Docker or server mutation."""
import importlib.util
from pathlib import Path
import unittest
SPEC=importlib.util.spec_from_file_location('replace225',Path(__file__).resolve().parents[1]/'scripts/replace-ubuntu225-gpu.py')
R=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(R)

class ReplacementGuards(unittest.TestCase):
    def test_distinct_compose_project_preserves_renamed_rollback(self):
        source=(Path(__file__).resolve().parents[1]/'deploy/ubuntu225/compose.yaml').read_text()
        self.assertTrue(source.startswith('name: sagetv225-gpu\n'))
    def test_unknown_and_active_are_not_idle(self):
        for value in ({},{'safeToRestart':True},dict(ok=True,safeToRestart=True,recordingCount=1,uiContextCount=0,connectedClientCount=0)):
            with self.assertRaises(RuntimeError):R.require_idle(value)
        R.require_idle(dict(ok=True,safeToRestart=True,recordingCount=0,uiContextCount=0,connectedClientCount=0))
    def test_exact_stock_owner_and_readonly_media(self):
        def example():return {'Name':'/sagetv-stock-test225','HostConfig':{'Privileged':False},'Config':{'Labels':{'org.opensagetv.vibe.core.flavor':'stock'}},'Mounts':[{'Destination':'/opt/sagetv','Source':'/srv/sagetv225/appdata'},{'Destination':'/var/media','RW':False}]}
        R.require_old(example())
        for key in ('owner','privileged','flavor','media','appdata'):
            x=example()
            if key=='owner':x['Name']='/sagetvopen-sagetv-server-java11'
            if key=='privileged':x['HostConfig']['Privileged']=True
            if key=='flavor':x['Config']['Labels']['org.opensagetv.vibe.core.flavor']='vibe'
            if key=='media':x['Mounts'][1]['RW']=True
            if key=='appdata':x['Mounts'][0]['Source']='/production'
            with self.assertRaises(RuntimeError):R.require_old(x)

if __name__=='__main__':unittest.main()
