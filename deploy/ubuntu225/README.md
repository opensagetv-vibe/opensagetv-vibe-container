# Ubuntu GPU test host `.225`

## RX5500 host console routing (STOCK-013, 2026-12-08)

After the card swap the onboard Radeon3000 still owned the primary login
console (fb0), although the RX5500 HDMI link and EDID were valid (fb1).
The user confirmed the RX5500 console after remapping tty1. The explicitly
installed host-only `sagetv225-console.service` now reapplies tty1 -> RX5500
and tty2 -> onboard at boot, selecting PCI/device identities rather than
assuming stable fb numbers. If only one framebuffer exists after boot, the
available RX5500 owns tty1; a headless onboard GPU does not fail the service.
These are distinct virtual terminals, NOT a cross-GPU mirrored console.
Mappings/service/readback passed, including the user's subsequent host reboot
with only the RX5500 framebuffer. Simultaneous physical visibility is not
verified (one monitor available). Ctrl+Alt+F1 selects RX5500; tty2 uses onboard
only when its framebuffer is available.
No BIOS, kernel command line, desktop, SageTV files or transcoding settings
are changed. Roll back persistence with
`sudo systemctl disable --now sagetv225-console.service`; this does not revert
the live mapping. The saved pre-change map is tty1/tty2 -> onboard fb0, while
the user's temporary confirmed map was tty1 -> RX5500 fb1. Restore a desired
live map explicitly after re-identifying the devices, not by a stale fb index.
The service/helper are opt-in host deployment files, never part of the generic
Linux/Unraid image. Source identity tests cover renumbering, wrong/missing and
ambiguous GPUs. No promise of firmware/early-boot mirroring is made.

## Host-only GPU services and local autologin (STOCK-014)

The installed NVIDIA drivers/toolkit remain available for a future card swap.
Seven NVIDIA service drop-ins use `gpu-present.py` as an `ExecCondition`,
checking PCI display-class hardware without invoking vendor utilities or
loading modules. No NVIDIA card means exit77 and a clean service skip, not a
failed boot. Exit1 is unsuitable: NVIDIA powerd declares `SuccessExitStatus=1`,
which also makes that condition exit count as success. The original service
enable/disable policy and package files are unchanged. This is an opt-in225 OS
deployment, not a generic container/Linux/Unraid change or physical NVIDIA
re-insertion qualification.

Per the user's explicit request, `local-autologin.conf` is installed only under
`getty@tty1.service.d/60-local-autologin.conf` and
`getty@tty2.service.d/60-local-autologin.conf`. Both consoles automatically log
in as `jzhvymetal`. Both getty instances are enabled in `getty.target` via
`systemctl enable getty@tty1.service getty@tty2.service`, independently of the
optional GPU-routing service. Physical console access grants that user's shell.
The existing tty1 shell was preserved; tty2's new automatic login was observed.
SSH/PAM/password/sudo policies are untouched. SSH configuration hashes match
before/after and an independent unauthenticated SSH attempt was rejected.

Rollback: remove only those two owned getty drop-ins, daemon-reload, and let
existing console sessions end normally; restarting getty kills that console's
session. tty1 was already enabled; to restore tty2's previous boot-enable
state use `systemctl disable getty@tty2.service` without `--now` (the routing
service still has its separate Wants dependency). Remove only
`60-hardware-present.conf` from the seven NVIDIA service
drop-in directories to undo the GPU guard. Retain unrelated drop-ins and driver
packages. The commissioning checkpoint lists the exact units and original
configuration. Do not reset SSH authentication for local autologin.

The SageTV systemd service validates the currently selected Compose config,
not the retired STOCK-008 image tag. Compose `pull_policy: never` retains the
offline-image boundary. The real post-reboot missing-tag failure and recovery
are recorded separately from GPU encode qualification.

## Current RX5500 deployment (STOCK-013)

The card was swapped to RX5500. Its native AMD/runc override is selected by
`COMPOSE_FILE=compose.yaml:compose.amd.yaml`, with `/dev/dri` exposed and the
old NVIDIA override/UUID preserved but inactive. The normal FFmpeg plugin's
Linux render-device setting selects `/dev/dri/renderD129` (RX5500 PCI04:00.0),
not onboard Radeon3000 renderD128. Both clients use the optional versioned
public device-selection bridge; stock Core/FFmpeg remain unchanged.
Actual Mesa26.2.4/radeonsi native recipes and consumers are being qualified;
see the owning STOCK-013/MIM-AMD-LINUX-001 results for exact scope. This is
not Windows/WSL proof or an all-AMD/Unraid claim. Runtime bitrate control
remains an explicit opt-in and depends on the exact MIM-qualified profile.

## Historical RTX2060 deployment (STOCK-008)

The active container is `sagetvopen-sagetv-server-java11-gpu`, built from
upstream GPU PR source05ee6f6. Local pinned image index
`de7ea00bc50112aa64d3291e0c234bd8db879082bde5289600277eb5c6a56fa5`
replaces the historical STOCK-006 image described below. Compose project
`sagetv225-gpu` is deliberately distinct from the prior project: otherwise
Compose may consume a renamed rollback during recreation. Service/storage and
unchanged stock9.2.17 bytes are preserved; no registry image is published.

Installed RTX2060 uses Ubuntu's signed620.73.04 open modules and NVIDIA Toolkit.
The current separate plugin runtime needs NVENCAPI13.1; old580/API13.0 cannot
encode with it. This Turing card supports the newer branch; do not apply that
choice to a Pascal P400 (the historical580 preparation below was for that card).
The one authorized225 host reboot loaded the new modules. No175/232 restart.

Plugin development catalog backups must end in `.bak`, not `.xml` under
`SageTVPluginsDev.d`: stock SageTV scans XML there as live development catalogs
and may append an overflowing date-version component. Only real reviewed
catalogs belong there; backups are not additional configured repositories.
Plugin updates still use the normal manager; no Core or stock FFmpeg replacement.

Current vendor/client qualification is tracked in STOCK-008, WEB-155,
TRANSPORT-031 and MIM-NVENC-001; image/driver presence alone is not playback PASS.

The existing plugin Hardware Setup → Live/Growing GPU Decode was explicitly
enabled through its normal STV menu for the RTX2060 live tests. Owned HLS can
use NVDEC/NVENC; legacy live Transcoded Push still preserves A/53 captions with
software decode feeding NVENC. This is not a changed global default or a claim
that hardware encoding implies hardware decoding. NVIDIA HLS adaptation uses
bounded producer switching; in-place control remains Linux QSV-only.

The P400 preparation below is historical. This installed engine requires
NVENCAPI13.1 and therefore is not qualified against that card's older driver
branch. A compatible separately qualified plugin engine would be required;
do not solve that by installing an unsupported host driver or replacing Core.

## Historical STOCK-006 baseline (image/GPU state superseded above)

STOCK-006 commissions Ubuntu26.04.1 at192.168.10.225 independently of Unraid.
No production appdata/database/settings are migrated. SSH credentials/trust
remain in ignored `config/ubuntu225.local.json` / `ssh_known_hosts.local`.
Never include those files in releases or diagnostic bundles.

The offline archive SHA256 is
`adca8bc9cd7552b621d05e6fdfd4bc0fda7087df2e3dbb604e3997f9f8018696`;
its stock config digest is
`622ccd8d1f3e99f15df043cb9e96d6d07af1eecf475960734d5129847b3ae4e9`.
Docker29's containerd store exposes OCI index
`7df4c64881d6f9d6c238802a4cdc5446175347278cf7dd778612fcf5c8d1b559`
instead; this is not a Core/image payload change. Compose pins that index.
Do not pull an unreviewed registry replacement for this local offline image.

## Storage and lifecycle

`/srv/sagetv225` contains compose files and separate persistent `appdata/`.
`//192.168.10.175/sagemedia` mounts at `/mnt/sagetv175` using SMB3.1.1.
Existing anonymous access is used without changing Unraid share/security policy.
The container sees the existing library at `/var/media` **read-only**; new
recordings go to `/var/tv`, mapped only to the dedicated share subdirectory
`OpenSageTV_Vibe_Test225_Recordings`. Do not enable Intelligent Recording or
point new-recording storage at the existing production `tv` directory.
`//192.168.10.175/VibeXmltvGuide` mounts read-only and is exposed at `/guide`.
No Unraid appdata share is mounted and no shared tuner is assigned.

Recording storage and `seeker/default_linux_recording_paths` explicitly use
`/var/tv`, not stock's otherwise reserved `/var/media/tv`. Library indexing is
limited to `/var/media/tv` and canonical `OpenSageTV_Vibe_Tests`; unrelated
music/photos/YouTube collections are not scanned by this GPU test server.
FTA_60177/provider2/Generic points to `/guide/xmltv_60177.xml`, with logos enabled.
The definition/feed are ready; no guide lineup/capture is selected without a
dedicated tuner. Optional metadata-service credentials were not migrated.

The original CPU-only commissioning baseline below had MIM enabled,
backendAuto, GPU DecodeOn, Live/Growing GPU DecodeOff. It is historical, not
the current native RX5500 policy: STOCK-013 now verifies backendVAAPI/renderD129,
Live/Growing GPU DecodeOn and runtime-rate opt-inOff at rest. See its compact
result for the installed MIM40/provider42 and actual native client gates. The
caption/Direct listener is enabled at31910; `/v1/capabilities` advertises the
available owned HLS/HTTP/WS paths. In-place bitrate control stays off pending
appropriate hardware qualification; QSV-only capabilities are not invented for
this CPU-only baseline. The Web client is at
`http://192.168.10.225:8080/SageTVWebPlayer/miniclient.html`.
The private commissioning JSON contains its login and the unique MCP bearer
token for `http://192.168.10.225:8270`; never put those values into public URLs.

Read-only repeat inventory from the workspace:
`python scripts/verify-ubuntu225.py`. This verifies the protected20, service,
mounts, plugin versions, public provider capability and authenticated Web/MCP
readiness without changing a setting or restarting anything.

`sudo systemctl start|stop|restart|status sagetv225` owns lifecycle; do not use
an independent Docker restart policy that starts before required CIFS mounts.
The enabled service requires both mounts and checks them before Compose runs.
Docker daemon remains local; no unauthenticated remote Docker API is enabled.
Compose uses host networking for SageTV discovery and its normal LAN ports,
non-root Java uid/gid1000, a2GiB Java heap and bounded local Docker logs.

Add-ons use normal SageTV manager installations from reviewed XML/ZIP
catalogs. Staging a catalog is not installation, and RESTART is not loaded
runtime proof. Protect all20 original files, including Sage.jar and FFmpeg.

## Cards arriving later

The base profile intentionally maps no GPU; the active225 deployment now uses
the explicit NVIDIA override described above. Existing Radeon3000 is not a
modern AMD transcoding qualification. Mesa VAAPI/firmware, ubuntu-drivers and
NVIDIA Container Toolkit are prepared, not evidence of working new hardware.

### P400 driver preparation (STOCK-007)

Use Ubuntu's proprietary **580-server** branch for the incoming Quadro P400,
not `-open` or an automatically selected newer branch. NVIDIA lists P400 PCI
ID `10de:1cb3` in R580; R580 is the final Quadro Pascal-supporting branch.
Use signed precompiled modules for Ubuntu's generic kernel, avoiding a needless
DKMS/compiler/X-server installation on this headless test host:

```bash
sudo apt-get update
sudo apt-get --no-install-recommends --no-remove install \
  nvidia-headless-no-dkms-580-server nvidia-utils-580-server \
  libnvidia-encode-580-server linux-modules-nvidia-580-server-generic
```

The generic module metapackage follows future supported kernel ABIs within
this branch; no global package hold, OS upgrade or third-party `.run` installer
is required. Keep NVENC/NVDEC userspace and kernel modules on matching versions.
Existing AMD Mesa VAAPI and linux-firmware remain installed alongside NVIDIA.
The user's second-card spelling `vx2100` is unconfirmed: do not assume its
architecture, force `amdgpu`, or install AMDGPU-PRO for an unidentified card.
`nvidia-smi` cannot prove working hardware until the P400 is physically present.
Keep the CPU-only Compose profile until card identification and vendor gates.

References: [NVIDIA R580 supported chips](https://download.nvidia.com/XFree86/Linux-x86_64/580.126.09/README/supportedchips.html),
[Quadro support policy](https://nvidia.custhelp.com/app/answers/detail/a_id/5706),
[Ubuntu driver/module installation](https://ubuntu.com/server/docs/how-to/graphics/install-nvidia-drivers/).

1. Install one physical card; inspect its exact PCI ID, kernel driver and
   render/NVIDIA devices. The onboard Radeon may occupy the first DRM node;
   verify the selected VAAPI device belongs to the new card rather than assuming
   `renderD128`. For NVIDIA use Ubuntu's appropriate supported driver
   for that actual model (`ubuntu-drivers devices`), reboot if required and
   verify `nvidia-smi`. Do not assume the newest driver supports an older card.
2. Stop the isolated test server after its recording/client guard. Select the
   reviewed `compose.amd.yaml` or `compose.nvidia.yaml` as
   `/srv/sagetv225/compose.override.yaml`; do not enable both accidentally.
3. Run `docker compose config`, restart the service, verify non-root device
   access and unchanged stock hashes, then use FFmpeg/MIM plugin settings to
   test the actual decode/filter/encode pipeline and bounded software fallback.
4. Only actual output/codec verification closes the vendor row; installed
   libraries, successful Compose parsing and hardware selection do not.

Host installation follows [Docker's Ubuntu instructions](https://docs.docker.com/engine/install/ubuntu/)
and [NVIDIA's Container Toolkit instructions](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html).
