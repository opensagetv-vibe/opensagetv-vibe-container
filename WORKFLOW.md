# Common project workflow

On a stock GPU image update with VERSION blank, verify the retained installed
release using its `.sagetv-gpu-stock/protected.sha256` AND the commissioning
checkpoint. The new image's baked `/usr/local/share/sagetv-stock` reference
can describe a newer default release, not the retained installation. A reference
mismatch must be investigated, never repaired by replacing protected Core.
Standalone GPU-check inventory performs no pipelines and can exit2; retain the
actual exit and do not interpret inventory as encode PASS. Docker `exec -u1000`
may resolve Ubuntu's alias account without the dynamic GPU groups; use the
commissioned `sagetv` account and verify actual groups/device access before
classifying a direct diagnostic as hardware failure.

## Windows-hosted WSL2 Docker isolation (STOCK-011)

User2026-12-06 grants standing Windows226/dedicated Docker commissioning and
restart authority, including MCP self-update bootstrap; do not ask again for
routine test-host operations. Keep activity observations, honest UNKNOWNs for
a stopped bridge, stock protection and independent other-server/tuner guards.
Use SageTV MCP for setup/guide/recording/plugin/playback controls; extend bounded
public-API controls when missing, not STV screenshot automation. Host OS/driver/
Docker/package/capture operations remain external tooling. No175 or unrelated
container authority is implied.

Keep Windows/WSL devices, library mounts, Mesa driver/adapter selection and
networking in explicitly selected deployment overrides. Native Linux/Unraid
defaults and existing templates must not gain WSL dependencies. Compare the
unchanged inputs and run their affected source/no-GPU/native contracts; if an
actual shared plugin defect requires a fix, run affected Linux playback gates
before closing it. Do not infer WSL NVENC/NVDEC or D3D12 VAAPI from Windows
native output, encoder listings, CUDA availability or installed Mesa packages.
Native SageTV service disable is a guarded cutover, preserving its stock Core,
appdata, original settings and rollback. Never run both on the same ports or
reuse the native database as clean Linux appdata.

Windows SSH commissioning: an asynchronous Start-Process child may be killed
when OpenSSH closes its session. Use a uniquely owned, time-bounded scheduled
task for an OS installer that must survive disconnect, with a persistent
submission/result receipt. Inspect task/process/result before any retry; a
submitted PID is not installation proof. Verify official package hashes and
Microsoft signatures, suppress automatic reboots, and guard a later reboot.
Keep scripts/downloads outside SageTV's protected installation. Small read-only
PowerShell requests use the enrolled transport directly; avoid an unbounded
nested PowerShell/Console.In reader or ReadToEndAsync waiter under Windows SSH.
If the user reports Windows Update/reboots, leave maintenance uninterrupted.
SSH returning alone is not completion proof. Inspect update/servicing state;
record inaccessible COM APIs as UNKNOWN and defer installers/playback tests
while servicing or another update reboot is pending. Commissioning import uses
an exclusive receipt and never retries an ambiguous WSL import automatically.
For Windows OS servicing, a remote WUSA exit5/Setup0x80070005 can be a remote
WUA installation-context restriction, not a defective update or lost admin
password. Preserve the failed receipt and independently inspect installed
packages, pending reboot and active installers before changing method. Prefer
the supported DISM target-MSU checkpoint-discovery flow in one bounded local
SYSTEM task, with exact catalog hashes, persistent result and /NoRestart;
never bypass applicability, reset permissions/cache blindly or replay an
ambiguous installation. An older checkpoint can be superseded by the installed
rollup; verify actual CBS applicability instead of forcing it. Temporary WSL
keeper isolation requires a durable restoration checkpoint, then normal
deployment/stock-hash verification after servicing succeeds OR is abandoned.
Hypervisor Off prevents WSL2 operation and cannot qualify a working-Docker
repair. Distinguish reported VBS state from separately reported HVCI services;
missing registry keys alone do not prove either effective state.
For native WSL commands under Windows PowerShell5, ordinary stderr can become
an ErrorRecord even on exit0. Scope Continue only around the native invocation,
capture stdout/stderr and require its actual exit code; restore Stop afterward.
Do not replay a failed controller until its Linux workers and persistent receipt
are inspected. Interrupted image uploads resume only the exact owned path after
matching its entire existing prefix; then verify the complete remote SHA256
before docker load. Never overwrite a different prefix or stage a second copy.
Stage non-secret Bash payloads as owned LF scripts rather than flattening
nested quotes through Windows PowerShell5/WSL. Retain the exact native exit.
After host-wide Ethernet loss, do not attribute it to SageTV or silently replay
an installer. Preserve the owned partial download, collect adapter/events once
access returns, and resume only after an explicit identical-prefix check. Pace
large commissioning uploads at2MiB/s with the bounded helper; verify the final
remote package hash before staging/install. Pacing is not a proven NIC fix.
Each new server instance requires its own MCP credential/platform identity.
After native Windows to WSL cutover, never use the disabled native service's
activity token or Windows process/path oracle as Linux qualification evidence.
For mirrored networking, verify `wslinfo --networking-mode`; configuration text
alone is not proof. Stop only the owned keeper/empty dedicated distribution and
wait for actual VM exit before restarting it. Never terminate other workloads.
Initial stock media indexing can exceed a readiness deadline without a crash.
Preserve that failed controller receipt and observe the same JVM/container; do
not replay cutover, erase the database or claim health implies playback PASS.
Restart this deployment through `systemctl restart sagetv226-wsl.service`, not
`docker restart`: the attached Compose supervisor observes the stop and its
ExecStop otherwise stops the replacement container. Independently guard activity
before the service restart and verify stock files and actual runtime afterward.
Native/WSL ownership handoff must also wait for all six actual IPv4/IPv6
SageTV ports, not infer release from a stopped Windows service or empty listener
inventory. Mirrored binds remained unavailable beyond60s on the returned172
host. The WSL-only preflight is bounded180s with240s unit startup allowance;
it never kills a port owner. A final live handoff must succeed on its first
service attempt: an automatic retry after timeout is not a first-attempt PASS.
Verify the actual NVIDIA device request/UUID, driver capabilities and a real
GPU query/encode, not only `HostConfig.Runtime`. Docker can correctly use
`runc` with the NVIDIA DeviceRequest hook; a runtime-name mismatch alone is
not evidence of software fallback or missing passthrough. Retain the actual
runtime/allocation in the result and diagnose it before changing deployment.
Normal plugin manager restart-required jobs are loaded and independently
verified before submitting the next plugin install; never replay accepted jobs.
Local test catalogs must use distinct numeric development versions and matching
dependency minimums. Stock catalog parsing retains the first equal version;
the same version in SageTVPluginsDev.xml does not prove local packages won.
Verify installed wrapper/JAR/WAR hashes, loaded assets and runtime versions.

If an unavailable bridge requires the stock-STV bootstrap fallback, observe
each modal/menu transition before the next mutation; never run an unguarded
multi-key text-entry sequence across dialogs. Android's visible IME and the
server's text input are separate: do not inject native text behind an IME and
then navigate the assumed keyboard with server commands. Retire UI fallback
as soon as authenticated MCP works. Restart Bridge is not Rotate Token. Keep
existing credentials; if an accidental rotation occurs, record it honestly,
retain the prior credential privately and reconcile only that exact enrolled
token without printing it or changing unrelated configuration. Never classify
that recovery as token expiration or silently replay an installation.
  An old self-update receipt proves only that installed version, not a new
  pending install or restart exception. Record image-handoff recovery using
  its actual reason and fresh independent activity evidence; never relabel
  unknown UI activity as zero or reuse a stale install job as new authority.

If the user reports repeated Windows restarts, suspend playback/GPU load and
first collect read-only boot identity, System bugcheck/restart events and small
crash dumps. A host-wide timeout is not automatically an Ethernet defect.
Analyze dumps locally with matching Microsoft symbols; distinguish the observed
stack/bucket from an established root cause. Preserve original dumps. Any
host-wide power/driver/firmware experiment requires appropriate explicit
authority, a retained original configuration and exact rollback; do not disable
Hyper-V to manufacture WSL success or ship a host-specific workaround in native
Linux/Unraid defaults. Require actual subsequent stability and affected output,
not a successful configuration command alone.

## Every newly commissioned GPU: active bitrate control

The2026-12-05 standing requirement adds same-process encoder bitrate control
to every new GPU/host/backend matrix. Fixed encode success and HLS switching
do not qualify it. First measure video packets high/low/recovery with unchanged
encoder PID/start identity, clean decode and monotonic clocks; then run each
advertised Android/Web route with A/V/captions/seeks and restoration. Record
card/driver/engine/plugin/client/transport, not a universal vendor PASS. Keep
unsupported/unavailable routes explicit and retain safe negotiated fallback.
Current RTX2060 proof is linked from MIM-NVENC-002/FFMPEG-NVENC-002; it does not
certify AMD, other NVIDIA cards, HEVC runtime control or Windows.

## Stock-first runtime contract (2026-11-09)

Temporary approved JVM commissioning flags use the guarded recreation helper,
same pinned image and verified stock appdata. Save the original environment
privately, keep unrelated values and restore an originally absent variable
with explicit `--unset-env NAME`, not a permanent empty/diagnostic override.
Set/unset overlap and invalid names are refused. This is not permission to
change Core, application files or unapproved external destinations. Verify
recordings/UI/clients/encoders before each recreation and stock hashes after;
the helper retires only its exact stopped rollback after health/IP stability.

`SAGETV_CORE_FLAVOR=stock` is default. Validate verifies/stages the pinned
official binaries, without compiling Core or requiring XMLTV/MCP output.
Build creates separate stock production/debug tags; install validates a
temporary stock server and cleans only owned resources. Add-ons use SageTV's
plugin manager, never component copying or installed-plugin state seeding.
OS/Java/GPU libraries remain image responsibilities. Protected stock hashes
reject mismatched Core; no live175/232 migration is implicit.

Explicit `SAGETV_CORE_FLAVOR=vibe` selects the legacy workflow below. It cannot
update a stock runtime: image-flavor and appdata-marker guards reject legacy
component injection independently of caller-selected flavor.

## Task fix and server-boundary policy

Apply this policy to every task workflow, including dependency fixes across
Vibe repositories. Fix and test necessary plugins and update the test-server
plugin without asking again solely for repository-boundary approval.

Prefer the Android client, then a stock-compatible plugin. `.232` now uses
official stock Core; do not apply the former non-stock Core exception to it.
Protect Sage.jar, stock FFmpeg and bundled native files. Container OS/loader
integration can change without replacing those bytes, but requires affected
UI/playback tests as well as startup/health/hash checks.

Stock `.175` installation changes are limited to plugin installation/update.
Do not modify its stock Sage.jar, stock FFmpeg, Core binaries, or server
installation/configuration files. Preserve user settings, recordings and
unrelated clients; reversible supported SageTV playback APIs remain allowed.

`.232` restarts are permanently authorized, reaffirmed2026-11-09 for the
missing-MCP bootstrap. Do not repeatedly ask. Observe activity when available;
record unavailable APIs as UNKNOWN, never a fabricated recording-idle result.
  Always ask the user before restarting stock `.175`, even when it appears idle,
  unless an explicit user-granted bounded restart window is active. Record
  its UTC expiry in the task/handoff, and check expiry and revocation before
  every restart. After expiry or revocation, ask again; stock files stay protected.

Update owning TASKS.md, linked dependencies and the workspace suggested order
as work changes; move completed checkoffs into the checklist change ledger.
Test only affected gates, preserve unrelated completed matrices, and do not
stop independent authorized work for a status question or a dependency-only
permission request. Unrelated work, publication, destructive actions and
interruption of recordings/other users still require their own authority.

Run `dev.cmd` or `./dev.sh` with `test`, `validate`, `build`, `install`, or
`all`. Test checks scripts, validate stages exact component artifacts, build
creates production/debug images, and install runs clean runtime validation; it
does not deploy to or modify Unraid.

Put changed-files ZIPs in `artifacts/downloads`, then run `update.cmd` or
`./update.sh`. Generate a verified package with `create_ai_handoff_zip.cmd`.
The sibling build environment's `WORKFLOW.md` defines the shared format.

## Fast runtime component updates

Use the one unified development container to build the changed component, then
package only that payload:

```bash
../opensagetv-vibe-build-env/opensagetv-vibe-dev.sh runtime-update-package core
../opensagetv-vibe-build-env/opensagetv-vibe-dev.sh runtime-update-test core
```

Valid names are `core`, `xmltv`, `tmdb`, and `comskip`; `runtime-update-test
all` runs the package/install/rollback self-test for every component. Updates
are written under `output/component-updates` with a SHA-256 sidecar.

FFmpeg/MIM is intentionally not a container component. Build its runtime in
`opensagetv-vibe-ffmpeg-mim` and install/update it through
`opensagetv-vibe-FFmpeg-Plugin`. The plugin owns `SageTVTranscoder` and
`plugins/SageTVFFmpegPlugin/runtime`; the container retains stock `ffmpeg` as
the no-plugin and failure fallback.

Deploy a tested package to the isolated Unraid instance without rebuilding or
reloading Docker:

```bash
./scripts/deploy-component-update.sh UPDATE.tar.gz 192.168.10.175 SSH_KEY
```

The default target is container `sagetv-vibe-server-u26-gpu-j11` and appdata
`/mnt/user/appdata/sagetv-vibe-server-u26-gpu-j11`. Override them only with
the explicit `SAGETV_CONTAINER` and `SAGETV_APPDATA` variables. The installer
creates an appdata backup before replacement and fails/rolls back on an
unhealthy restart. Use `scripts/component-status.sh` for installed revision
and hash evidence and `scripts/rollback-component-update.sh` for recovery.

## Runtime image rebuild policy

Run `runtime-image-status` first. Rebuild production/debug images only when
Ubuntu packages, Java, drivers, system libraries, the runtime Dockerfile,
entrypoint/supervisor, or other container-environment inputs change. Core,
XMLTV, TMDB, and Comskip source edits use component updates. FFmpeg/MIM uses
the separate SageTV plugin lifecycle. `build.sh` uses
BuildKit cache, skips matching fingerprints, and removes only obsolete
OpenSageTV Vibe image layers; it never performs a global Docker prune.

When commissioning a newly loaded runtime image,
`scripts/recreate-unraid-test-container.py` preserves the previous Vibe test
container only until the replacement passes health, expected-IP, and stability
verification. Successful verification removes the old stopped container and
its unreferenced Vibe image automatically. Use `--retain-rollback` only when an
explicit diagnostic rollback gate requires it. The protected production
container and unrelated Unraid resources remain outside this workflow.

For separately requested orphan-image cleanup, inventory disk/image/container
references first, then use `scripts/cleanup-unused-vibe-images.py` with exact
full SHA256 IDs and the expected test IP. Dry-run before `--execute`. Tagged
images must be exclusively Vibe-owned; dangling images additionally require
the exact Vibe container source label. Recheck references including stopped
containers before every removal, never force, and verify the active container
ID/image/start time/health remain unchanged. Do not prune unrelated images,
volumes or build caches. Record actual filesystem savings after Docker's
asynchronous layer deletion, not the sum of virtual image sizes.
