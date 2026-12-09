# Windows226 WSL2 test deployment (STOCK-011)

STOCK-015 returns the same pinned host at172 to RTX2060. Current explicit WSL
profiles use diagnostic image113, whose only addition over112 is GPU-check1.1.3.
Both the base service and historical AMD drop-in validate the selected Compose
configuration rather than requiring an obsolete image tag. Native Windows
qualification precedes guarded NVIDIA/VAAPI profile selection; source readiness
and image construction alone are not a completed hardware qualification.
This update does not change native Linux/Unraid images, profiles or defaults.
Install `wait-exclusive-ports.py` beside the Compose profiles. Both test units
use its finite IPv4/IPv6 bind guard before starting SageTV: mirrored WSL can
briefly reject plugin ports after the native Windows service releases them,
even when Windows no longer lists a listener. The guard waits at most60s and
fails closed; it does not stop another owner, change firewall/network settings
or replay playback/plugin-install commands. Keep the native service disabled
while the WSL deployment owns these ports.

Temporary Windows keep-awake guards must use a finite scheduled SYSTEM task,
retain the approved CPU-idle power plan, and verify both its continuing state
and `powercfg /requests`. PowerShell5 interprets `0x80000003` as a negative
signed value: use `[uint32]2147483651` for the execution-state request and
`[uint32]2147483648` for release. Task submission alone is not wakefulness
proof; remove only the owned guard at completion.

STOCK-012 prepares a separate **standalone** `compose.amd.yaml` for the same
enrolled host, now USB NIC `.176` with RX5500. Native Windows qualification
comes first. This profile is not deployed or qualified merely by being present.
Do not merge it with the NVIDIA file: that file intentionally preserves its
original GPU reservation for historical rollback. The AMD profile explicitly
uses `runc`, selects Mesa D3D12's AMD adapter, and requires freshly observed
`WSL_VIDEO_GID` / `WSL_RENDER_GID` for actual character device nodes. It retains
the same separate Linux appdata and read-only media/guide mounts. Select only
this profile through `COMPOSE_FILE=compose.amd.yaml` after the native service
and all owners are safely stopped. Preserve the original Compose/environment
checkpoint. No native Linux/Unraid defaults or stock SageTV bytes change;
capabilities still require actual gpu-check and consumer output tests.

Current AMD qualification uses diagnostic-only image112. Actual RX5500 WSL
driver profiles do not expose MPEG2 decoding and GPU VPP crashes; the existing
plugin **Owned Stream GPU Decode** must be Off for these tested ATSC owned
streams, independently of the legacy Hardware Decode setting. VAAPI encoding
stays enabled with Software decoding/filtering. Preserve the original NVIDIA
profile and its separate qualified behavior; never infer all-vendor limits.

This explicitly selected deployment is separate from native Linux/Unraid and
from the preserved Windows SageTV64 installation. Never combine their appdata
or run both servers on the same ports. The native service is disabled only at
guarded cutover after its recording/client activity is independently checked.

Dedicated `SageTV-GPU` Ubuntu24.04 WSL2 uses Docker Engine and NVIDIA Container
Toolkit with the Windows RTX2060 driver; no Linux NVIDIA kernel driver is
installed. Mirrored networking must be **observed**, not inferred from the
`.wslconfig` file. A scheduled task keeps this dedicated distribution running;
its command contains no password. Inbound rules are limited to the test LAN
and named SageTV ports. Configuration/networking is not hardware qualification.

Appdata and new test recordings use `/srv/sagetv226` on the WSL Linux filesystem.
Existing Unraid media and XMLTV are separate read-only CIFS mounts at
`/mnt/sagetv175` and `/mnt/sagetv175-guide`. Windows A:/M:/V: are not reused as
Linux service mounts. A missing share must stop startup rather than permit
writes beneath a missing mount. No native database/settings are migrated.

The locally verified image is `review004-final` / config `282dfac80ded`; its
archive SHA256 is recorded in STOCK-011. Explicit `VERSION=9.2.17` keeps this
qualification baseline stable; the image's upstream blank/latest policy is
unchanged. Plugins are optional and installed by the real SageTV manager, not
copied into appdata or pre-registered. No add-on is needed just to boot.

Actual NVENC/NVDEC and D3D12 VAAPI tests remain separate. CUDA/NVIDIA inventory,
mapped DRM nodes and a successful container boot do not prove video decoding,
encoding, deinterlacing or in-place bitrate changes. Unsupported paths must
remain explicit. The VAAPI alternative must not silently inherit NVIDIA passes.

`compose.vaapi.yaml` is an explicitly selected WSL226-only addition. It maps
the observed character card0/renderD128 nodes and their44/992 groups, selecting
Mesa's D3D12 Gallium/VAAPI driver and the NVIDIA adapter. Revalidate these GIDs
before reuse on another host. NVENC remains separately selectable; merely
adding the overlay does not qualify a codec, deinterlacer or VAAPI rate control.
No native Linux/Unraid Compose/Dockerfile/default is changed by this file.

Current commissioning progress and any network interruption are in
`HANDOFF.md` and `artifacts/active/STOCK-011/`. No new reboot or boot-recovery
test is required merely to qualify transcoding.

Use `systemctl restart sagetv226-wsl.service` for a guarded plugin restart.
The explicit deployment also installs `sagetv226-amd.conf` as the owned
`sagetv226-wsl.service.d/40-amd.conf` drop-in. It keeps both required mount
checks and validates the currently selected Compose profile, without pinning
an obsolete checker image in the unit. `daemon-reload` does not restart a
running container. Enable the dedicated unit after final commissioning; no
host reboot or new boot-recovery matrix is needed for transcoding acceptance.
Do not restart Docker underneath its attached Compose supervisor. Local
development candidates have distinct manager versions to avoid equal-version
public-catalog selection; verify installed bytes, not only manager completion.

The SageTV process uses `HOME=/opt/sagetv`, whose mounted root may correctly
remain root-owned. Run `initialize-cuda-cache.sh --commission-sagetv-wsl` in
the dedicated WSL distribution to create only `.nv/ComputeCache` as private
UID/GID1000 state. It rejects symlinks or conflicting ownership and never
changes appdata-root permissions. NVIDIA then retains its normal compiled
kernel cache across encoder launches/container replacements; do not clear
this persistent cache as disposable evidence. This WSL deployment helper does
not alter native Linux/Unraid image defaults or stock SageTV bytes.

The current host has recorded AMD/Hyper-V CPU-idle crashes (two0x20001/32/1
and one0x1CA), not merely Ethernet disconnects. Do not promote speculative NIC
or container changes as a correction. The user explicitly requested permanent
retention of the cloned CPU-idle-disabled power plan after the bounded trial.
It is host-specific, persists across boot, may increase idle power/temperature
and is never an image/default requirement or proven root-cause fix. Its unchanged
original-plan rollback and current observation state are in HANDOFF.md. Do not disable
Hyper-V or the AMD processor driver to obtain a false WSL qualification.
