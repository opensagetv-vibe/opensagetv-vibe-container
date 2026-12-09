# OpenSageTV Vibe Container tasks

PUBLISH-002 (Web owner),2026-12-09: publish reviewed stock-container source/docs.
Keep the paused STOCK-016/017 candidate experimental and inactive; no production
image promotion or host experiment is implied. The supported upstream Java11
GPU target is updated separately on its narrow existing PR, not by merging this
legacy fork's main branch into upstream.

> **Pre-commit task maintenance:** Immediately before every repository commit, move
> completed `[x]` items out of active sections and into
> `## Checklist change ledger`. Preserve IDs, evidence, and context; never
> discard completion history. Active sections contain unchecked work only.

This is the only active container backlog. Completed work moves to the
checklist change ledger; release evidence is also recorded in `CHANGELOG.md`
and `HANDOFF.md`.

- [ ] **STOCK-016 - Diagnose and mitigate Windows172 D3D12 VAAPI failures.**
  **ON HOLD by explicit user request2026-12-09.** Repository/release readiness
  now takes priority. No further WSL/OS experiments, installers or GPU runs.
  Preserve the inactive candidate and open crash evidence; do not advertise
  unqualified capabilities. Current state/maintenance restoration obligation
  is recorded in HANDOFF.md. This task is not completed or release-certified.
  User2026-12-09 authorizes the isolated RTX2060 follow-up. Preserve completed
  STOCK-015 NVENC/native/consumer evidence and stock Core/FFmpeg/settings.
  Verify pinned host/card/driver/activity, reproduce HEVC two-frame I/O/timeout
  and VPP scale/deinterlace SIGSEGV outside playback, collect actual backtraces
  and identify the failing FFmpeg/Mesa/Windows-D3D12 boundary before updates.
  Qualify bounded container-library/diagnostic-engine or plugin fixes where
  supported; no Core changes or unsupported-as-PASS. Retest all affected
  GPU-check recipes and only affected provider/Non-Pro/Chromium/WebKit paths,
  including measured same-process bitrate control for any newly advertised
  route. Restore settings/ownership and retire owned staging/images. No175/
  232/Pro/publication changes or broad replay of completed vendor matrices.
  Current: clean exp02/28 CPU-source tests/installed GPU-check/plugin and
  Non-Pro HLS/Push picture-caption-seek pass. Browser decoded/caption/seek
  component rows pass, but visible presentation and final stability are not
  fully qualified. Four recent bugchecks (three0x20001, one0x1CA) block more GPU
  runs until investigated; no Mesa/NVIDIA root cause is proven. Normal113/
  NVENC deployment is restored, protected20 matches. Original8-vCPU settings,
  finite lease release,215 Android preferences/power and exact helper/image
  cleanup verify. Candidate remains inactive for the open work; see
  artifacts/results/STOCK-016/RESULT.md and QUALIFICATION.json.
  Follow-up core-parking trial FAILED despite actual unparked-counter proof
  and three passing focused GPU tests. Fourth dump120926-11265-01 is0x20001/
  32/1 in a svchost memory-protection/Hyper-V TLB flush; no culprit proven.
  No reboot command or candidate redeployment occurred. Startup rollback,
  duplicate-plan/task/helper removal and125549Z stock20/NVENC/idle verify.
  User reports BIOS C6/Turbo already disabled. Current stable WSL installed;
  Windows Update offers only old already-installed CU, no safe current fix
  identified. Automatic/private first kernel dump is prepared for a NATURAL
  failure, not forced or claimed captured/fixed. Need richer failure evidence
  or a qualified upstream/firmware remedy before more GPU playback; preserve
  original settings and do not change supported Hyper-V scheduler as a guess.
  Intel comparison retains its actual0x13A/Portmaster and documented later
  sleep/planned-restart evidence, not an FX-only diagnosis. Older172 kernel
  0x3B/ExFreePoolWithTag at uptime12.454s has HypervisorPresent0: pre-Hyper-V
  host fault, cause/relationship unproven. Needed pool page unavailable in96%
  dump; no RAM/driver blame from missing data. Preserve private512MB kernel
  evidence and obtain a current complete kernel dump, not another blind retry.
  Continued1335Z: guarded graceful Windows restart accepted after idle MCP/
  MIM and stock20 guards; boot133659Z, same113 container/stock20/SSH/console
  recovered. Automatic kernel capture settings survive boot; effective dump
  writing remains untested. A subsequent single-setting supported WSL
  autoMemoryReclaim=disabled trial was PREPARED with startup/90-minute rollback,
  but the connection dropped during WSL termination1341Z. Actual trial and
  crash state remain UNKNOWN; inspect receipts, no replay or PASS. Host SSH/
  MCP/ping and known prior addresses are down, one WOL attempt sent; local
  screen status requested. Original WSL settings are backed up in the receipt.
  Read-only SFC finished but its post-command collector failed; independent
  CBS shows a OneDriveSetup.exe repair line, not an identified kernel culprit
  or a clean-SFC/host-repaired claim. No OS update or new GPU run was submitted.
  Subsequent recovery: one authorized plug cycle135815–135820Z recovered
  boot135906.500Z. Original WSL config/no new dump/stock20/same113 container
  verify; trial receipt312 NUL bytes, rollback task absent. Do not replay.
  User authorizes ONE power-cycle attempt PER DISTINCT confirmed unrecovered
  hard hang, never normal boot delay or repeated resets of the same incident.
  Current mitigation attempt: guarded1406Z graceful restart disables only
  WSL keeper auto-start temporarily. Boot140721Z verifies no vmmem/keeper
  Disabled/original WSL settings/console+SSH. Official catalog-pinned October
  security CU and checkpoint are staging for supported OS servicing; no force
  applicability, no install success or crash-fix claim. Keep WSL unlaunched
  during servicing, inspect installer receipts on failure, and restore original
  keeper/deployment/stock20 after maintenance before affected gates.
  Security suggestion checked read-only: hypervisor Auto, VBS status2, HVCI/
  Credential Guard not reported running; no security change applied. Both CU
  hashes verify. Old checkpoint rejected as superseded, target WUSA remote
  access denied with baseline unchanged/no pending reboot. A single bounded
  local SYSTEM normal DISM job is now submitted; no force, restart, update
  success or crash-fix claim. Inspect its durable result before restoration.
  User subsequently requests cancel optional preview KB5132057 (not the
  submitted security CU). Cached query found no pending match; expanded query
  is submitted, not cancellation proof. User saw Downloading then a hang/
  reboot after SSH loss144926Z. No new agent restart or power cycle; last
  observation is OS-only/keeperDisabled/no vmmem. Wait for recovery, then
  inspect actual receipts/events/dumps/packages. Hold reboot while preview
  state is unresolved; do not kill servicing or replay ambiguous operations.

- [ ] **STOCK-017 - Investigate missing Mesa D3D12 MPEG-2 decode implementation.**
  **ON HOLD with STOCK-016 by user request2026-12-09.** Keep the implementation
  experimental/default-off and outside production release qualification.
  User2026-12-09 asks why not add MPEG-2 while patching Mesa. First independently
  query the actual Windows D3D12 profiles/support through WSL, not vainfo alone,
  and establish whether this adapter/driver exposes the required VLD path.
  If present, prototype an isolated Mesa backend extension using public D3D12
  APIs: picture/quantization/slice/reference/field handling and actual clean
  MPEG-2 decode plus processing/encode. Keep generic codec build flags distinct
  from backend implementation. No Core changes, no software-as-hardware PASS
  and no Intel/AMD qualification inferred from RTX2060. Finish STOCK-016 affected
  fixes first; preserve the verified NVDEC route and explicit unsupported paths.
  Current: default-off MPEG-2 now passes clean-image90-frame progressive/TFF/
  BFF/1080i pixel tests, actual processing and affected Non-Pro gates. Still
  open for STOCK-016 browser/stability acceptance; Intel/AMD and separately
  field-coded streams remain unqualified. No normal default enablement; see
  artifacts/results/STOCK-017/RESULT.md.

STOCK-015 is scoped complete2026-12-09; see artifacts/results/STOCK-015/RESULT.md
and parent STOCK-015 for exact acceptance, builds, final preservation and limits.

STOCK-013 is scoped complete2026-12-08: see artifacts/results/STOCK-013/RESULT.md
and parent STOCK-013 for installed builds, actual affected consumer/output
proof and final preservation. Explicit unsupported/unexplained observations
remain non-PASS; no other-card/platform, Pro or publication inference.

STOCK-010 requested Windows226 commissioning is complete in its ledger/result.
Same-process Windows NVENC/Push is additionally qualified by MIM-WIN-002 and
its owning provider/consumer results. Other vendors remain separate below.

- [ ] Deferred absent hardware/platforms: qualify other AMD models/Unraid AMD
  and other NVIDIA cards/host combinations before claiming them. STOCK-013
  completes native Linux225 HP RX5500/Mesa26.2.4 only. STOCK-008
  now proves Ubuntu225 RTX2060 output/fallback and both clients; that is not
  other AMD, Pascal P400 or Unraid-NVIDIA qualification. Intel VAAPI/QSV gates retain
  their recorded scope; absent hardware is not qualified. Per2026-12-05 standing
  rule, every new GPU/host/backend also requires active same-process bitrate
  high/low/recovery output and each advertised client-route gate. Fixed encode
  or HLS switching is not a substitute; unsupported rows remain explicit.

## Remaining stock parity

STOCK-012 is scoped complete: RX5500 native first and separate WSL consumers,
bounded MIM/Web/Android corrections, actual growing/adaptation/caption tests,
final stock/settings/ownership verification and temporary-resource cleanup.
Driver/in-place/host failures remain explicit; see its ledger/result.

- [ ] **STOCK-004 - Client-first stock parity follow-ups.** Missing features
  belong in Android first, then bounded Client Extension/FFmpeg services.
  Linux VCE-003 NTSC/ALADDIN plus VCE-014 PAL/sparse-SPU/real-angle/measured-scan
  acceptance is COMPLETE to recorded scope; only Windows platform qualification
  remains DEFERRED by the user. See Extension results/VCE-014/RESULT.md. Optional provider
  stays default off, no copied private VM/pusher or blanket Core/format parity.

This supersedes the old default composition and source-build prerequisites:
official binary stock compatibility is the first lane, legacy Vibe is opt-in.

## Checklist change ledger

- [x] **STOCK-018 - Windows172 console autologon and system SSH (2026-12-09).**
  User requested pcuser automatic console login and interpreted "ssd server"
  as OpenSSH sshd. Microsoft-signed Autologon3.10, LSA secret presence without
  exposing the value, plaintext Winlogon password absent. Running Automatic
  LocalSystem sshd already existed; idempotently retained it without restarting
  the connection or relaxing authentication. Natural host restart124949Z then
  shows PCUSER console/Explorer session1, fresh authenticated SSH and IPv4/IPv6
  listeners belonging to service PID4504. No intentional reboot, SageTV/Core/
  FFmpeg/settings replacement, password in source/report or new firewall rule.
  Actual post-state resolved a GUI exit-code check without repeating credential
  setup. Initial wrong-case official download URL corrected using exact link;
  no installed operation replay. See artifacts/results/STOCK-018/RESULT.md.

- [x] **STOCK-015 - Windows172 RTX2060 affected WSL/NVIDIA requalification.**
  Same original226/AMD172 machine now has RTX2060 again. Verify pinned identity,
  actual GPU/driver/clock/stock and exclusive ownership, qualify native Windows
  MIM-WIN-004 first, then switch only dedicated WSL profile/runtime/plugin
  settings to NVIDIA through supported interfaces. Current MIM40 and Web,
  actual GPU-check/output, supported growing/rate/Non-Pro/browser paths and
  final stock/settings/tuner/owners/image cleanup. Preserve Linux/Unraid defaults,
  previous AMD/native rollback, unrelated WSL/workloads and original media.
  No175/232/Pro/Core/publication changes; no inherited GPU/fallback PASS.
  Completed2026-12-09 to the recorded scope.
  Scoped complete2026-12-09: native Windows172 first, then dedicated NVIDIA
  WSL113; supported Non-Pro1259/Chromium/WebKit recorded/growing/source/audio/
  caption/seek/pause and same-process packet-rate gates pass. Final native37/
  Linux20 stock, current215 preferences, settings, exact tuner and exclusive WSL
  ownership verify. Old unused image and finite awake lease retired; permanent
  plan/WSL keeper preserved. D3D12/VAAPI failures and unexplained host/browser
  observations remain non-PASS. No Core/Pro175/232/publication change.
  Evidence: artifacts/results/STOCK-015/RESULT.md and parent STOCK-015/QUALIFICATION.json.


- [x] **STOCK-013 - Native Linux225 RX5500 commissioning and acceptance.**
  User2026-12-08 boots the dual-boot Linux host and requests all remaining AMD
  testing. Verify exact GPU/driver/render nodes and protected20; checkpoint old
  NVIDIA deployment/appdata/settings and change only dedicated225 to explicit
  AMD/runc/DRM. Preserve read-only production media/guide and tuner assignments.
  Qualify actual GPU-check, supported native decode/filter/encode, pixel/cadence,
  high/low/recovery same-process rate output or explicit unsupported fallback,
  normal-manager optional plugin updates, Non-Pro and Chrome/WebKit recorded/
  growing/audio/CC/seek/pause/source/EOF/slow-link/fallback. Investigate RX5500
  HDMI no-picture separately from headless encoding; no forced display/BIOS
  changes without a diagnosed need. Final settings/stock/owners/power and one
  active image, owned raw/staging cleanup. No Core175/232/Windows/publication.
  Console subcase: user confirmed temporary tty1->RX5500 visible and requested
  persistence/both outputs. Enabled host-only identity-selected tty1 RX5500 /
  tty2 onboard service plus getty2 passes readback and identity tests.
  Distinct terminals, not mirroring; single-RX-framebuffer boot now passes;
  dual-screen visibility remains unverified. STOCK-014 owns local autologin
  and absent-NVIDIA OS guards; it does not close the remaining GPU consumers.
  Completed2026-12-08 to the recorded native225/RX5500 scope. Final40 stock
  hashes, INI/engine/settings, exact tuner3 release and idle pass; compact
  results retain MIM40 source-frame proof and explicit browser observations.
  Raw completed captures retired recoverably; no Core/Pro/publication change.

- [x] **STOCK-014 - Linux225 hardware-conditioned NVIDIA services and local
  console autologin (2026-12-08).** Explicit user request: both video consoles
  autologin jzhvymetal, SSH still authenticated. Seven host-only service guards
  inspect actual PCI display devices, retain installed drivers/unit policy,
  skip absent NVIDIA with77; initial exit1 defect diagnosed against powerd's
  SuccessExitStatus1 and corrected. Zero failed units/no fresh NVIDIA kernel
  attempts; both getty commands match, actual tty2 login, tty1 shell preserved,
  unchanged SSH hashes and independent auth-none rejection pass. Optional
  onboard framebuffer no longer fails boot; stale SageTV image preflight fixed
  after user's reboot, stock20 preserved. Eleven focused source tests pass;
  unreadable PCI inventory also returns77 rather than failing open through1.
  See artifacts/results/STOCK-014/RESULT.md. No second physical display,
  reinserted NVIDIA, generic image or remaining GPU consumer PASS inferred.

- [x] **STOCK-012 - Qualify RX5500 Windows .176 WSL/Docker.** User2026-12-07,
  same enrolled former226/USB NIC. Native MIM-AMD-WIN-001 completed first.
  Separate AMD/runc image112/dxg/DRM/RO-WSL deployment preserves original NVIDIA
  compose and Linux/Unraid defaults. Actual checker112 all13 recipes6P/4F/3U;
  H264/software-filter GPU encode works, VPP/HEVC/profile/in-place limits stay
  explicit. Normal-manager MIM36 CPU resize/Web1640 primary-video clock plus
  Non-Pro1255 caption-owner correction qualify supported transports/delegates,
  audio/CC/seek/pause/source/EOF/fallback, actual800kbps adaptation/recovery,
  four Android/twelve seeks and six browser true-growing rows, final D1 growing
  HDMI/new-write-head and four quality-caption delegates. Final213141Z protects
  stock20/native38/runtime/INI/WAR and exact tuner checkpoint with zero owners;
  enables AMD-only service without restart, native Stopped/Disabled/keeper
  Running. Owned awake task released213308Z; permanent plan/media/keys preserved.
  Host0x1CA remains unresolved, no GPU/SageTV attribution. Results/timings and
  compact CONSUMER_SUMMARY/RETIREMENT preserve evidence. No Pro175/232/Core or
  publication changes; unrelated deferred hardware/platform work stays open.

- [x] **STOCK-011 - Commission stock SageTV Linux Docker on Windows226 WSL2.**
  User2026-12-06 authorizes Docker/WSL setup and disabling the native SageTV64
  service at guarded cutover. Preserve its installation/appdata and all other
  servers. Use the same stock Linux image on Windows/WSL and native Linux,
  separate clean appdata, Samba media/guide, normal-manager plugins and bounded
  startup/network/storage controls. Verify RTX2060 NVENC/NVDEC and Mesa D3D12
  VAAPI independently with actual codecs, scaling/deinterlacing, growing inputs,
  high/low/recovery rates, all advertised Non-Pro/Web transports and restoration.
  Dependencies GPU-WSL-001 / MIM-WSL-001 / FFMPEG-WSL-001 / TRANSPORT-038 / WEB-162. Real
  capability refusals are not PASS; do not infer AMD/Intel from this NVIDIA host.
  Host preflight: MSI760GM-E51/BIOSV3.6, FX8120 has VM extensions/SLAT.
  User enabled SVM and rebooted;20261206T043053Z confirms firmware=true and
  WSL/VMP features enabled. Official signed/hash-verified WSL3.0.5 installed
  exit0; user's updates/reboots enable hypervisor/vmcompute. Ubuntu24.04.5 imports
  and boots; Docker29.10.1/Toolkit1.20.2 install PASS. No GPU/playback inference.
  Host loses networking0527Z; user reboots0536Z. Exact-prefix resume/full archive
  hash and loaded image identity pass. Native final audit053909Z passes.
  Mirrored networking is actually observed054659Z after waiting for VM exit;
  read-only media/guide mounts pass054955Z. Ethernet loss cause remains unproven;
  no NIC settings changed. Nine actual diagnostic GPU pipelines pass after the
  WSL-only loader-path fix; not MIM/client proof. Guarded native disable/cutover
  starts the stock server;150s deadline expires during initial NAS indexing,
  then the same container is healthy/accepts Non-Pro. Stock wizard/MCP27 normal
  manager bootstrap and new authenticated WSL activity pass;214 device settings/
  power restored. Host loses networking again around0648Z during large MIM
  upload; user restores Windows1113Z. Verified-prefix paced resume/full package
  hashes pass. Equal-version public catalog selection initially installs older
  packages: distinct numeric local versions correct manager routing. Actual
  MIM0.4.28/provider hashes and stock20 pass113212Z. Restart the owning systemd
  service, not Docker beneath its Compose supervisor. Ten local paced/
  verified-prefix safety tests pass, not a NIC repair. Continue Ethernet evidence,
  configure writable recording storage, finish Linux
  plugin installs, D3D12 investigation and actual MIM/client gates.
  Host drops ping/SSH/bridge again1135Z after a guarded systemd restart; its
  readiness remains UNKNOWN. Preserve receipt113459Z, inspect before retry.
  Eleven bounded commissioning and three Web target/dispatch tests pass locally;
  actual hardware/client rows remain unqualified, not closed at the probe gate.
  Recovery serves18 exact Web assets after fresh manager1150/WAR. Actual HLS
  exit78 is traced to disabled MIM; normal plugin UI enables MIM/GPU Decode/
  Live-Growing GPU Decode and launcher runs.214 Non-Pro settings/power restore.
  Retry120301Z aborts before playback on host loss. User reports reboots;
  three small dumps prove two hypervisor0x20001/32/1 and watchdog0x1CA in the
  AMD/Hyper-V idle path. User-approved cloned AC idle-disabled power plan is
  active120929Z, explicitly made persistent125722Z with original Balanced/DC/
  rollback retained. Bounded idle and subsequent Web/Non-Pro GPU observation
  show no new crash, not a root-cause fix. Actual manager1320/MIM0.4.29 corrects
  WSL Auto detection; Non-Pro Media3 HLS/Push startup/seeks/CC and HDMI pass
  their baseline scope, preferences/power restored. Other rates/delivery/
  delegates/VAAPI/live gates remain open. No NIC/BIOS/Core change or reboot
  command is made by this retry. See HANDOFF for exact rollback and evidence.

  Completion2026-12-06: available Windows226 qualification is complete to the
  recorded scope, with unsupported/failed capabilities and host unknowns
  explicit. Earlier pending statements above are retained historical context,
  not remaining gates. [Final result](artifacts/results/STOCK-011/RESULT.md); exact compact evidence and
  retirement references are recorded there. No publication or Pro update.

- [x] **STOCK-011-PWR - Persist the approved Windows226 CPU-idle workaround.**
  User2026-12-06 explicitly requests permanent retention after the reversible
  trial.125722Z readback confirms active cloned plan
  f4f7ab14-6e6b-47d9-b8f5-226011000001, AC idle disabled, unchanged DC and original
  Balanced plan. It persists across boot without an enforcement task or reboot.
  Rollback remains `powercfg.exe /setactive 381b4222-f694-41f0-9685-ff5bb260df2e`.
  Host-only power/heat tradeoff; not a proven crash root cause or Docker/Linux/
  Unraid requirement. Evidence active/STOCK-011/20261206T125719Z-cpu-idle-persistent.json
  and CRASH_INVESTIGATION.md. Parent STOCK-011 matrix remains open.

- [x] **STOCK-010 - Commission stock Windows226 / RTX2060.** Completed2026-12-06.
  Official SageTV9.2.18/Java11, normal-manager plugins/XMLTV107 logos/guide,
  pcuser SYSTEM A:/M:/V: and desktop/recording-folder access; selectable actual
  native GPU/filter, Non-Pro and Chromium/WebKit transports/control/growing/
  adaptation/timing gates pass. Tuner3 returned; original175/232 ownership and
  Linux SSD unchanged. Final storage repeat plus new MIM-WIN-002/FFMPEG-WIN-002/
  Android036/Web160 prove optional Windows in-place H264 NVENC and stock Push.
  Protected stock36/original fallback/engines/INI,214 preferences/site/power and
  zero clients/recordings/jobs verified. Results/STOCK-010 and MIM002 FINAL_STATE
  retain exact scope and unproven observations. No further boot test/publication.

- [x] **STOCK-009 - NVIDIA selectable deinterlacing/filter qualification.**
  Scoped2026-12-05: enumerate actual Android/Web choices, verify requested/
  actual filters/encoders, output/combing/controls and supported refusals using
  canonical interlaced/progressive fixtures and stock APIs.54 browser starts/
  seeks,24 H264/HEVC and36 Web pixel cases, Android responsive9/27 seeks,
  legacy3/9, updated Push/classic and local/IJK choices pass to exact documented
  boundaries. MIM0.4.24 corrects consumed legacy filtering; manager225034317
  preserves stock20/engines/INI/Java, actual growing active-file output passes.
  Client1242 affected GSY Field repeats pass actual234–236-original-field HDMI;
  earlier degraded/native-allocation evidence retains its limitations.
  Combined Intel/NVIDIA columns label clock/build boundaries and real outliers.
  Final225stock20/232stockJar/both-idle/encoder-free/prefs/power/tuner audit passes.
  Results: artifacts/results/STOCK-009/RESULT.md and FINAL_RESTORATION.json.
  No every-vendor/device/source, Windows/iPhone/Pro175 or publication claim.

- [x] **STOCK-008 — RTX2060/upstream Java11 GPU commissioning (2026-12-04/05).**
  User-authorized225-only replacement uses source05ee6f6/indexde7ea00b and
  signed620.73.04, preserving stock20, appdata and read-only production library.
  Old owned rollback/image retired after guarded stability. Normal-manager
  MIM0.4.23/Web221823 fix bounded NVENC probe/primary-clock/loopback defects.
  Eight new-image runtime, actual H264/HEVC/provider, Non-Pro Media3/legacy/HDMI,
  both host browsers recorded/live deliveries, seeks/CC/audio/source/EOF and real
  constrained adaptation/recovery/fallback pass. Sole borrowed tuner3 removed
  through stock setup;225 providers0, physical3 released, original175/232 source
  assignments unchanged. Preferences/power/final idle/stock/engine/service audits
  pass. No Pro,175/232 mutation, NVENC in-place, AMD/P400/Windows/iPhone claim or
  publication. See artifacts/results/STOCK-008/RESULT.md, compact inventory and
  restoration evidence; raw completed artifacts retired recoverably.

- [x] **STOCK-007 - Ubuntu225 GPU driver preinstallation (2026-12-03).**
  Ubuntu proprietary580-server/580.196.07 headless + NVENC/NVDEC, signed
  precompiled7.0.0-44 modules and generic module metapackage installed; AMD
  Mesa26.2.4/firmware and Toolkit1.20.2 retained. Package audit/integrity,
  module ABI/signature, actual225 three Compose profiles/storage guards,
  protected20 and Web/MCP/provider/service/SMB health pass. No reboot/service
  interruption/Core change. New GPUs absent, exact vx2100 model unconfirmed;
  real vendor qualification remains above, not PASS. See
  artifacts/results/STOCK-007/RESULT.md for validation and harness limitations.

- [x] **STOCK-006 - Commission Ubuntu GPU test host `.225` (2026-12-03).**
  Docker/Compose, stock9.2.17 pinned image, eight normal-manager add-ons and
  dependencies, isolated appdata, `.175` SMB recordings/guide, dedicated new
  recording writes and AMD/NVIDIA preparation complete. Five new contracts,
  scoped suite39pass/2skip, Non-Pro actual Push/seek/picture, both host browser
  HLS decode, Auto software fallback and real host reboot/mount/discovery/
  stock20/service/idle gates pass. Settings/power restored; no175/232 mutation,
  Core replacement or publication. Hardware cards, dedicated live tuner/guide
  activation and optional metadata credentials remain explicit later scope.
  See artifacts/results/STOCK-006/RESULT.md and FINAL_INVENTORY.json.

- [x] **DIAG-ENV-001 — Reversible Web WP14-006 commissioning support.** Parent:
  Remaining stock parity / Web WP14-006. Guarded helper explicit --unset-env
  restores an originally absent JAVAOPTS; rejects invalid/overlapping keys.
  All10 helper tests PASS. Actual2026-11-19 configure054813/restore055822
  preserve same image622ccd8d1f3e, expected232IP, exact original environment,
  stock20 and independent activity guards. Health/stability passes; helper
  retires exact stopped rollback only. No Core/native/add-on seed/175 change.
  Owning Web artifacts/results/WP14-006/RESULT.md records19real destination
  gates/default-off/browser export; private original settings stay server-side.


- [x] **STOCK-004 remaining Linux capability audit (2026-11-10; VCE-015/016/017).**
  Same official stock232/Ubuntu26 container; manager Extension0.1.22/MCP0.1.14,
  unchanged FFmpeg0.1.17/MIM0.4.12/Core. Public CC relay/client fixes, preview
  startup and presented-NAV metadata custody pass affected Non-Pro gates.
  Exact136prefs/hooks/options/power restored, final0activity/protected hashes/
  no child. Functional inventory and compact Extension results document stock/
  replacement/unqualified boundaries. Windows deferred; no image mutation or
  native application payload. Original175/Pro TS field confirmation separate.

- [x] **STOCK-004 extended Linux gate (2026-11-10; VCE-014).**
  Actual manager Extension0.1.17/FFmpeg0.1.17/MCP0.1.11, unchanged stock232/
  MIM0.4.12 and Non-Pro client13 pass the extended PAL/sparse-SPU/real-angle/
  directional-scan set plus affected fallbacks/preview/ordinary Push. All
  settings/power restored, final0activity/protected hashes/no child. Compact
  Extension results/VCE-014/RESULT.md records limits; Windows DEFERRED.

- [x] **STOCK-004 Linux migration qualification (2026-11-10; VCE-003).**
  Official stock232 protected files unchanged; actual manager loads Extension
  0.1.10, FFmpeg0.1.13 and MCP0.1.10, engines0.4.12. Non-Pro25/client07 Native/
  Copy/Transcode, menus/subtitles/controls/reload, Standard Disable/real child
  failure/no-ack old client Native fallback and preview/end transitions pass
  to compact Extension results/VCE-003/stock-migration-qualification.md scope.
  Original hook/options/136prefs/power restored; final0recordings/UIs/clients,
  stock manifest/no DVD child PASS. Windows DEFERRED; PAL/angles/sparse-SPU/
  exact scan cadence unqualified, not false passes. No publication/Core change.

- [x] **STOCK-005 - Explicit .232 stock deployment and plugin installation
  (2026-11-09).** Official stock9.2.17/Ubuntu26/Java11 with separate appdata,
  original Vibe appdata preserved, GPU/media/IP/template retained. All reviewed
  add-ons installed by the real manager, never JAR/binary seeds or fabricated
  state. Current Standard FFmpeg0.1.8/MIM0.4.12 and unchanged-content STVI0.1.7,
  MCP0.1.6, Extension0.1.0, TMDB0.2.1, Web3.2.30, development XMLTV3.6/SageMC0.1.
  Core/native/original FFmpeg hashes unchanged. Container-only original-loader
  preload fixes PNG collision; production net-tools supplies stock ifconfig.
  Guarded replacement22:20:21UTC, two fresh independent idle checks, health/IP/
  hashes/45s stability, automatic old rollback/unreferenced image cleanup.
  Four ordinary Push backends, Direct Copy/transcode, classic Fixed fallback,
  native DVD with and without selected hook, readable CEA/Teletext/DVB pass to
  the recorded scope. MIM-MAP-001/STOCK-MAP-001 and STOCK-CEA-001 fix actual
  mapping/UDP-loss faults without Core replacement. CEA2s/500ms HDMI plus0 drops
  across161117 datagrams; FF/REW callback recovery and pause pass. Both MCP and
  Extension Standard disabled: normal stock STV Watch/Resume, actual Pull safe
  fallback and physical controls remain playable; both plugins restored.
  Final image Push222205880838 and Direct/DVB222353397000 pass, independent
  HDMI reads bitmap text. All136 Non-Pro preferences and automated power lease
  restored; original stock STV retained;0 recordings/UIs/clients at closure.
  Report artifacts/results/STOCK-005/RESULT.md and compact inventory. No175/
  Pro change, public publication, all-vendor or complete private DVD parity claim.

- [x] **STOCK-003 - Stock runtime qualification (2026-11-09).** Complete the
  original non-root/service/discovery/hash/no-injected-addons/restart/lifecycle
  gates with actual manager and affected Non-Pro playback evidence from
  STOCK-005. Reviewed custom catalog resolves stale public availability without
  seed extraction or TLS bypass. Intel VAAPI/QSV full synthetic decode/filter/
  encode each preserve12 GA94 records. Real Direct uses its recorded source-safe
  software-decode policy and hardware encode, not a blanket full-GPU claim.
  No NVIDIA/AMD hardware supplied; broader vendor task remains unchecked.
  Public-manager availability, XMLTV live feed commissioning and complete
  MIM-owned DVD provider remain separately scoped, not fabricated passes.


- [x] **STOCK-005 Unraid orphan-image cleanup (2026-11-09).** User requested
  low-space cleanup. Seven guard tests pass; dry-run and fresh reference checks
  remove only unused Vibe debug dbe82967 and positively labelled dangling
  223bb77e. No force/global prune/container/volume/cache removal. All17 container
  identities/states preserved, active232 unchanged/healthy. Docker usage85% to
  83%, about700MiB recovered after asynchronous layer deletion; OpenDCT's13.7GB
  writable layer is unrelated and untouched. Compact record:
  artifacts/results/STOCK-005/UNRAID_IMAGE_CLEANUP.json.

- [x] **STOCK-005 manager/restart/GPU subgates (2026-11-09).** All eight entries
  plus manager-resolved dependencies installed, not copied/seeded. Published
  TMDB descriptor fixes a local-repack/public-ZIP checksum mismatch; reviewed
  catalog compare-and-swap precedes remote writes (four new tests). Actual MCP,
  Web, FFmpeg STVI, TMDB and XMLTV configuration works on stock Core. VAAPI and
  QSV synthetic pipelines preserve12 original GA94 records each. Playback and
  absence-fallback qualification remain separate from installation evidence.

- [x] **STOCK-005 revised deployment/rendering subgate (2026-11-09).**
  User permanently authorizes232 restarts including missing-MCP bootstrap;
  unavailable activity remains UNKNOWN, not fabricated idle proof. Guarded
  replacement deploys stock image59a9c7f7 (portable config7a50ea9a), verifies
  IP/health/protected hashes and retires only its stopped prior rollback/image.
  Non-Pro25 completes stock setup and renders plugin manager without PNG abort.
  No TV sources/automatic recordings configured; no175 mutation. Plugin and
  GPU/playback gates remain open; no full Core/DVD parity claim.

- [x] **STOCK-005 container-only PNG candidate subgate (2026-11-09).** Reuse
  the recorded embedded-PNG/system-PNG finding without copying Vibe's rebuilt
  native library. Original-loader preload passes negative/positive regression
  and isolated real Non-Pro STV rendering,19 units and affected runtime restart/
  discovery/hash/plugin-hook refusal gates. Exported candidate7095108b; actual
  `.232` application and manager/plugin/GPU/playback gates remain OPEN. See
  artifacts/results/STOCK-005/RESULT.md.136 device preferences restored; owned
  isolated UI servers/seed-only volumes retired after testing.
- [x] **STOCK-005 Unraid template persistence subgate (2026-11-09).** Exact
  test-container template retains stock image/new appdata/privilegedfalse;
  preserve IP/media/GPU, remove obsolete image-installed add-on controls,
  private original backup. No restart or change to production175 templates.

- [x] **STOCK-005 Windows image cleanup subgate (2026-11-09).** Per explicit
  user request, inspected all references/ownership and removed only unused
  legacy runtime tags u26-gpu-j11/ac844ebf and u26-gpu-j11-debug/f9b4f517.
  Stock production/debug, active unified build/dev, Ubuntu/BuildKit and all
  unrelated images preserved. No prune/force, live-server or volume removal.
  These old images can be rebuilt from the explicit legacy source lane.

- [x] **STOCK-001 - Stock-by-default modern runtime (2026-11-09).** Official
  Linux9.2.17 archive4b5494ed/JARd76ded98 verified; original native inventory
  unchanged on Ubuntu26/Java11. Production/debug stock tags built separately;
  no add-on seeds, EPG policy or modified-Core prerequisite. Startup refuses a
  mismatched Core rather than overwriting it. Runtime details in STOCK-003
  result. No live server migration, publication or complete DVD parity claim.
- [x] **STOCK-002 - Plugin-manager-only image policy (2026-11-09).** Remove
  default application seeding from stock lane; manager owns add-on lifecycle.
  Marker/image-label guards reject both legacy install and rollback before
  mutation; default component packaging refuses.15 Linux unit/source tests,
  3 controller tests and twelve-repository workflow contract pass. Documented
  exact catalog gap and administrator CA option. Actual application-manager
  installation remains an unchecked STOCK-003 gate, not inferred from hooks.

- [x] **PLUGIN-RENAME-001 (2026-10-21):** XMLTV source paths use canonical
  Xmltv-Plugin casing; FFmpeg documentation links use FFmpeg-Plugin. Six host
  source/helper tests pass; runtime JAR/plugin IDs, images and settings unchanged.
  No server restart or hardware retest required for source-path metadata.

- [x] **XMLTV-PLUGIN-002 source dependency (2026-10-18).** Update five
  default sibling source/output paths for build/stage/update/runtime checks
  to opensagetv-vibe-xmltv-Plugin. Established JAR/component/image labels and
  runtime bootstrap stay unchanged; syntax/source-path contracts pass. No
  image rebuild/replacement, appdata mutation or physical runtime claim.

- 2026-10-08 pre-commit source-sync review: workflow policy only, no runtime
  image replacement or server restart. Four guarded-cleanup unit contracts and
  common workflow checks pass; existing hardware/runtime tasks remain open.
  Completed items are ledger-only; workspace execution order reviewed305.
