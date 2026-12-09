# OpenSageTV Vibe Container

Stock Windows11/RTX2060 commissioning is recorded separately in
[STOCK-010](artifacts/results/STOCK-010/RESULT.md): official9.2.18/Java11,
normal-manager optional plugins, Non-Pro and host Chromium/WebKit NVIDIA
playback. It is not a Windows Docker image or physical iPhone qualification.
The report distinguishes supported HLS switching from currently unavailable
Windows same-process NVENC/continuous Transcoded Push integration, and records
the pcuser-authenticated service media/guide mappings without publishing secrets.

## Default: stock SageTV on current Ubuntu

Ubuntu GPU test host `.225` is commissioned separately from Unraid. Its
[deployment/storage/GPU notes](deploy/ubuntu225/README.md) describe the pinned
stock image, normal-manager add-ons, `.175` Samba recordings and required-mount
startup. The installed RTX2060 now has actual plugin/Non-Pro/host-browser
qualification in [STOCK-008](artifacts/results/STOCK-008/RESULT.md). AMD/P400 and
other untested platforms remain pending, not inferred from the toolkit.

Default builds now use the **unchanged official SageTV Linux9.2.17 release**
on Ubuntu26.04/Java11. No Vibe Core build/injection. `config/stock-core.json`
pins official archive/JAR hashes; staging verifies the full file inventory,
and startup verifies protected JAR/native files without replacing mismatches.
The original stock FFmpeg fallback is protected as well: the FFmpeg plugin
uses its separate runtime and `SageTVTranscoder` bridge, not a stock replacement.

The image owns OS/Java/GPU libraries, the official SageTV distribution and
container process integration. It does **not** install XMLTV, MCP, FFmpeg/MIM,
Client Extension, Comskip or Gentuner add-ons, fabricate plugin registrations,
select an EPG importer or reset plugin settings. Use SageTV's normal
Detailed Setup -> Plugins installation/configuration flow. Catalog availability
is external; GitHub publication does not prove an entry is listed in-app.

Install FFmpeg/MIM for hardware transcoding, XMLTV for XMLTV feeds, and Client
Extension only for its qualified optional features. MCP is optional test
automation, never a normal playback dependency. The plugin manager owns add-on
downloads, dependency checks, enable/disable, upgrades and removal; do not
extract plugin JARs manually as an image bootstrap.

The official generated V9 catalog checked on 2026-11-09 still advertises
FFmpeg Linux beta 0.1.2 and TMDB 0.1.1; it does not list the current Client
Extension, Core MCP or Vibe XMLTV wrappers. Do not confuse a GitHub release or
submitted catalog PR with manager availability. Install only entries actually
available in the manager, review their versions, and wait for catalog updates
for missing entries, or stage a reviewed supported `SageTVPluginsDev.xml`
catalog using `scripts/stage-stock-plugin-catalog.py`. That helper stages only
verified ZIP downloads/descriptors; the real manager must still install them
and their dependencies. It never extracts JARs or creates registrations.
Current-catalog installation remains a separate acceptance gate.

Behind a private TLS gateway, put only administrator-approved CA certificates
under the separate stock appdata `certs/` directory (`.crt`, `.cer`, `.pem`).
Startup imports them into Java's trust store; HTTPS verification stays enabled.
Do not bake site certificates or credentials into the image. Build-time curl
also needs a valid host/container trust chain; never use `--insecure`.

New tags end in `u26-gpu-j11-stock` / `-stock-debug`. Use
`unRAID/opensagetv-vibe/sagetv-stock-u26-gpu-j11.xml` and separate
`/mnt/user/appdata/sagetv-stock-u26-gpu-j11` appdata. Never reuse production or
Vibe appdata; no automatic migration or silent Core replacement is performed.

```text
dev.cmd test
dev.cmd validate
dev.cmd build
dev.cmd install
```

Linux uses `./dev.sh`. The one reusable development container runs these;
install means isolated runtime validation, not Unraid deployment. `runtime-all`
exports checksummed stock images locally, not to a registry. Stock appdata
rejects old component-copy installers; use the plugin manager for add-ons.

Intel QSV/VAAPI and AMD VAAPI userspace libraries are supplied. Map `/dev/dri`
and retain the host kernel driver. NVIDIA requires its host driver and container
runtime/device injection; Ubuntu inside Docker cannot install Unraid's kernel
driver. New libraries do not add codecs to unsupported hardware. FFmpeg plugin
capability tests own software fallback; actual hardware passes are recorded
per device/vendor, not inferred from installed packages or an image build.

For Intel/AMD, expose `/dev/dri`; startup grants the non-root SageTV user the
mapped device groups. For NVIDIA, configure the host NVIDIA driver/toolkit,
select the GPU UUID with `NVIDIA_VISIBLE_DEVICES`, enable the host's NVIDIA
container runtime, and set `NVIDIA_DRIVER_CAPABILITIES=compute,video,utility`.
The stock Unraid template leaves NVIDIA visibility `void` until configured;
do not enable an unavailable runtime on Intel/AMD/software-only hosts.

Missing Core-only DVD/protocol features are not silently claimed. Client-first
and stock-compatible plugin paths remain; private-Core replacements require
their own implementation and gates. See Client Extension's DVD_CORE_PARITY.md.

STOCK-005 deployed the official bytes to isolated `.232` with separate stock
appdata and preserved the old Vibe appdata. Base health/IP/hash gates passed,
but a real first-STV connection exposed the known embedded-PNG/system-PNG
collision. The former Vibe fix rebuilt ImageLoader; that is not copied here.
The stock launcher instead preloads the hash-verified original ImageLoader
before the JVM introduces modern font libraries. This changes loader order,
not Sage.jar or a native binary. The focused global-PNG regression and isolated
remote-STV rendering gates qualify this separately from TCP-only health.
It does not claim to repair every malformed-input defect in upstream PNG.
The revised image is applied to `.232`; all eight reviewed plugin entries
are installed through the actual manager (XMLTV/SageMC remain development
packages). Intel VAAPI/QSV full synthetic pipelines and selected Non-Pro
playback controls pass. STOCK-003/005 now also qualify the affected fallback,
Exo reverse-seek and readable CEA/Teletext/DVB gates. Missing private DVD parity
remains explicit STOCK-004/VCE-003; `.175` is untouched. Production includes
net-tools because unmodified stock discovery invokes ifconfig.

## Legacy Vibe lane (explicit opt-in only)

All historical composition below applies only with `SAGETV_CORE_FLAVOR=vibe`.
Its seeded XMLTV/MCP/defaults are absent from the new stock lane. Keep appdata
separate. This comparison lane is retained, not a stock-runtime dependency.

This fork retains the original `sagetv-dockers` history and adds
`opensagetv-vibe-server`: a clean Linux/amd64 SageTV server on Ubuntu 26.04 and
OpenJDK 11. It supports Intel QSV, AMD VAAPI, and NVIDIA device integration,
uses an in-container restart supervisor, and has production and debug targets
from one Dockerfile.

The immediate upstream goal is for both canonical stock SageTV and Vibe Core
to run on this current-Ubuntu foundation. The required canonical Core reviews
are `google/sagetv` #516 (container-configurable launcher), #519 (source-clean
build), #528 (GCC/64-bit native compatibility), and the separable Ubuntu/
ImageLoader portions of #529. After those changes pass a stock-Core lane, a
separate, narrowly scoped PR to `OpenSageTV/sagetv-dockers` will propose the
current-Ubuntu runtime image beside the legacy image. Vibe-only plugins and
commissioning policy are not prerequisites for that stock image.

The canonical interface is the sibling build-environment wrapper:
`opensagetv-vibe-dev.ps1 all` on Windows or `opensagetv-vibe-dev.sh all` on
Linux. It stages the locally tested Core, XMLTV, and Core MCP plugin outputs, builds
both targets, starts a clean server, performs lifecycle-soak, discovery,
plugin, and OpenDCT tests, and creates offline image exports. `build.sh` and
`build.ps1` remain component
developer conveniences; a release must use the unified pipeline.

## Distribution and commissioning

This project does not publish container images to GHCR, Docker Hub, or another
registry. The unified release pipeline writes checksummed production and debug
image archives under `output/releases/<version>/images/`. Transfer the selected
archive and its `.sha256` file to the target host, verify it, and load it:

```bash
sha256sum -c opensagetv-vibe-server-u26-gpu-j11.tar.gz.sha256
gzip -dc opensagetv-vibe-server-u26-gpu-j11.tar.gz | docker load
```

The `ghcr.io/...` image spelling is retained only as the canonical local tag
stored inside the archive and referenced by the Unraid XML. No workflow in this
repository logs into a registry or executes `docker push`.

The runtime image is a stable Ubuntu/Java/GPU environment. Ordinary Core,
XMLTV, TMDB, Comskip, or separately installed FFmpeg-plugin changes do **not**
require rebuilding that image.
Build and validate the component in `opensagetv-vibe-dev`, create a verified
component update, install it into appdata, and restart only SageTV. Use
`runtime-image-status` to see whether an OS/container input actually changed;
`runtime-images` exits successfully without rebuilding when the production and
debug fingerprints already match. Set `FORCE_RUNTIME_IMAGE_BUILD=true` only
for an intentional runtime-baseline refresh.

```bash
../opensagetv-vibe-build-env/opensagetv-vibe-dev.sh runtime-update-package core
./scripts/deploy-component-update.sh \
  output/component-updates/opensagetv-vibe-core-REVISION.tar.gz \
  UNRAID_HOST SSH_PRIVATE_KEY
```

The same update path supports `core`, `xmltv`, `tmdb`, and `comskip`. The FFmpeg
runtime is installed and updated through `opensagetv-vibe-FFmpeg-Plugin`,
not as a container component. The component path verifies
hashes, stops only the selected test container, backs up replaced files,
installs atomically under appdata, restarts the container, and runs a
component-specific health check. `rollback-component-update.sh` restores the
most recent backup. Never target the protected production container unless an
administrator explicitly chooses it.

For component-only takeover and updates, use the consistent root interface in
[`WORKFLOW.md`](WORKFLOW.md). Every launcher resolves from its own directory.

The artifact staging script rejects missing files, an invalid Core gzip, an
invalid XMLTV JAR, or any source/destination hash
mismatch. Runtime images receive OCI and component revision labels for the exact
source commits used by the build.

Runtime validation reuses its one temporary SageTV container for an unexpected
JVM-exit recovery and three complete container restart cycles. Every cycle
requires TCP readiness, healthy Docker state, Tini as PID 1, zero zombies, a
live PID file, and bounded file-descriptor, thread, and RSS growth. Set
`OPENSAGETV_VIBE_RESTART_CYCLES` to a value of at least two to lengthen the
test; the unified Windows and Linux wrappers forward it into the development
container.

For Unraid, load the saved image on the low-power server and install
`unRAID/opensagetv-vibe/sagetv-vibe-server-u26-gpu-j11.xml` as a CA template. Assign a
unique custom `br0` IP so this clean instance can coexist with the current
server. Its container name is `sagetv-vibe-server-u26-gpu-j11` and its appdata
default is `/mnt/user/appdata/sagetv-vibe-server-u26-gpu-j11`; no
configuration is migrated.

The guarded `scripts/recreate-unraid-test-container.py` replacement helper
keeps the previous Vibe container only while the replacement passes Docker
health, expected-IP, and a default 30-second continuous stability gate. It
automatically restores the previous container if that gate fails. After the
gate succeeds, it removes the stopped prior container and its unreferenced
Vibe-owned image; it never prunes globally or targets another container.
`--retain-rollback` is available only for an intentional rollback
investigation.

The bundled XMLTV importer is registered automatically as
`xmltv.XMLTVImportPlugin`; SageTV's obsolete EPG license service is not used.
Reusable `common.properties` and `xmltv_*.profile` files are seeded directly in
the SageTV server root on first start. Existing user-modified profiles are not
overwritten on an image upgrade. Provider examples remain under
`.config/xmltv-examples`.

Every Vibe server image also includes and registers the bounded
`OpenSageTVVibeCoreMCPPlugin` Standard plugin. The plugin starts enabled but
securely listens only on `127.0.0.1:8270` and generates a unique bearer token.
An administrator must explicitly allow a LAN listener before an external MCP
adapter can connect. Image upgrades refresh the tested plugin JAR when its
seed fingerprint changes while preserving its enable state, listener choices,
and token in persistent appdata. The exact Core MCP seed also participates in
the image-reuse fingerprint, so a later plugin revision cannot silently retain
an older image.
The Unraid template maps `/mnt/user` to `/unraid` so provider files such as
`/unraid/appdata/xmltvdata/*.xml` remain readable. A clean install creates
`Sage.properties` before applying these container-managed defaults.

For HTTPS feeds or channel-logo sites intercepted by a private TLS gateway,
place the administrator-provided root CA (`.crt`, `.cer`, or `.pem`) under
`/mnt/user/appdata/sagetv-vibe-server-u26-gpu-j11/certs`. At each startup the
container validates those files and imports them into Java's trust store.
Certificate checking remains enabled; the image never uses a trust-all TLS
handler.

The image includes Ubuntu 26's `libvpl2`, `libmfx-gen1.2`, Intel media driver,
Mesa VAAPI/Vulkan runtime packages, and Ubuntu's supported FFmpeg runtime.
The SageTV `ffmpeg` executable therefore has a complete matching Ubuntu 26
runtime instead of depending on libraries omitted from a minimal image.
`libmfx-gen1.2` supplies the Intel GPU implementation required when an external
FFmpeg plugin selects QSV; `libvpl2` alone is only the dispatcher. The image
does not bundle, seed, enable, reset, or update Vibe FFmpeg/MIM. Without the
optional plugin SageTV uses its stock `ffmpeg`; with the plugin installed, the
plugin performs capability preflight and deterministic software fallback.

## Persistent appdata payload policy

On a clean deployment the image seeds Core, stock `ffmpeg`/`ffmpeg.stock`,
XMLTV, Core MCP, Comskip, and container-owned plugin assets into appdata. Appdata is then authoritative:
manual or component-package replacements survive SageTV and Docker restarts.
On an actual image update, only payloads whose image seed fingerprint changed
are refreshed. Database, properties, plugin state, XMLTV profiles, recordings,
and unrelated administrator files are never reset. The explicit
`*_RESET_FROM_IMAGE=true` options remain recovery controls, not normal update
steps.
