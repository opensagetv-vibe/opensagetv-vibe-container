# Isolated WSL D3D12 compatibility work — STOCK-016

This directory is an explicit Windows-hosted WSL experiment. It does not change
native Linux/Unraid defaults, replace SageTV Core/stock FFmpeg, or install an
application plugin outside SageTV's plugin manager. Do not select a new hardware
path merely because `vainfo` lists its profile.

## Diagnosed processing failure

The retained Mesa26.2.4 driver reproduces a null callback from `vaEndPicture`
with both VAAPI scaling and deinterlacing. D3D12 advertises
`PIPE_VIDEO_CAP_REQUIRES_FLUSH_ON_END_FRAME`, but `vl_proc` does not initialize
its flush callback. GDB confirms the indirect call at codec slot0x78 is null.

`mesa-26.2.4-vl-proc-flush.patch` carries the correction from upstream Mesa
[9af70221](https://gitlab.freedesktop.org/mesa/mesa/-/commit/9af70221b4737560e842867d0843fa4b7166f987):
forward flush to each underlying codec with its own pointer, and also flush
context-free VA post-processing. The callback insertion is relocated to match
the pinned source without changing semantics. This is not a SageTV patch.

The exact archive used for isolation is the official Mesa26.2.4 source,
SHA256 `bce5f7fbebb934373b86c999a064d52fb5065878dc57f287f95346648ec832e9`.
Build only D3D12/VA into a private prefix, preserving WSL's vgem winsys support
(`egl=auto`, not `egl=disabled` with all other display paths disabled).
Select it with `LIBVA_DRIVERS_PATH` only in the explicitly selected WSL test
profile. Initialization, actual frames, clean decoding, pixel/cadence checks
and affected consumers must pass before deployment is called qualified.

## Separate codec boundaries

The HEVC inter-frame failure was separate from the null VPP callback. The
active-reference patch compacts the current submission's descriptors/resources
and remaps its current-length L0/L1 lists, without evicting the upper-layer DPB.
Both P/one-reference and B/three-reference four-GOP tests independently decode
120 frames with SSIM above0.996 on RTX2060/610.88. Earlier all-intra results
remain diagnostic contrasts, not equivalent production workarounds.

## MPEG-2 prototype — STOCK-017

The upstream26.2.4 D3D12 backend lacks MPEG-2 implementation; its generic
`mpeg12dec` build flag alone cannot add it. An independent DXCore/D3D12 query
on RTX2060/610.88 nevertheless exposes both MPEG-2 VLD GUIDs with1080i NV12
support. The new experimental patch implements the missing picture, matrix,
slice, reference and field-coding translation using the public
[DXVA picture](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/dxva/ns-dxva-_dxva_pictureparameters),
[slice](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/dxva/ns-dxva-_dxva_sliceinfo)
and [quantization](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/dxva/ns-dxva-_dxva_qmatrixdata)
interfaces. It does not change SageTV or stock FFmpeg.

MPEG-2 is default-off: `D3D12_MPEG2_EXPERIMENTAL=1` must be explicitly selected
for qualification. Four90-frame isolated cases pass frame/pixel tests with
B pictures: progressive/TFF640x360, BFF720x480 and1080i. The actual hardware
decode → GPU deinterlace/scale → H.264 encode chain also independently decodes
30 output frames. The clean packaged driver, normal plugin pipeline and Non-Pro
HLS/Transcoded Push picture/caption/seek checks also pass. Final browser visible
presentation/stability remains open after host crashes; the experiment was
rolled back to original113/NVENC. These are not Intel/AMD, MPEG-1 or untested
field-coded-source certification. Keep established NVDEC/native-Linux paths intact.

Do not confuse interlaced content with Gallium field-array storage. D3D12
MPEG-2 output is interleaved NV12; field coding selects the decoder configuration
without relabeling that storage. The pixel oracle must use a common frame-index
timebase, while actual PTS/cadence/A/V are checked separately. Differing
millisecond/rational rounding can otherwise compare adjacent pictures.

## Reproducible opt-in image

`Driver.Dockerfile` uses the verified base supplied by `SAGETV_BASE`, downloads
the hash-pinned source and applies all five patches with zero fuzz. Builder
tools stay out of its final stage. `--libdir=lib64` explicitly fixes the private
driver location; `egl=auto` retains WSL vgem support. The canonical checker is
provided as the named `checker` build context and updates both its source and
executable together. Neither the base image nor ordinary Compose/Unraid defaults
select this driver. `compose.driver.yaml` is a separate WSL-only opt-in with an
explicit image variable and default-off MPEG-2 flag.

Every patch failure aborts the build. The zero-fuzz source regression also
applies all five patches in order to the hash-verified official archive and
checks that the two planar-processing corrections really exist afterward.
Syntax-only patch checks are not enough: an earlier experimental packaging
loop ignored a rejected hunk and built a driver missing that correction.

From the workspace root, with an already verified local stock image:

```text
docker build -f projects/opensagetv-vibe-container/deploy/windows226/d3d12/Driver.Dockerfile --build-context checker=projects/sagetvopen-sagetv-server-java11-gpu/sagetv-server-java11-gpu/gpu-check --build-arg SAGETV_BASE=your-verified-stock-image:tag -t sagetv-wsl-driver-test projects/opensagetv-vibe-container/deploy/windows226/d3d12
```

Run `tests/test_wsl_d3d12_patches.py` in the commissioned dev container. Its C++
parser gate uses ASAN/UBSAN and checks ABI, rows, truncation, invalid quantizers,
ordering and bounds without a GPU. Those checks are not hardware certification.
For the additional offline source gate, set `MESA_SOURCE_ARCHIVE` to that exact
official archive in the dev container; it performs no download and extracts only
the checked patch inputs into an automatically cleaned system temporary folder.

The host's observed Hyper-V0x20001 and system-wide0x1CA timer-watchdog crashes
remain unresolved. Minidumps show `winhvr!WinHvpVpDispatchLoop` or System/NMI/
`KiIdleLoop`, not proof of a Mesa/NVIDIA cause. The ineffective four-vCPU trial
was reverted to the exact original settings; the permanent CPU-idle workaround
remains unchanged. Host failures are recorded independently of graphics results.

Current acceptance and remaining limits belong in TASKS.md/HANDOFF.md and
`artifacts/results/STOCK-016/` when qualification is complete. The source
patch alone is not completed hardware qualification.
