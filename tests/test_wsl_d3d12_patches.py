"""WSL driver source/CPU-parser gates. These are NOT GPU qualification."""
from pathlib import Path
import hashlib
import os
import re
import shutil
import subprocess
import tempfile
import tarfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
DRIVER = ROOT / 'deploy/windows226/d3d12'


def added_header():
    patch = (DRIVER / 'mesa-26.2.4-mpeg2-experimental.patch').read_text(encoding='utf-8')
    section = patch.split('+++ b/src/gallium/drivers/d3d12/d3d12_video_dec_mpeg2.h\n', 1)[1]
    section = section.split('\n--- a/', 1)[0]
    return '\n'.join(line[1:] for line in section.splitlines() if line.startswith('+')) + '\n'


class DriverContracts(unittest.TestCase):
    @unittest.skipUnless(os.environ.get('MESA_SOURCE_ARCHIVE'),
                         'Supply the verified official archive for the zero-fuzz source gate')
    def test_patches_apply_in_build_order_to_actual_upstream_source(self):
        archive = Path(os.environ['MESA_SOURCE_ARCHIVE'])
        self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(),
                         'bce5f7fbebb934373b86c999a064d52fb5065878dc57f287f95346648ec832e9')
        order = ['vl-proc-flush', 'video-buffer-resources', 'planar-vpp-fallback',
                 'hevc-active-references', 'mpeg2-experimental']
        patches = [DRIVER / ('mesa-26.2.4-' + name + '.patch') for name in order]
        paths = set()
        for patch in patches:
            paths.update(re.findall(r'^--- a/(src/gallium/[^\n]+)$', patch.read_text(), re.M))
        with tempfile.TemporaryDirectory(prefix='vibe-stock016-patch-') as temporary:
            root = Path(temporary)
            with tarfile.open(archive) as source:
                for relative in paths:
                    destination = root / relative
                    self.assertTrue(destination.is_relative_to(root))
                    self.assertNotIn('..', Path(relative).parts)
                    member = source.getmember('mesa-26.2.4/' + relative)
                    self.assertTrue(member.isfile())
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(source.extractfile(member).read())
            for patch in patches:
                with self.subTest(patch=patch.name):
                    applied = subprocess.run(['patch', '--batch', '--fuzz=0', '-p1'], cwd=root,
                                             input=patch.read_text(), capture_output=True,
                                             text=True, timeout=15)
                    self.assertEqual(applied.returncode, 0, applied.stdout + applied.stderr)
            self.assertFalse(list(root.rglob('*.rej')))
            proc = (root / 'src/gallium/drivers/d3d12/d3d12_video_proc.cpp').read_text()
            self.assertIn('resources[0]->format != input_texture->buffer_format', proc)
            self.assertIn('if (pD3D12Proc->m_ProcessInputs.empty())', proc)

    def test_all_patches_are_valid_and_driver_scoped(self):
        self.assertEqual(len(list(DRIVER.glob('*.patch'))), 5)
        for path in DRIVER.glob('*.patch'):
            with self.subTest(patch=path.name):
                parsed = subprocess.run(['git', 'apply', '--numstat', str(path)], capture_output=True, text=True)
                self.assertEqual(parsed.returncode, 0, parsed.stderr)
                self.assertTrue(parsed.stdout.strip())
                for line in parsed.stdout.splitlines():
                    self.assertTrue(line.split('\t')[-1].startswith('src/gallium/'))

    def test_mpeg2_is_default_off_and_does_not_relabel_field_storage(self):
        text = (DRIVER / 'mesa-26.2.4-mpeg2-experimental.patch').read_text(encoding='utf-8')
        self.assertIn('debug_get_bool_option("D3D12_MPEG2_EXPERIMENTAL", false)', text)
        self.assertIn('fieldBased = pic->structure != 3', text)
        self.assertNotIn('+      target->interlaced', text)
        self.assertIn('inFlightResources.m_SliceControlBuffer.empty()', text)
        self.assertIn('MAX2(dst->base.b.nr_samples, 1)', text)
        self.assertNotIn('#define debug_printf', text)
        self.assertNotIn('PIPE_VIDEO_PROFILE_MPEG1', text)

    def test_private_build_does_not_change_native_defaults_or_stock_core(self):
        docker = (DRIVER / 'Driver.Dockerfile').read_text(encoding='utf-8')
        self.assertIn('ARG SAGETV_BASE\n', docker)
        self.assertIn('bce5f7fbebb934373b86c999a064d52fb5065878dc57f287f95346648ec832e9', docker)
        self.assertIn('--fuzz=0', docker)
        self.assertIn('patch --batch --fuzz=0 -p1 < /build/patches/mesa-26.2.4-${name}.patch || exit 1;', docker)
        self.assertIn('-Db_ndebug=false', docker)
        self.assertIn('-Degl=auto', docker)
        self.assertIn('--libdir=lib64', docker)
        self.assertIn('COPY --from=checker /checker.py /opt/sagetv-gpu-check/source/checker.py', docker)
        self.assertIn('COPY --chmod=0755 --from=checker /checker.py /usr/local/bin/sagetv-gpu-check', docker)
        self.assertNotRegex(docker, r'(?m)^ENV .*LIBVA_DRIVERS_PATH')
        self.assertNotIn('Sage.jar', '\n'.join(line for line in docker.splitlines() if line.startswith(('COPY', 'RUN'))))
        overlay = (DRIVER / 'compose.driver.yaml').read_text()
        self.assertIn('${D3D12_MPEG2_EXPERIMENTAL:-0}', overlay)
        self.assertNotIn('compose.driver', (ROOT / 'deploy/windows226/compose.yaml').read_text())

    def test_quantizer_conversion_inverts_frontend_order(self):
        reverse = [0,2,3,9,10,20,21,35,1,4,8,11,19,22,34,36,5,7,12,18,23,33,37,48,
                   6,13,17,24,32,38,47,49,14,16,25,31,39,46,50,57,15,26,30,40,45,51,56,58,
                   27,29,41,44,52,55,59,62,28,42,43,53,54,60,61,63]
        zigzag = [0,1,8,16,9,2,3,10,17,24,32,25,18,11,4,5,12,19,26,33,40,48,41,34,
                  27,20,13,6,7,14,21,28,35,42,49,56,57,50,43,36,29,22,15,23,30,37,44,51,
                  58,59,52,45,38,31,39,46,53,60,61,54,47,55,62,63]
        self.assertEqual([reverse[(v % 8) * 8 + v // 8] for v in zigzag], list(range(64)))

    @unittest.skipUnless(shutil.which('g++'), 'Run in commissioned dev container for the actual C++ parser gate')
    def test_actual_slice_parser_abi_and_malformed_input(self):
        source = added_header()
        types = source[source.index('#pragma pack(push, 1)'):source.index('static void')]
        parser = source[source.index('static void\nd3d12_mpeg2_prepare_slices'):source.rindex('#endif')]
        harness = r'''
#include <cstdint>
#include <vector>
#include <cstring>
#include <cstdio>
#include <cassert>
#define debug_printf(...) fprintf(stderr, __VA_ARGS__)
''' + types + r'''
struct flight { std::vector<uint8_t> m_stagingDecodeBitstream, m_SliceControlBuffer; };
struct d3d12_video_decoder {
 struct { unsigned width=640, height=32; } base;
 std::vector<flight> m_inflightResourcesPool{1};
 d3d12_mpeg2_picture picture{};
};
static unsigned d3d12_video_decoder_pool_current_index(d3d12_video_decoder*) { return 0; }
template<typename T> static T* d3d12_video_decoder_get_current_dxva_picparams(d3d12_video_decoder *d) { return reinterpret_cast<T*>(&d->picture); }
''' + parser + r'''
static void slice(std::vector<uint8_t>& out, unsigned vertical, unsigned q=3) {
 out.insert(out.end(), {0,0,1,static_cast<uint8_t>(vertical),static_cast<uint8_t>((q<<3)|2),0x80});
}
int main() {
 d3d12_video_decoder d; d.picture.height_mbs_minus1=1;
 auto &f=d.m_inflightResourcesPool[0];
 slice(f.m_stagingDecodeBitstream,1); slice(f.m_stagingDecodeBitstream,2);
 d3d12_mpeg2_prepare_slices(&d);
 assert(f.m_SliceControlBuffer.size()==44);
 d3d12_mpeg2_slice s[2]; memcpy(s,f.m_SliceControlBuffer.data(),44);
 assert(s[0].location==0 && s[1].location==6 && s[0].bits==48);
 assert(s[0].mb_count==40 && s[1].mb_count==40 && s[0].mb_bit_offset==38);
 assert(s[0].horizontal==0 && s[1].vertical==1 && s[0].quantizer==3);
 f.m_stagingDecodeBitstream={0,0,1,1,0xff};
 d3d12_mpeg2_prepare_slices(&d); assert(f.m_SliceControlBuffer.empty());
 f.m_stagingDecodeBitstream.clear();slice(f.m_stagingDecodeBitstream,1,0);
 d3d12_mpeg2_prepare_slices(&d);assert(f.m_SliceControlBuffer.empty());
 f.m_stagingDecodeBitstream.clear();slice(f.m_stagingDecodeBitstream,2);slice(f.m_stagingDecodeBitstream,1);
 d3d12_mpeg2_prepare_slices(&d);assert(f.m_SliceControlBuffer.empty());
 f.m_stagingDecodeBitstream={};d3d12_mpeg2_prepare_slices(&d);assert(f.m_SliceControlBuffer.empty());
 for(unsigned i=0;i<4097;i++) slice(f.m_stagingDecodeBitstream,1);
 d3d12_mpeg2_prepare_slices(&d);assert(f.m_SliceControlBuffer.empty());
 puts("MPEG-2 actual parser: ABI, rows, bounds, truncation, quantizer and ordering PASS");
}
'''
        with tempfile.TemporaryDirectory(prefix='vibe-stock017-parser-') as temporary:
            binary = Path(temporary) / 'parser'
            built = subprocess.run(['g++', '-x', 'c++', '-std=c++17', '-O1', '-Wall', '-Wextra',
                                    '-fsanitize=address,undefined', '-fno-omit-frame-pointer', '-', '-o', str(binary)],
                                   input=harness, capture_output=True, text=True, timeout=45)
            self.assertEqual(built.returncode, 0, built.stderr)
            tested = subprocess.run([str(binary)], capture_output=True, text=True, timeout=10)
            self.assertEqual(tested.returncode, 0, tested.stderr)
            self.assertIn('ordering PASS', tested.stdout)


if __name__ == '__main__':
    unittest.main()
