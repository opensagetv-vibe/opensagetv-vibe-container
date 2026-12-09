"""Stock provenance, hostile archives and application/plugin separation."""
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('stock_stage', ROOT/'scripts/stage-stock-core.py')
stage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(stage)

class StockRuntimeTests(unittest.TestCase):
    def archive(self, directory, entries):
        path = directory/'fixture.tar.gz'
        with tarfile.open(path, 'w:gz') as archive:
            for name, data in entries:
                item = tarfile.TarInfo(name); item.size = len(data)
                archive.addfile(item, io.BytesIO(data))
        return path

    def test_exact_stock_payload_and_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            path = self.archive(directory, [('Sage.jar', b'official'), ('libSage.so', b'native'), ('ffmpeg', b'fallback')])
            pin = dict(version='test', url='https://example.invalid/official',
                       archive_sha256=stage.sha256(path),
                       sage_jar_sha256=hashlib.sha256(b'official').hexdigest())
            output = directory/'stage'
            stage.stage(path, output, pin); stage.verify(output, pin)
            self.assertEqual(b'official', (output/'server/Sage.jar').read_bytes())
            self.assertIn('  ffmpeg\n', (output/'protected.sha256').read_text())
            (output/'server/Sage.jar').write_bytes(b'modified')
            with self.assertRaisesRegex(ValueError, 'inventory changed'): stage.verify(output, pin)

    def test_wrong_archive_and_jar_rejected_before_extracting(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            path = self.archive(directory, [('Sage.jar', b'official')])
            output = directory/'stage'
            with self.assertRaisesRegex(ValueError, 'archive SHA256'):
                stage.stage(path, output, dict(archive_sha256='0'*64),)
            self.assertFalse(output.exists())
            with self.assertRaisesRegex(ValueError, 'Sage.jar SHA256'):
                stage.stage(path, output, dict(archive_sha256=stage.sha256(path), sage_jar_sha256='0'*64))
            self.assertFalse(output.exists())

    def test_unsafe_archive_members_and_links(self):
        for name in ('../Sage.jar', '/tmp/Sage.jar', r'C:\Sage.jar', r'a\..\Sage.jar'):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                path = self.archive(Path(tmp), [(name, b'bad')])
                with tarfile.open(path) as archive, self.assertRaises(ValueError):
                    stage.members_checked(archive)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'link.tar.gz'
            with tarfile.open(path, 'w:gz') as archive:
                item = tarfile.TarInfo('Sage.jar'); item.type = tarfile.SYMTYPE
                item.linkname = '/outside'; archive.addfile(item)
            with tarfile.open(path) as archive, self.assertRaises(ValueError):
                stage.members_checked(archive)

    def test_default_dispatch_and_no_image_addon_installation(self):
        for script in ('build.sh','stage-artifacts.sh'):
            self.assertIn('SAGETV_CORE_FLAVOR:-stock', (ROOT/script).read_text())
        dockerfile = '\n'.join(line for line in (ROOT/'modern/Stock.Dockerfile').read_text().splitlines()
                               if not line.lstrip().startswith('#'))
        self.assertIn('COPY artifacts/stock/server/', dockerfile)
        production = dockerfile.split('FROM production AS debug')[0]
        self.assertIn('libfaad2 net-tools', production,
                      'stock discovery invokes ifconfig in production, not just debug')
        for forbidden in ('COPY artifacts/xmltv', 'COPY artifacts/core-mcp', 'sagetv-options',
                          'COPY resources/', 'COPY sagetv-base/', ' ffmpeg '):
            self.assertNotIn(forbidden, dockerfile)
        entrypoint = (ROOT/'modern/stock-rootfs/usr/local/bin/sagetv-stock-entrypoint').read_text()
        self.assertNotIn('epg_import_plugin', entrypoint)
        self.assertNotIn('sagetv_core_plugins/', entrypoint)
        self.assertIn('sha256sum --quiet --check', entrypoint)
        self.assertIn('separate appdata', entrypoint)
        self.assertIn('getent group "$device_gid" | cut -d: -f1 || true', entrypoint)
        self.assertIn('export SAGETV_RUN_AS=sagetv', entrypoint)
        self.assertIn('SAGETV_RUN_AS:-$uid:$gid', (ROOT/'modern/rootfs/usr/local/bin/sagetv-supervisor').read_text())

    def test_pin_matches_qualified_stock_and_legacy_update_isolation(self):
        pin = json.loads((ROOT/'config/stock-core.json').read_text())
        self.assertEqual('d76ded981b9bc51e25b9cec821b6abeb771b46c2996dc45e453349b5e703fcb0', pin['sage_jar_sha256'])
        installer = (ROOT/'scripts/install-component-update.sh').read_text()
        self.assertLess(installer.index('.stock-container'), installer.index('mkdir -p "$backup/current"'))
        self.assertIn('org.opensagetv.vibe.core.flavor', installer)
        rollback = (ROOT/'scripts/rollback-component-update.sh').read_text()
        self.assertLess(rollback.index('.stock-container'), rollback.index('docker stop'))
        self.assertIn('org.opensagetv.vibe.core.flavor', rollback)

    def test_stock_plugin_restart_contract_and_template(self):
        import xml.etree.ElementTree as ET
        launcher = (ROOT/'modern/stock-rootfs/usr/local/bin/sagetv-stock-launch').read_text()
        for required in ('sage.plugin.StageCleaner', 'presage??*', '"./$hook"',
                         'rm -f -- restart restartsvc', 'JARs/*.jar'):
            self.assertIn(required, launcher)
        self.assertLess(launcher.index('"./$hook"'), launcher.index('sha256sum --quiet --check'))
        self.assertLess(launcher.index('sha256sum --quiet --check'), launcher.index("classpath='Sage.jar"))
        self.assertIn('export LD_PRELOAD="$PWD/libImageLoader.so${LD_PRELOAD:+:$LD_PRELOAD}"', launcher)
        self.assertLess(launcher.index('sha256sum --quiet --check'), launcher.index('export LD_PRELOAD='))
        template = ET.parse(ROOT/'unRAID/opensagetv-vibe/sagetv-stock-u26-gpu-j11.xml').getroot()
        self.assertTrue(template.findtext('Repository').endswith(':u26-gpu-j11-stock'))
        self.assertEqual('false', template.findtext('Privileged'))
        appdata = next(item for item in template.findall('Config') if item.get('Target') == '/opt/sagetv')
        self.assertIn('sagetv-stock-u26', appdata.get('Default'))

    def test_stock_release_keeps_provenance_without_vibe_components(self):
        exporter = (ROOT/'scripts/export-stock-runtime.sh').read_text()
        for expected in ('generate-sbom.py', 'release-manifest.json', 'working_tree_dirty',
                         'metadata_only', 'SHA256SUMS', 'runtime-environment.fingerprint'):
            self.assertIn(expected, exporter)
        for forbidden in ('XMLTV_OUTPUT', 'CORE_PACKAGE', 'cp "$root/artifacts/core-mcp'):
            self.assertNotIn(forbidden, exporter)

    @unittest.skipUnless(os.name == 'posix', 'Shell execution runs in the unified Linux container')
    def test_legacy_copy_and_rollback_refuse_stock_before_mutation(self):
        for labeled in (False, True):
            with self.subTest(labeled=labeled), tempfile.TemporaryDirectory() as tmp:
                directory = Path(tmp)
                server = directory/'appdata/server'; server.mkdir(parents=True)
                (server/'Sage.jar').write_bytes(b'unchanged')
                if not labeled:
                    (server/'.stock-container').write_text('stock')
                tools = directory/'bin'; tools.mkdir()
                docker = tools/'docker'
                docker.write_text('#!/bin/sh\n'+('echo stock\n' if labeled else 'exit 1\n'))
                docker.chmod(0o755)
                environment = dict(os.environ, PATH=str(tools)+os.pathsep+os.environ['PATH'], NO_RESTART='true')
                backup = directory/'backup'; (backup/'current').mkdir(parents=True)
                (backup/'NEW_FILES').write_text('server/Sage.jar\n')
                metadata = b'format=opensagetv-vibe-component-update-v1\ncomponent=core\n'
                checksums = (hashlib.sha256(metadata).hexdigest()+'  component.properties\n').encode()
                archive = self.archive(directory, [('component.properties', metadata), ('SHA256SUMS', checksums)])
                for script, source in (('install-component-update.sh', archive),
                                       ('rollback-component-update.sh', backup)):
                    result = subprocess.run(['bash', str(ROOT/'scripts'/script), str(source),
                                             str(directory/'appdata'), 'owned-test'],
                                            env=environment, capture_output=True, text=True)
                    self.assertEqual(4, result.returncode, result.stdout+result.stderr)
                    self.assertEqual(b'unchanged', (server/'Sage.jar').read_bytes())
                    self.assertFalse((directory/'appdata/.component-backups').exists())

    @unittest.skipUnless(os.name == 'posix', 'Shell execution runs in the unified Linux container')
    def test_default_package_rejected_without_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)/'not-created'
            environment = dict(os.environ)
            environment.pop('SAGETV_CORE_FLAVOR', None)
            result = subprocess.run(['bash', str(ROOT/'scripts/create-component-update.sh'),
                                     'core', str(output)], env=environment, capture_output=True, text=True)
            self.assertEqual(2, result.returncode, result.stdout+result.stderr)
            self.assertFalse(output.exists())

if __name__ == '__main__': unittest.main()
