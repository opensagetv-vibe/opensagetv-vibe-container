# Container handoff

## Current state: WSL investigation ON HOLD,2026-12-09

User explicitly pauses STOCK-016/017 in favor of repository/release preparation.
Do not continue host/WSL experiments, installers, GPU loads or recovery loops.
No remote command was issued to pause: this records the existing inactive state.
Last observed boot150637.500Z: keeper Vibe226-SageTV-WSL Disabled, no vmmemWSL,
native SageTV Stopped/Disabled, original mirrored-only .wslconfig, no pending
reboot. Its original enabled keeper/deployment restoration remains outstanding;
do not silently restore/start WSL during the hold. The interrupted DISM receipt
remains INSTALLING, not successful; reconcile actual packages before any resume.
The new private kernel header confirms0x20001/32/1 during the OS-only boot;
full analysis and cause remain open. Preserve unique evidence and rollback.
Optional previews are blocked with backup/rollback; user confirms the preview
is no longer downloading. Security updates are not blocked. No individual KB
hide/abort or service restart is claimed. Tested client/plugin releases can be
prepared separately; exclude the inactive Mesa candidate from production claims.
No commit/push/tag/release was performed for this readiness review.

## STOCK-016 — active Windows172 D3D12 VAAPI,2026-12-09

Continued follow-up1335Z: one AUTHORIZED graceful Windows restart was submitted
after independently idle MCP/MIM, exact original container and protected20
checks. This activates diagnostic automatic-kernel capture, NOT a host repair.
Actual new boot133659.500Z;133943Z verifies PCUSER console, Automatic sshd,
original113/same container/stock20 and zero owners. Capture7/private first-file
configuration survived boot, but successful dump writing is not yet proven.
No Hyper-V/security/scheduler/CPU setting, OS update or GPU load was changed.

At1341Z the subsequent WSL cache-reclaim trial lost SSH while stopping the
dedicated VM. DO NOT replay: remote STOCK-016/reclaim-trial.json was prepared
with exact original/trial text and Vibe226-STOCK016-ReclaimRollback (startup
plus90-minute expiry). Config write/start is AFTER termination in the staged
script, so whether it reached that step is UNKNOWN. A crash is NOT confirmed
without boot/events/dump. Startup rollback restores original text only; a
running VM may still need guarded reload before baseline can be called restored.
The original config is mirrored-only; supported trial adds only experimental
autoMemoryReclaim=disabled. Obsolete pageReporting=false was NOT used: current
WSL3.0.5 source no longer exposes it, and cache reclamation is not synonymous
with all Hyper-V cold-page hints. No claimed culprit or tested mitigation.

At134338Z known-host SSH/MCP/Web/ping all time out; known previous172/176/226
and Linux225 SSH are unavailable. One wake-only packet attempt targeted the
enrolled USB/onboard NICs; no second restart, power cycle or magic fix. User
was asked for the local screen. Next: restore reachability, READ exact receipt/
rollback/current .wslconfig and new private KernelDump/MEMORY.DMP/minidumps;
inspect activity, reconcile the uncertain trial, retire only owned rollback
task/helper after genuine restoration, and preserve stock/settings. The staged
owned script remaining after disconnect is exactly
C:/ProgramData/OpenSageTVVibe/commissioning/STOCK-011/command-ed689893577240fd9e0bb8f3af76423d.ps1.
Use root artifacts/temp/windows172-teardown-observe.py READ-ONLY after TCP22
returns; never rerun windows172-reclaim-trial.py or activation restart.
User1351Z confirms the machine remains powered on at the locked screen with
no keyboard/mouse response and no ping/remote access. Treat this as a local
input/network hang, not a confirmed new bugcheck. USB HID and USB Ethernet may
share a controller path; full-kernel versus USB-subsystem hang remains unproven.
User was advised to try Ctrl+Alt+Delete once, then a physical power-button
shutdown/restart only if still unresponsive. No remote reset was sent. Forced
power-off may produce no new dump; preserve that limitation rather than infer
absence of a kernel fault. Recover exact trial/rollback state before more tests.
User identifies TP-Link plug192.168.10.95 as test-PC power recovery, then limits
its use to failed Windows crash/watchdog reboot recovery. Do NOT treat a missed
ping, normal restart delay or unknown outage alone as authority to cut power.
Read-only135521Z query verifies HS105(US), alias Lab Cpu, MAC AC:84:C6:EE:58:D6,
firmware1.5.6/191114, relay ON. No relay/power command was sent. Identity receipt:
20261209T135521Z-878968700-plug-readonly-identity.json. The root-temp identify
helper contains only get_sysinfo, no relay controls. Keep this fallback distinct
from routine standing Windows/container restart permission; never loop resets.
User1357Z clarification ("why did you not power cycle") authorizes recovery of
this prolonged physically confirmed hard hang after automatic recovery failed.
One exact-identity guarded relay OFF135815Z, five seconds, ON recovery was
submitted with an exclusive incident journal; NEVER rerun OFF. Inspect
artifacts/active/STOCK-016/windows172-20261209T1341-hard-hang-power-recovery.jsonl
for actual acknowledgements/final ON readback. No new bugcheck is assumed.
Actual OFF135815Z/ON135820Z were both acknowledged/read back; power recovery
worked per user, slow Windows boot recovered135906.500Z. No further cycle.
User clarifies ONE attempt PER DISTINCT HANG; never repeat OFF for the same
incident or treat the ensuing slow boot as another hang.140051Z observation
finds original mirrored-only .wslconfig intact, PCUSER/keeper/idle MCP healthy,
no new minidump or private kernel dump, rollback task absent. Trial receipt is
312 NUL bytes (SHA6287e17fe5efcb191aec8a2578e685d0a1040a0ab53bd1f02c7f49cc6c8fced7)
and rollback-result absent. Preserve this failed/unflushed receipt as evidence;
do not parse it as a successful trial or replay. Proposed memory setting did
not reach persistent .wslconfig. No new crash-dump attribution is possible.
140346Z normal113/same container/stock20/NVENC/zero owners and original WSL
settings verify. Prior Linux journal shows SageTV stopped074058 local, Docker
shutdown complete074101 immediately before the hang. This is lifecycle
correlation, not a proven driver/CPU cause. Older shutdown fixes are already
included in current WSL3.0.5; do not present reinstalling that release as a fix.

Current follow-up: Windows kernel26300.9457/SSU9441 remains behind the supported
security servicing chain; previous online scan offered only that old CU. A
guarded1406Z GRACEFUL Windows restart (not a new crash) temporarily DISABLED
the exact Vibe226-SageTV-WSL keeper trigger WITHOUT stopping its running task/
forcing guest termination. SageTV was stopped under idle MCP/MIM first.
Durable remote STOCK-016/servicing-isolation.json backs up original enabled
state and requires restoration after maintenance. Boot140721.500Z/readback
140835Z verifies keeperDisabled, no vmmemWSL, native SageTVStopped/Disabled,
PCUSER/SSH, original mirrored-only .wslconfig and >12GiB available RAM. Do NOT
invoke WSL helpers during OS servicing: they would start the VM. No second
power cycle; no Core/FFmpeg/driver/security/scheduler changes.

Official Microsoft Catalog KB5127648 x64/26H2 plus its listed KB5043080 checkpoint
are being staged under remote STOCK-016/WindowsServicing, SHA256-pinned and
rate-limited8MiB/s. Staging is NOT installation or a crash-fix claim. Inspect
stage-october.json and exact partial paths on failure; never silently replay
downloads/installers. Do not install December directly while its documented
servicing prerequisites are absent. Only supported applicability/normal servicing,
no force/bypass. Original keeper must be re-enabled and normal113/stock20/
activity requalified after maintenance; current temporary isolation is deliberate.

User's suggested hypervisor/Memory Integrity/VBS disable sequence was checked
read-only141522Z, NOT applied: BCD Auto, VBS status2, configured/running security
services[0]/[0], explicit HVCI/policy values absent. HVCI is not reported running;
do not mistake that for VBS off. Hypervisor Off prevents required WSL2 startup.
Any separate VBS experiment must not be mixed with the current OS-servicing
attempt. Receipt20261209T141522Z-372741100-vbs-hvci-readonly.json.

142034Z both catalog packages hashed correctly. First WUSA submission stopped
at old checkpoint KB5043080 with0x80240017 NOT_APPLICABLE; target was NOT run.
142309Z Get-WindowsPackage/CBS confirms26100.9457 installed and1742 superseded,
no pending reboot/installers. Original failed receipt is preserved unchanged.
An explicit target-only first submission is now running with independent
install-october-target.json, normal WUSA/no force/no auto reboot. Do not replay
either transaction on timeout. The target may also reject applicability; inspect
actual state and restore the temporary keeper after maintenance either way.

Target WUSA failed with exit5/access denied142726Z. Independent Setup event3
confirms0x80070005, installed9457/SSU9441 unchanged, no pending reboot or
running installer. This is a remote installation-method failure, not a host
crash or proven package defect.142927Z a single bounded local SYSTEM task
Vibe226-STOCK016-OctCU submitted Microsoft's normal DISM /Online /Add-Package
target-MSU method, with both checkpoints in the folder, /NoRestart, exact
rehash and exclusive install-october-dism.json. Do not replay it; inspect task,
receipt and exact DISM logs. Windows remains deliberately WSL-isolated.

User now requests cancellation of optional preview KB5132057/26300.10075.
This is NOT the manually submitted October security KB5127648. Read-only
144504Z CBS shows WindowsUpdate SoftwareDistribution metadata for10075;
normal installer1604 still targets only5127648. No global servicing kill or
restart. Exact-KB local-cache hide query completed144624Z with NO match and
no mutation, so cancellation is NOT confirmed. A separate expanded cached
metadata query (including superseded/deployment actions) is submitted with its
own receipt; never relabel hidden future offer as cancellation of an active
install. User was asked for GUI Downloading/Installing/Pending-restart status.
Do NOT reboot while preview state/cancellation is unresolved; restore helper
now rejects that case. Preserve current servicing and inspect actual package
state first. Normal keeper restoration remains required after safe maintenance.

144926Z SSH banner/session failed; TCP22/8080/8270 then timed out. User confirms
the preview GUI said Downloading, then Windows stopped responding and rebooted.
NO agent restart/power command was sent after1406Z isolation. Do not assume a
crash or update restart without boot/events/dump proof, and do not power-cycle
normal recovery. Current isolation keeper was still disabled/no vmmem at last
observation; preserve that fact when comparing this incident to WSL-active ones.
Next read-only recovery: exact DISM/preview receipts, boot/System events/dumps,
actual packages and keeper state. No installer/cancellation task replay.
User subsequently observes one brief ping, black display and another restart.
Repeated update restarts versus bugcheck/boot loop remain unclassified. No
additional agent restart or plug action. Active automatic recovery is NOT
authority to repeat power resets; wait and inspect new boot/events if reachable.
User was asked what appears immediately before each restart.
User reports update progress, then recovered Windows.145522Z boot145416.500Z
shows unclean shutdown41/6008, original26300.9457/no pending reboot, keeper
Disabled/no vmmem/nativeDisabled. DISM receipt remains INSTALLING but worker is
gone: interrupted transaction, never replay or call completed. New private
kernel dump2090235369 bytes has valid64-bit header0x20001/32/1, UTC144912.595Z,
uptime2513.035s. Thus this failure occurred during the known OS-only boot with
no running WSL VM; this rules out a required running guest/container, not the
Windows hypervisor, and identifies no offending driver/CPU yet. Header-only
receipt20261209T145859Z-255084900-new-kernel-header.json; full analysis pending.

Preview5132057 remains displayed by GUI but is not returned by default or
superseded/deployment-action WUA searches; normal API offers December security
5135566 instead. No failed query is a cancellation pass. Another unsolicited
reboot led to boot150637.500Z, no agent reset. User explicitly selects "Block
optional previews; keep security updates".150719Z installed ADMX verified,
SetAllowOptionalContent=0 AND AllowOptionalContent=0 written/flushed with exact
original absent-value backup/rollback; security policy untouched. All13 DO
entries are Caching with0 HTTP connections and unchanged byte counts, not
active Downloading.150958Z local SYSTEM verification finds wuauserv already
Stopped/Manual, preserves that state/startup, no service restart/cache deletion
or Windows reboot. Optional policy is applied, but GUI transfer cancellation
not yet confirmed; user asked to reopen Settings. Do not claim KB individually
hidden (it was not exposed), resume installers, or reboot to apply a preview.
User now confirms "Preview no longer downloading" after reopening Settings.
Selected optional-preview block is qualified; security policy unchanged.
The earlier service-refresh label is not stop/start proof: wuauserv was already
Stopped and the helper preserved it without restarting. Parent host stability
and interrupted installer remain OPEN; do not replay or infer CU success.

SFC /verifyonly ran1327–133333Z, but a post-command PowerShell NUL-string
conversion error lost its final stdout/exit. SFC was NOT replayed. Separate
SFTP CBS capture records final verification batches and a OneDriveSetup.exe
"Repairing file ... from store" line; do not call this clean, no-change or a
kernel-crash fix. WUA history COM recovery timed out; no install was replayed.
One later read-only postboot helper also overran; only exact owned PID7356,
creation/decoded command verified, was stopped. This is a diagnostic harness
failure, not another Windows bugcheck. Small scalar-only readback then passed.
See latest STOCK-016 RESULT.md follow-up and active receipts for exact scope.

Follow-up123903Z core-parking trial FAILED: CPMINCORES10 to100 was actually
applied on a separate clone and all logical CPUs reported unparked. Targeted
H.264 decode/scale, MPEG-2/deinterlace/encode and HEVC reference tests passed,
but host bugchecked again124900Z (uptime1:00:27.640). New dump
windows172-120926-11265-01.dmp SHA20169ec191d6b8a820b88fc459d97e5ea4c2cc0ca68e1595830987b9f5b01420
is0x20001/32/1: CPU failed to respond to IPI, svchost.exe memory-protection/
TLB-flush path HvlFlushRangeListTb. This is not an established culprit or Mesa
attribution. No reboot command was sent. Candidate deployment was blocked by
the activity/API connection before any lifecycle mutation. The normal113 image
remained selected throughout. Startup rollback restored the original power plan;
125549Z final checks verify stock20/idle/NVENC/one healthy ordinary container,
temporary helper831f316a removed, rollback task and duplicate trial plan removed.
User reports BIOS C6 and Turbo/Core Performance Boost are already disabled.
No further power-plan, BCD/scheduler, BIOS or speculative driver changes.

Read-only Windows Update scan succeeded but offered only already installed
KB5129195/26300.9457, not a current remediation; no update was installed/replayed
and no Windows Update policy/cache reset. WSL3.0.5/6.18.58.1 is already the
current packaged stable release. The older AMD time-MSR regression was fixed
in6.18.33.2, so do not label it this failure without evidence. Existing512MB
C:\Windows\MEMORY.DMP has older0x3B. Paced copy is complete,512959382 bytes,
SHAcd73fd684e842f681a98f3d7ce4b7bc51d31067ff1c3071fc7edc5c8653eaab7.
Matching-symbol kernel analysis shows2026-12-06T022220.605Z, uptime12.454s,
AnyHypervisorPresent0 and invalid-pointer access in ExFreePoolWithTag through
SepTokenDeleteMethod/PsImpersonateClient in svchost. This confirms a pre-Hyper-V
host fault but not its writer/cause or relationship to later0x20001. The older
kernel dump reports96% completion; the needed pool page cannot be read, so
do not diagnose double-free, RAM or Realtek from that absence. Realtek is on
another processor's normal network-send stack, NOT established as the culprit.
Only owned local cdb pool-validation process34052 was stopped after its extension
failed to finish on unavailable data. Separate driver inventory and the valid
fault context are retained; no Windows process/device was stopped for it.
125958Z prepared automatic kernel dump7 for a future NATURAL failure in private
ProgramData STOCK-016/KernelDump/MEMORY.DMP, keep first/Overwrite0, system-managed
pagefile and unchanged AutoReboot1. Original dump/settings and exact rollback
are retained; subsequent boot may be needed, no forced crash/reboot. Capture is
diagnostic preparation, NOT a fix or proof of effective capture in this boot.

STOCK-018 requested pcuser console autologon/sshd setup is complete. Official
Microsoft-signed Autologon3.10 stored the credential as an LSA secret; presence
was checked without converting/printing it, no plaintext Winlogon password.
Natural reboot124949Z showed PCUSER console/Explorer session1 and running
Automatic LocalSystem sshd, both listeners owned by its service PID4504 and
fresh authenticated SSH. See artifacts/results/STOCK-018/RESULT.md.

User correctly challenges FX-only attribution because Intel185 also rebooted.
No CPU/vendor cause is established. Existing185 Nov24 dump independently names
0x13A/PMas/portmaster-kext_v1-1-2.sys; Dec7 observed outages have unchanged boot
and documented sleep/hibernate after a planned maintenance restart. These do
not establish the same cause as172.185 is currently unreachable; no new185
state or zero activity is inferred. Compare actual signatures, not "reboot" as
a diagnosis; preserve the user's instruction to leave Portmaster unchanged.

STOCK-016/017 remain OPEN: implemented driver/prototype gates pass, but repeated
Windows host failures prevent complete browser/presentation/stability acceptance.
See artifacts/results/STOCK-016/RESULT.md and STOCK-017/RESULT.md for scope,
exact revisions, diagnoses and unqualified paths. Do not turn partial passes
into full certification or automatically repeat the interrupted GPU workload.

Actual RTX2060/610.88 and stock9.2.17 protected20 were verified. Clean exp02
image60e901ded2e4/driver03ebe8ed92a8 includes all five zero-fuzz source patches;
packaging now aborts a rejected hunk. All28 affected WSL/source/CPU tests pass.
Installed GPU-check has12 supported VAAPI pipeline passes and AV1 encode
UNSUPPORTED. HEVC inter-frame strict decode/pixels, deinterlace cadence/pixels,
default-off MPEG-2 progressive/TFF/BFF/1080i and combined GPU processing pass.
Actual normal-plugin MPEG-2/filter/encode/caption tests and Non-Pro1259 HLS/
Transcoded Push HDMI/caption/ordered90s seek pass;215 preferences/power restore.

Headless browser decoded/caption/seek component rows pass, but initial page
screenshots were covered by first-run STV setup. The test identity's normal
wizard was completed through stock MCP commands without adding a tuner; the
follow-up showed preview/prompt UI and its seek was interrupted by the host.
Do not claim the final ordinary visible browser batch fully qualified.
The settings bitrate test measured NVENC6010→1997→2503kbps, NOT VAAPI.
Actual VAAPI runtime revision is0 for this profile. A separate external VAAPI
experiment is prepared but not run; no new in-place capability was advertised.

Earlier host crashes:120926-13468-01.dmp and120926-10984-01.dmp are0x20001_32_1,
with WinHvpVpDispatchLoop or System/NMI/KiIdleLoop and an IPI response timeout.
120926-10984-02.dmp is0x1CA SYNTHETIC_WATCHDOG_TIMEOUT: System/NMI/KiIdleLoop,
system stopped processing timer ticks. Three symbol-resolved minidumps and
minimum interrupted-run evidence stay active. They do NOT establish a Mesa or
NVIDIA root cause. Do not claim the host repaired by rerun or vCPU limits.

Baseline rollback is verified: original113 imageb23540e8e308, original three-key
Compose selection and NVENC, stock20, zero recordings/clients. The ineffective
four-vCPU trial is reverted to the exact mirrored-only .wslconfig; actual nproc8,
healthy server and stock20 verify in120007Z-vcpu-restore-resumed. Permanent
CPU-idle power plan remains unchanged. The three owned helper containers and
superseded exp01/build-stage images are removed. One ordinary server container
remains; exp02 image is retained solely as the inactive open-qualification input.
Final120400Z preservation verifies healthy original113/runc/UUID, NVENC, stock20,
original mirrored-only settings/nproc8, idle MCP and native service stopped/
disabled. Owned awake task is unregistered120358Z; permanent CPU-idle plan and
WSL keeper remain unchanged.38 obsolete staging paths are hash-verified under
root deleteme; RETIREMENT.json retains exact recoverable paths. Current source
archive/controllers and minimum open failure evidence remain active.
No175/232/Pro/publication or
Core/stock-FFmpeg replacement. Missing Intel/AMD and field-coded MPEG-2 sources
are unqualified, not inferred from this RTX2060 result.

## STOCK-015 — scoped complete2026-12-09

Scoped complete2026-12-09: native Windows172 first, then dedicated NVIDIA
WSL113; supported Non-Pro1259/Chromium/WebKit recorded/growing/source/audio/
caption/seek/pause and same-process packet-rate gates pass. Final native37/
Linux20 stock, current215 preferences, settings, exact tuner and exclusive WSL
ownership verify. Old unused image and finite awake lease retired; permanent
plan/WSL keeper preserved. D3D12/VAAPI failures and unexplained host/browser
observations remain non-PASS. No Core/Pro175/232/publication change.

Normal-manager42/provider41/MIM40/current Web were loaded through required
separate manager restarts; no accepted job replay. Retained9.2.17 enrollment,
not baked9.2.18 defaults, owns Linux protected hashes. Hardware profile uses
public CAS after installation. Actual NVDEC/filter/NVENC/CC and selected audio
are verified separately from encoder rate-control acknowledgements.
Native5988/1988/2499kbps and WSL growing5985/2014/5966kbps retain encoder PID/
start identity, continuous clocks and clean decode. All four Non-Pro and six
browser growing rows cross prior write heads with correct source/preroll.

The180s mirrored-port guard/240s service allowance passes the final idle
native-to-WSL handoff with zero automatic retries. Native SageTV stays Stopped/
Disabled; one healthy review004-gpucheck113 NVIDIA container remains. Permanent
CPU-idle workaround and authenticated SSH are unchanged. Tuner3 is restored;
owned disposable recording82214 is stopped/deleted through public APIs.

Source-frame A/V reference, explicit fresh-start clock, adaptive-test setup
and exact public-UI control binding corrections are test-oracle/tooling changes,
not new player fixes. Docker uses runc plus an exact NVIDIA DeviceRequest;
the runtime name alone is not the GPU-allocation oracle. Earlier host/discovery/
controller failures retain minimum evidence; successful independent rows are
not proof of their repair. GPU-check
CUDA14PASS/1UNSUPPORTED and D3D12 VAAPI6PASS/4FAIL/3UNSUPPORTED remain separate.
No physical iPhone or other-card/platform qualification is inferred.

See artifacts/results/STOCK-015/RESULT.md; parent STOCK-015 retains exact builds,
QUALIFICATION.json, UNRESOLVED_OBSERVATIONS.json and recoverable RETIREMENT.json.
Android FRAME_TIMINGS.json and workspace PLAYBACK_TIMINGS.md preserve distinct
timing boundaries. No new APK/application code or publication in this batch.

## STOCK-013 native Linux RX5500 — scoped complete2026-12-08

Native225/RX5500 renderD129, image1df81b0c/AMD runc, stock9.2.17 retained.
Checker11312PASS/1UNSUPPORTED; exact output/pixels/in-place packet rates,
Non-Pro1259 and Chromium/WebKit supported recorded/growing/filter/audio/CC/
source/EOF/800kbps recovery/fallback gates pass. Manager42.20261208.172625
loads MIM40, unchanged41 provider JAR/engine/INI; Web150102 WAR021dd157 bounds
undelivered native lead without changing desired30s reserve or legacy pacing.
MIM40 fixes actual growing follow/input-seek replay: independent120/480s
frame references and fresh four Android/six browser write-head rows verify.
Final175649Z original20+installed20 hashes, settings/healthy30s/zero workers
pass; exact tuner3 checkpoint/physical free restored and both owned disposable
recordings deleted through public API. No175/232/Pro/Core/publication changes.
STOCK-014 separately finishes absent-NVIDIA services and both local autologins,
with authenticated SSH. Only one physical monitor; no simultaneous-output claim.
Minimum unexplained cold-connect/WebKit evidence remains separate; fresh
three744.375s WebKit seeks pass, not proof of an exact repair. See
artifacts/results/STOCK-013/RESULT.md, EVIDENCE.json, CONSUMERS.json,
OBSERVATIONS.json and RETIREMENT.json. No executable native batch gate remains;
other hardware/platform/publication prerequisites are independent.

### Historical native225 commissioning notes (superseded by final result)

Explicit AMD/runc profile restores the dedicated225 container after its old
NVIDIA runtime rejected the swapped card. Protected20 unchanged and MCP idle
verified; native GPU/provider/consumer qualification remains IN PROGRESS.
User confirmed RX5500 HDMI console after tty1 remap, then requested persistence
and both outputs. Host-only enabled console service maps tty1 RX5500 / tty2
onboard by PCI identity, starts separate normal getty2; service/readback pass.
Not mirrored; both physical screens remain unverified. See deployment
README for boundaries/rollback. No Core175/232/Windows/publication changes.
User has only one monitor: RX physical visibility confirmed, onboard tty2 and
boot persistence not physically verified. DMI readback: MSI760GM-E51(MS-7596)
revision1.0, American Megatrends V3.6 dated2012-10-26. Final checker113 image
1df81b0c is deployed healthy with original20/installed20 stock hashes intact,
expectedIP and30s stability. Packaged113 native recipes12PASS/1UNSUPPORTED
resolve112 fixture-lookahead false failures; GPU-CHECK-004 is scoped complete.
Exact old remote/local images removed, one canonical GPU image per host.
Browser six baseline/two native-rate and Non-Pro four baseline rows pass.
Pause ~13:15UTC cancelled the rate gate/restored213 settings/siteOff/power,
independent zero recordings/UI/clients/provider sessions at that pause.
Android delegate/filter/ordinary/audio/EOF/growing/remote and final closure
resumed on user direction. Web24 filters/six audio/six source-EOF rows now pass.
Native800kbps exposed undelivered old-rate output lead: Web-only pacing candidate
150102 passes full local validation/normal manager/stock20/provider preservation,
actual Chromium/WebKit stable20s tails at300, lower measured packets/same encoder,
120s seek/recovery350 and fresh LAN native-rate/CC/pause/reserve checks. Initial
6/8 underruns remain explicit. Existing no-replay keep-alive test transport does
not prove the earlier intermittent MCP-connect failure fixed. Web fallback is
currently running; Android counterpart native800 plus remaining rows still open.
Web fallback now passes real disconnect->HLS and cold-close->HTTP in both
browsers. Five Non-Pro filter rows/15 seeks pass (HLSOn/Off, legacyAuto/On/Off),
each with exact preferences/power/idle restoration. Legacy Exo full HLS/Push and
both GSY focused HLS/Push delegates also pass. Ordinary154648Z six routes/18
seeks pass; SiteOff HLS/Push/six seeks passes. Source/EOF eight rows/24 seeks
and four natural decoder-ended states pass. Actual800kbps switching and native
playback/recovery pass, but native pressure reduction lacks the pre-seek PID
recheck (test subprocess loaded before that check). Focused native rerun remains
required; post-seek identity, zero prepare requests, real bytes and restoration
passes. Initial missing31911 shaper was a test-setup refusal, not a playback bug;
canonical ready-before-child reverse gate and24 scope/proxy checks correct it.
Focused164309Z/164312Z native rerun now supplies both missing/complete identity
pairs: pressure16780/1211400 and recovery17055/1227344 unchanged per epoch,
250->300, actual bytes/zero prepares/full restoration. Both Android selectors
pass12 HDMI tones. Native moving-edge164839Z10 rows independently pass0.5px
filtered versus2.5px woven control/16 moving positions. Tuner3-only source is
configured after fresh232/physical idle checks; growing/final preservation remain.
175 has unrelated activity; untouched.
User reboot13:22UTC exposed a stale old-image ExecStartPre, fixed to validate
the selected Compose config. Same stock20/installed20 and actual idle pass.
STOCK-014 host-only OS additions are complete: absent NVIDIA services skip
without loading modules (exit77 avoids powerd's SuccessExitStatus1), original
unit enable policy retained, zero failed units. Partial framebuffer boot is
valid; RX owns tty1 when onboard has no framebuffer. Both tty1/tty2 configure
local autologin jzhvymetal; actual tty2 login passes, existing tty1 preserved.
SSH hashes unchanged and independent unauthenticated SSH is rejected. Four
Media3 native-rate routes now pass750->900kbps ACK/unchanged encoder identity,
12 seeks/A-V/CC/pause;213 preferences/siteOff/power and independent idle restore
(TRANSPORT-044 20261208T133543Z-native-amd-rate-resume.json). External engine
packet-rate proof remains separate from these per-route consumer checks. No
physical NVIDIA re-insertion or second-display claim; see STOCK-014 result.

## Current STOCK-012 - SCOPED COMPLETE2026-12-07

Native RX5500 Windows176 qualification finished first; stock WSL Docker now
passes its available provider/Non-Pro/Chrome/WebKit scope on image112. AMD-only
runc/dxg/DRM/RO-WSL profile preserves original NVIDIA compose and Linux/Unraid
defaults. Normal-manager MIM36 CPU resize, Web1640 primary-video clock and
Non-Pro1255 caption ownership corrections qualify affected consumer gates.
38 recorded/six true-growing browser rows, four Android/twelve growing seeks,
actual800kbps recovery, final D1 growing/HDMI and four automatic-quality caption
delegates pass. Final213141Z stock20/native38/runtime/INI/WAR/tuner/zero owners
verify; AMD-only service enabled without restart, native Stopped/Disabled,
WSL keeper Running, unchanged15:39:56Z boot. Owned awake task released213308Z;
permanent plan, data/settings/keys and original media preserved. Checker6P/4F/
3U, no applied VAAPI in-place rate change and host0x1CA stay explicit, not PASS.
No Pro175/232/Core/publication changes. See artifacts/results/STOCK-012/
RESULT.md, CONSUMER_SUMMARY.json and recoverable RETIREMENT.json. No executable
gate remains in this batch; unrelated deferred hardware/platform work stays open.

## Historical STOCK-012 commissioning notes (superseded above)

155624Z guarded stock AMD startup uses image112, standalone compose.amd.yaml
and new .env; original NVIDIA Compose remains byte-identical. Native remains
Stopped/Disabled. Authenticated Linux MCP155739Z proves0 recordings/UI/clients.
Provider MCP CAS selects VAAPI and Software decode for missing MPEG2 profile.
First owned HLS161710Z fails502: retained Owned Stream GPU Decode=true asks
unsupported MPEG2/VPP, producing zero video. Existing public separate owned
decode control is now CAS Off161739Z; no new production code or INI/stock file
patch. Fresh161745Z HLS/HTTP/WS all pass actual A/V, nine seeks, captions and
decoder EOF. Web165 corrects proven mixed-output progress overcount using the
existing primary-video PES clock. Normal-manager1640/WAR0d2625f8, protected20/
runtime/INI and Chrome164537Z/WebKit165654Z six routes/18 seeks/pause/CC/EOF/
protocol pass, reserves25.115–27.976s. Remaining filters/audio/adaptation/growing
gates continue. Preserve original failed report, not an encoder instability
claim. Packaged
checker11217 tests and actual13 recipes complete6P/4F/3U; HEVC produces2
frames/I/O error/teardown timeout, VPP SIGSEGV. Parent consumer/rate tests active.
Host crash15:37Z/dump120726-10015-01 is0x1CA/System/KiIdleLoop, no identified
GPU offender. Permanent CPU-idle plan remains; fresh finite awake PID5788
expires18:48:47Z. No host reboot command was issued. Preserve unresolved dump.

Native MIM-AMD-WIN-001 is scoped complete before this phase: four Non-Pro
growing routes/12 seeks, six browser write-head rows and final152535Z protected
38/runtime/INI/settings/zero owners/exact tuner release pass. Disposable
recording122214 is deleted through stock API; originals/fixtures remain.
Guarded152755Z cutover stops/disables native SageTV and restores the exact
WSL keeper, no host reboot. Mirrored network176 and actual dxg/card0/renderD128
are present; observed groups44/992. First inventory stops at missing mounts,
not a GPU failure. Existing read-only sagemedia/VibeXmltvGuide systemd mounts
start152915Z and verify ro. No AMD server container is started yet; old stopped
NVIDIA container/image/appdata remain intact. Next inspect/cache checkpoint,
explicit standalone AMD Compose, actual gpu-check/provider/consumer tests.
Windows owned awake expires15:45:54Z; renew only that exact identity for this
continuing batch. Earlier host loss/driver/runtime-rate limits stay explicit.
Native completion/result supersedes the earlier checkpoint chronology below.

User confirms USB-NIC176 is former226 with RX5500, and explicitly requires
native Windows SageTV testing first. The sole old NVIDIA WSL container was
already exited; its service/keeper were stopped and dedicated distro terminated
before starting native SageTV Manual/Running. No AMD Docker test or Linux/
Unraid default/source/Core change has occurred. Preserve native prior Disabled/
Stopped state, original INI, Linux appdata/compose and persistent CPU-idle plan.
Native MIM.35/provider1000 and Web1006 are normally manager-loaded; native
qualification is still active. Around10:43Z Windows176 loses SSH/Web/MCP,
former226 also fails, one WOL does not restore. Cause and post-loss state are
UNKNOWN. User was asked to inspect Windows. No recording/tuner loan started;
Non-Pro restores its settings/power. Recover/inspect boot/events/stock/owners,
Recovery124320Z proves desktop restart12:35Z/no new dump. Empty WSL keeper
auto-started at boot; its exact task is now temporarily Disabled and dedicated
distro stopped before verified native service/idle. Restore enabled state at
final cutover. Native stock38/engines/.35 match, HTTP/WS selected HDMI audio
passes. Earlier outage cause remains UNKNOWN. Continue unfinished native rows,
then guarded exclusive AMD WSL cutover and actual gpu-check/
both-client testing. Earlier power-down/disposition notes below are historical.
[Current native evidence](../opensagetv-vibe-ffmpeg-mim/artifacts/active/MIM-AMD-WIN-001/PROGRESS.md).

Current host availability2026-12-06: user requested Windows226 power-down.
Fresh MCP proved0 recordings/UI contexts/clients. The stock Docker container
stopped at21:39:34UTC with exit0, no OOM; Compose's systemd unit retained
exit130/failed during the intentional stop (not a container crash). Windows
accepted `shutdown.exe /s /t 0` without force, exit0; SSH/Web/MCP ports then
became unreachable. Do not wake the host merely to repeat completed tests.
Saved startup configuration, native-disabled state and appdata were preserved.

## Current Windows226 disposition — scoped complete2026-12-06

STOCK-011 are complete to the available native/WSL RTX2060 scope.
Final WSL `review004-gpucheck111` is healthy; native service is preserved
Stopped/Disabled. Non-Pro1250 and actual Chrome/WebKit affected acceptance,
stock fallback and restoration pass. Checker1.1.1 records14P/1U NVENC and
6P/4F/3U WSL VAAPI; these failures/unsupported features are NOT fixed or PASS.
Native D3D12VA MPEG2 hardware frames do not imply WSL Mesa profile support.
Host network cause remains unknown; no Core/Pro175/232/release change.
[Final result](artifacts/results/STOCK-011/RESULT.md)
owns final state, consumer metrics and recoverable raw-evidence retirement.

Earlier dated pending/checkpoint notes below are historical observations;
the final result and task ledger supersede their current-status wording.

## STOCK-011 - Windows-hosted Linux Docker (ACTIVE)

User smart-plug recovery: boot173533Z is reachable again. Read-only174003Z/
174055Z observations show Ethernet2 Realtek10.80.20.407 Up1Gbps, device error0,
zero packet errors, no pending CBS/WU restart and no new bugcheck report.
Unclean shutdown41/6008 and boot-time virtual-switch port-restore errors are
recorded, not established causes of the earlier outage. Persistent cloned
power plan is still active; NIC/BIOS/driver settings are unchanged.
WSL service recovered automatically; authenticated MCP174030Z independently
reports0 recordings/UIs/clients, no encoder process and protected20 unchanged.
Web1710 now staged174114Z and installed by normal-manager job
9c07569909ba4c20952419c46e7ed800/complete; guarded owning-systemd restart174140Z
verifies healthy/stock20/final0 activity. Installed client acceptance and
borrowed VAAPI/owned-decode restoration remain in progress, not PASS yet.

Current local candidate1710/WARf0fc634b supersedes the uninstalled1650 below.
It combines the real-VAAPI-frame probe with browser-only web161.3 teardown:
real pinned vendor reproduces null-emitter rejection in both engines; ten
control/production cases now pass with actual new decoded pictures/buffer/clock.
24 adapter/127 playback groups, both25-case DOM, PWA/Java/package checks pass.
See Web results/WEB-161/LIFECYCLE.md. Historic field cause remains inferred;
Windows/WSL installed acceptance is not implied. A second wake packet171525Z
does not restore SSH171605Z; no reboot command or new crash proof. Candidate is
not staged/installed at that checkpoint; the recovery paragraph above supersedes
that deployment status.232 read-only MCP shows idle/its Web plugin disabled;
configuration remains unchanged, not silently enabled to substitute for226.

1626Z host-wide outage: during VAAPI WebSocket forward seek the new producer
never supplies bytes; subsequent ping/SSH/MCP all fail.1630Z cause remains
UNKNOWN, not proven VAAPI/Web/client failure or a new bugcheck. One Wake-on-LAN
packet uses previously observed physical Realtek MAC; no remote reboot command
or recording cancellation. Android213 preference/power restore passes; server
cleanup/restoration cannot be verified while unreachable. Tuner3 was already
released; borrowed overlay/NVENC pin/owned-decode=false remain to restore.
Web1650/WAR9ff35da3 is built and locally tested but NOT staged/installed: its
stager fails the initial read-only activity call, before upload/catalog change.
It requires actual VAAPI frames for MPEG2 probe: old exit-only command returns0
after logging unsupportedprofile4/Software fallback; hardware-frame command
fails218. This proves the false status report without assuming from profiles.
Independent validation continues; ask only for local host recovery, not more
routine226/Docker restart authority. Do not replay any existing install receipt.
Full Web1650 local validation now passes exit0/Validation OK; its focused
simulated exit0 Software-fallback negative also passes. No new runtime package
is installed. Follow-up SSH163438Z still times out, and bounded port22 checks
find neither226 nor the same dual-boot PC's225 endpoint. User is away from the
PC. No additional Wake-on-LAN/reboot or settings change; do not manufacture
idle/crash/root-cause proof from silence. Remaining affected physical gates and
borrowed-setting restoration are host-access dependent, not blocked by a new
permission request.

Current1616Z: normal manager FFmpeg1800/MIM0.4.32 (66cc80c0), provider.37
c63b00ab, MCP1700/07257ec2 and Web1620/WAR7743d262 are loaded after guarded
systemd restart161132Z, stock20/engines unchanged. Existing owned-decode option
temporarily false via public MCP for explicit VAAPI encode-only qualification.
Overlay still enabled; backend temporarily VAAPI for the Push-only test (restore
NVENC before overlay removal, then original Auto). HLS6082ms/three seeks/CC
passes, HDMI fixture readable.
The next Push assertion correctly detects NVENC, not VAAPI: owned-Direct's
per-client backend does not select the stock Push launcher's global backend.
No playback defect or VAAPI PASS inferred; corrected test pins existing public
backend via MCP, preserving/then restoring it. First VAAPI startup failure is
proven invalid64x64 preflight (minimum width160); MIM32/Web1620 narrow WSL-only
320x180 fix preserves native Linux/Unraid. Guarded native output31 with one
reference/zero B strictly decodes real MPEG2 fixture. H264 GPU filtering remains
failed; libva exposes no MPEG2 decode profile on THIS D3D12 driver, not a general
VAAPI limitation. Full Web validate now passes, including55 hardware assertions.

MCP-SETUP-001 manager1500/JAR160ba793 is loaded through the normal manager;
stock20 verified. User grants standing226 Windows/Docker bootstrap authority,
not175/unrelated workload authority. All SageTV setup now uses bounded public
MCP: saved providerFTA_60177/id2/source /guide/xmltv_60177.xml, existing writable
/var/tv with original25GB Leave Free, exact authorized OpenDCT tuner3 binding.
Guide imports107 viewable channels/current programmes. Recording job
9596efe72430407093af179932923707 owns Airing24048/MediaFile70214 and proves
actual recording, not just async acceptance. Owned Stop now provesfalse,
tuner3 released150229Z, backendauto/final0/0/0 verified. A future loan needs a
fresh232 idle check. MCP-SETUP-001 control qualification is compact/ledger
complete; parent consumer/VAAPI work remains. No implicit recording deletion.
Do not infer recording from Web tuners.active: stock GetActiveCaptureDevices
means configured. Pre-bootstrap missing UI status is honestly UNKNOWN.

WebKit growing HLS145713Z passes actual NVDEC/NVENC/filter/seek and presented
frames past the original write head. Earlier growing controller interruption
and two filename/feeder custody-oracle failures remain explicit, not playback
PASS. Updated proof ties the exact provider output token to pipe-fed FFmpeg;
MIM passthrough status is not an active-source/NVDEC oracle for Web-owned argv.
Non-Pro growing HLS passes4796ms start/4202,2960,4442ms seeks. Its next Push
row decodes A/V3119ms with NVENC but software-decodes for legacy A/53 caption
safety. MIM-WSL-002 pilots existing explicit Linux growing-GPU opt-in AND a real
compressed-video tap claim; defaults/unclaimed/native Windows stay unchanged.
No full-GPU Push PASS or parent closure claimed before installed qualification.

Current installed manager1530/MIM0.4.30 (c701b43b), providercbb53a7b and Web1256
(WAR8b8ae6a3), stock20/engines/live INI preserved. MIM now recognizes actual
WSL2/dxg when deciding whether Auto may run its real hardware encode preflight;
this corrects the reproduced Non-Pro HTTP502 before encoding. Actual Media3
baseline HLS/Transcoded Push start/three seeks/CC/HDMI pass132417Z. In-place
both-route750->900 retained encoder/PID/startTicks/advancing A/V pass133313Z;
214 preferences/site/power restore, idle0. Existing bounded plugin synthetic
native-rate test measures6010.424->2000.568->2498.146kbps in one encoder/full
decode PASS. That synthetic source uses Software decode, not NVDEC proof.
Normal-manager FFmpeg STVI activation135836Z on isolated idle Non-Pro UI also
passes and reloads that UI; no raw install or Core write.

Both Web HLS hosts passed their earlier scoped down/up. Current0.4.29 full
WebKit HTTP/WS controls/source/EOF pass135004Z; native Windows Chrome strict
WS full controls/source/EOF pass135426Z. Unified Linux Chrome's automatic HTTP
takeover and one pre-page timeout remain honest lab observations: NetLog shows
TCP connect attempts taking~11s before handshake, while bounded fresh probes
can be fast. This is not proof of a decoder/encoder fault or a cured network
root cause. Retain those diagnostics; do not call that failed strict row PASS.
MCP setup/guide/writable storage and actual growing HLS WebKit/Chrome/Non-Pro
are now qualified; growing Push opt-in NVDEC/NVENC/CC/HDMI passes under002.
Owned recording70217 stopped/tuner3 released151539Z. MCP1600/JAR51ec2f80 adds
async fixed installed-plugin hardware tests,12Java/23Python and actual NVENC
decode/filter/encode/pipeline/caption result/duplicate/refusals pass. MCP-HW-001
control scope is complete; diagnostics do not imply all stages pass.
Explicit WSL-only VAAPI overlay151935Z maps DRM44/992 and Mesa d3d12, pins
MIM backendnvenc to avoid unqualified Auto takeover. Installed hardware test
152040Z proves VAAPI encode entrypoint, but MPEG-2 decode/filter/pipeline fail.
Actual installed-engine output152225Z: baseline H264 encodeexit0 then strict
decode183/reference errors; bf0/refs1/g30 output decodes cleanly. H264 GPU
scale/deinterlace workers exit-11. No full VAAPI PASS or driver-root-cause claim.
Overlay is currently ENABLED/pinnednvenc for investigation; remove its exact
systemd drop-in and restore backendauto with guarded helper after tests.
Continue other delegates/native deliveries and VAAPI diagnosis. Separate native-Windows003 observations are not inherited
as WSL proof. Host boot remains12:04:30 UTC under the persistent plan below.

User reports repeated Windows reboots at1205Z. Read-only event/dump retrieval
proves three crashes, not just Ethernet outages: two0x20001/32/1 and one0x1CA.
Local WinDbg resolves both hypervisor dumps to
`0x20001_32_1_amdppm!HvRequestIdle`; CPU failed to answer an IPI. Watchdog
dump also shows HvlRequestProcessorHalt/amdppm idle. This narrows the failing
path, not a proven firmware/driver defect or NVIDIA/SageTV fault. Raw three
minidumps and analyses remain under active/STOCK-011. No new Windows reboot
command was issued during this retry. Do not apply a speculative NIC change.
User explicitly approves a reversible power trial:120929Z activates cloned
plan f4f7ab14-6e6b-47d9-b8f5-226011000001, AC IDLEDISABLE=1; DC unchanged.
Original Balanced plan remains intact. Rollback:
`powercfg.exe /setactive 381b4222-f694-41f0-9685-ff5bb260df2e`.
Remote receipt: ProgramData/OpenSageTVVibe/commissioning/STOCK-011/
cpu-idle-trial.json. Observe boot identity/new crash events before further GPU
load; bounded601.6s idle observation and subsequent actual GPU playback pass,
not a root-cause or all-path certification. User then explicitly requests
persistence:125722Z verifies the same active plan, renamed **Vibe226 Hyper-V
CPU idle workaround**, with unchanged original Balanced/DC settings and no
new startup enforcement/reboot. `cpu-idle-persistent.json` is saved beside the
trial receipt. It remains host-only, may raise idle power/heat, and retains
the rollback above. Hyper-V/AMD driver/BIOS remain unchanged.

Following recovery, current Web manager3.3.0.20261206.1150 fixes stale Jetty
extraction through a fresh timestamped WAR (normal manager, no extracted-file
seeding). All18 served assets match current source114530Z. First actual HLS
run114537Z fails exit78: launcher explicitly reports MIM disabled in INI.
Normal stock plugin UI enables MIM, GPU Decode and Live/Growing GPU Decode;
root launcher -version succeeds120230Z. Caption side-channel enabled through
its existing public config control. In-place rate opt-in remains false.
UI receipt115355Z verifies all214 Non-Pro preferences and power restored.
Next browser attempt120301Z loses connectivity at the pre-playback idle guard;
no consumer/GPU PASS. Actual browser/Non-Pro matrices remain open.

User restores Windows1113Z; read-only adapter/events confirm Realtek1Gbps and
no pending servicing, but no proven Ethernet-loss cause. Paced exact-prefix MIM
resume/full SHA256 and eleven staged packages pass111900Z. Initial manager
installs report current versions but select public equal-version packages:
MIM0.4.20 is actually installed. Read-only stock parser/catalog evidence proves
first equal version wins; reviewed local catalog now uses unique numeric
20261206.1130 versions/dependency minimums. Normal manager upgrade + restart
loads actual MIM0.4.28/942aedba and provider6d31a005, stock20 PASS113212Z.
WebWAR e308264e is installed; served readiness/consumer gates still pending.
Use systemctl restart sagetv226-wsl.service: a direct docker restart lets its
attached Compose exit/ExecStop stop the replacement. Failed attempt preserved;
explicit stopped-service recovery113113Z and next proper restart pass.
D3D12 Gallium/auto-adapter/renderD128 initializes and exposes real profiles.
Default H264 output has reference/decode errors despite exit0; not PASS. Bounded
bf0/refs1/g30 diagnostic113430Z passes strict -xerror clean software decode.
This is diagnostic-engine proof, not installed-MIM/client or rate qualification.
Web WSL test identity/remote adapter and three local target/dispatch tests pass;
native Linux/Unraid routes remain unchanged. Actual consumer matrix remains open.

At1135Z the host again becomes unreachable: ping,SSH and bridge time out.
The113459Z guarded systemd restart returns exit0 after XMLTV's manager RESTART,
but readiness/health cannot be observed. Inspect that exact container/service
and installed versions after recovery; do not replay the restart or installer.
No Windows reboot or NIC settings change was issued. Last idle proof before
restart is0 recordings/UI/clients; native service remains last-proven disabled.
TMDB's later inspect fails before submission; no new job exists. Web quick
gate113443Z stops at404 socket capabilities before any playback and is NOT PASS.
Current local helper bounds SFTP open/operations12s so loss cannot hide the
original error in indefinite cleanup;11 commissioning and3 Web dispatch/target
tests pass. No active test encoder/tuner was left running by these diagnostics.
Exact remote health after the loss is UNKNOWN, not inferred from prior idle.

User2026-12-06 adds full Windows226 WSL2/Docker commissioning with RTX2060
NVENC/NVDEC and separate D3D12 VAAPI qualification, both clients, stock Core,
and unchanged native-Linux/Unraid behavior. GPU-WSL-001 adds explicit override
files only; existing Dockerfile/Compose/entrypoint/templates remain unchanged.
Ubuntu24.04.5/WSL2/Docker29.10.1/Toolkit1.20.2 and isolated stock-server boot
pass. Nine diagnostic-engine GPU pipelines pass, not MIM/client playback.
Dedicated appdata/read-only SMB and guarded native disable are applied;
normal-manager plugin bootstrap and actual client/backend qualification remain.

Detected MSI760GM-E51(MS7596)/AMIV3.6, FX8120/16GiB, driver610.88. User enabled
SVM and rebooted;20261206T043053Z WMI confirms VMMonitor/SLAT/firmware=true,
WSL/VMP features Enabled, hypervisorPresent=false. Official WSL no-distribution
web stub043155Z refused installation. Verified Microsoft WSL3.0.5 MSI
2313efc5/valid Microsoft Authenticode installed via bounded SYSTEM task at
044051Z/exit0; no automatic restart. SSH Start-Process children did not survive
session closure: retain that failed attempt, use the scheduled-task receipt,
never replay an uncertain installer. Ubuntu24.04.5 WSL rootfs bb415d82 is
staged privately from the official Microsoft/Canonical manifest. At0444Z,
WSL still reports unavailable virtualization; Windows hypervisorPresent=false
despite SVM/SLAT/WSL/VMP=true. BCD hypervisorlaunchtype=auto set044449Z with
original value recorded. User reports Windows Update/reboot at0502Z; no reboot
was issued by this runner. Read-only050511Z confirms hypervisorPresent=true,
vmcompute/WslService running.050547Z still observes TiWorker/TrustedInstaller;
Windows Update COM status is access-denied over SSH (UNKNOWN), while CBS/WU
reboot-pending keys were initially absent.050643Z then observes CBS reboot
pending and increasing TiWorker CPU; user confirms another Windows reboot.
User confirms back;051339Z maintenance processes/pending flags absent. Verified
Ubuntu import initially fails immediately with ERROR_PATH_NOT_FOUND/no distro
or target directory. Explicit inspected retry creates its dedicated directory;
051830Z import PASS, actual kernel6.18.58.1/systemd, /dev/dxg, DRM card0/renderD128
and NVIDIA WSL video libraries observed. Docker bootstrap first controller
mistakes harmless gpg stderr for a PowerShell error; inspect confirms no package
worker remains. Explicit separate resume, unchanged Bash payload and native exit
policy PASS052520Z. Record stdout/stderr and persistent receipts; do not replay
unknown installers. No hardware functionality is inferred from library nodes.

Post-fix0.4.28 fresh real broadcast051529Z passes1000->750->900 same-encoder
rate,10s/25s seeks, CC/A/V/pause/resume; external growing-startup052432Z passes
actual packet/clock/decode checks. Reboot-interrupted multi-segment SNL seek did
not land; preserve that unclassified observation separately, not a fixed bug.
Native tuner3 removed through stock STV (zero sources observed);214 settings,
power and site false restored by051113Z helper. Independent053909Z final audit
passes stock36/original fallback/engines/INI/site false/zero jobs/encoders/
recordings/clients. Earlier nonempty activeJobs observation did not recur after
reboot; no cause or status-code fix is claimed. No further Core/engine change.

At0527Z226 loses SSH/SageTV/ping; user confirms networking stopped and later
reboots because it cannot be restored. No agent Windows reboot was issued.
stage-image transfer was PARTIAL at the exact owned ProgramData path.
After the user's0536Z reboot, explicit verified-prefix resume205848576 bytes
and full archive5928f626 pass;054449Z Docker load verifies image282dfac8.
The original network-keeper attempt failed BEFORE connecting, so no network
change preceded the loss. Current Realtek10.80.20.407/1Gbps has zero packet
errors during renewed transfers/playback. Narrow system events show DNS timeout
and later HNS preshutdown failure, not a proven initial driver/reset cause.
No NIC driver/offload/power settings changed. The later keeper/firewall setup
passes, but a9s delay initially leaves the old NAT VM alive. New bounded action
stops only the exact owned keeper/empty distro and waits for actual vmmemWSL
exit;054659Z wslinfo now reports mirrored/192.168.10.226. No global WSL shutdown.
Read-only Unraid media/guide mounts and exact fixture/feed checks pass054955Z;
clean Linux appdata/new local recordings remain separate from native Windows.
055515Z private diagnostic engine now passes9 actual non-root H264/HEVC encode,
MPEG2/H264 decode/CUDA scale/YADIF/BWDIF pipelines; AV1 UNSUPPORTED. Initial
inventory-only success hid missing libcuda loading; WSL-only LD_LIBRARY_PATH
corrects it, no global/image/native Linux change. This is not MIM/client proof.
D3D12 libva initializes unsuccessfully with status2/resource allocation failed
despite loaded DXCore/D3D12/NVIDIA libraries. The disposable libva-x11 addition
removes a loader warning but does not fix initialization; no image library change
is promoted. Retain MIM-WSL-001 diagnostic reports and continue investigation.

Guarded cutover060117Z verifies independent0activity/native stock before
stopping/disabling SageTV64 and starting separate sagetv226-wsl. Its150s health
deadline expires while stock initial media indexing is visibly advancing;
preserve failed cutover receipt, never replay it. By0607Z the same container/JVM
is healthy, listens31099 and accepts exact Non-Pro25. Native stock files/appdata
remain preserved. Bootstrap14869 now exits normally: all214 Non-Pro settings
and power restore (20261206T061742Z-wsl-stv-bootstrap.json). Earlier88518/92319
restore too. Stock wizard finishes, canonical test folder is video-only, zero
capture sources configured. The default /var/media/tv is read-only; adding the
writable /var/tv was not committed, so configure/verify recording storage before
any capture. Initial timezone full-refresh stale frame remains unclassified;
reconnect/reselect succeeds. Settled screenshots avoid acting on animation frames.
CoreMCP0.1.27 installs through the actual manager (Done-OK), enabled; normal UI
sets LAN=true, bind=:: and Restart Bridge. New WSL token is private/separate
from native Windows; capabilities27 and independent zero activity pass0647Z.
Use artifacts/temp/windows226-wsl-mcp.py, never native Windows activity/token.
Its ignored config is config/windows226-wsl.local.json. No playback MCP dependency.

At about0648Z the host again loses all network access during the large MIM
archive SFTP upload (EOFError; ping and bridge timeout confirmed0649Z). No agent
reboot/NIC/driver mutation. Only MCP is installed; remaining catalog has NOT
been applied. Preserve the exact partial ProgramData package and inspect it
before --resume-reviewed-partial. Upload helper now limits sustained traffic
to2MiB/s, verifies an identical prefix and rejects differing/oversized/nonregular
targets;10 local safety tests pass. This mitigates transfer load, not a proven
Ethernet correction. User local adapter-status check is requested. Never replay
cutover/install or claim remaining WSL client/backend gates passed while offline.
D3D12 experiments now use actual WSL MCP idle guard and allow only the owned
healthy idle server; optional Gallium/adapter/render-node comparisons are prepared,
not run. No Mesa downgrade/global driver change is promoted.
Full Web fallback052708Z interrupted after partial Chromium controls; separate
quick both-browser fallback052225Z PASS. Web fallback054204Z Chromium
passes; WebKit catches one asynchronous null-emitter error after controls/source
replacement. Focused WebKit054712Z repeat fully passes with stack capture armed;
keep the first failure, do not claim its cause fixed or mark it PASS. Strict
054925Z both browsers pass malformed ACK/slow-consumer bounds, all controls/
source/EOF and zero activity/sockets/writers; final native audit055352Z passes.
Unclassified page-error/multi-segment observations and WSL manager/GPU/client
qualification remain open; no publication or physical iPhone claim.

Local full MIM suite/both wrappers PASS; unchanged four engines. GPU-container26
tests/1 platform skip, container44 tests/2 skips,8 new commissioning contracts,
3 Web evidence-finalization tests and task-order648/workspace audit PASS. The
unified container's initial broad container run lacks Docker Compose/base-Python
paramiko (environment errors, not a production pass); new contracts pass with
its existing Web interpreter. Existing Linux/Unraid runtime inputs unchanged.
Before that reboot, exact owned Web test interrupted, server activity0 recordings/only
da92a86446be test UI, SageTV64 stopped, encoders0 and Sage.jar5253f6a2 unchanged.
That historical reboot restored native Running/Auto; the later guarded cutover
now leaves it Stopped/Disabled. Native appdata/maps/stock/FFmpeg and other
servers remain unchanged.
Read artifacts/active/STOCK-011/reboot-preparation/preflight records. Current
native MIM003 affected rows have the exact results above; do not call an
interrupted WebKit row or merely prepared WSL feature qualified playback.

## Completed STOCK-010 - native Windows226 / RTX2060 (2026-12-06)

**RESUMED after user remapping,2026-12-06UTC:** User revoked the pause and
requested continuing Windows NVIDIA qualification, using pcuser for SMB.
Earlier removal succeeded for SYSTEM M:/V: and desktop A:, but the final
all-context removal assertion failed because new user mappings already existed
(inspection005); do not label failed removal004 PASS. Initial resumed SYSTEM
probe could not read media/guide. The explicitly requested pcuser identity is
validated in an isolated network logon and saved with machine-DPAPI/admin ACL.
SYSTEM A:/M:/V: maps now all exit0/readable; independent SMB Credential readback
confirms pcuser. Canonical fixture/guide/recording-folder read/write/removal pass;
desktop inherited paths also read successfully. Redundant desktop map attempts
return nonzero and are not labelled successful installs. Startup mapper is
enabled using the updated identity; no new boot test. Final1246 Non-Pro HLS
starts5187ms/seeks3484/3076ms with actual full-GPU witness and214 preferences/
power restored. Final six-route browser repeat and closure audit pass.
No NAS files, Core, recording paths or XMLTV source changed.
Normal-manager021627/MIM0.4.26 additionally qualifies Windows H264 NVENC
same-process bitrate and Transcoded Push through MIM-WIN-002/provider002/
Android036/Web160. Native/installed/client/HDMI and final stock36/fallback/
engines/INI/zero-owner audit pass. No Pro/175/232 update or release. Read
results/STOCK-010 and sibling MIM002/Android036/Web160 compact results; completed
raw evidence retires to root deleteme. Do not repeat GPU matrices or boot tests.

### Original commissioning notes (historical, not current execution order)

User requests full stock Windows11 commissioning and every selectable hardware
transcoding path, both Non-Pro and Web Chromium/WebKit. Host226/pcuser has
Windows11 Pro26300, RTX2060/6GiB driver610.88 and administrator SSH. Only Windows
Crucial275GB SSD is visible; no Linux disk changes. Private enrolled SSH access,
MCP token and37 original executable/DLL/JAR hashes are in ignored
config/windows226.local.json. Official SageTV9.2.18 x64 installer79eb8c97 and
Temurin8u514 MSI595e113a both verify GitHub release SHA256 and install exit0.
SageTV64 is automatic/running; stock Sage.jar5253f6a2. The install helper's
final hash query incorrectly assumed ffmpeg.exe: stock Windows names it
SageTVTranscoder.exe, so that query failed AFTER successful installation.
Its original bytes are independently preserved in protected commissioning
storage and copied unchanged to the optional launcher's ffmpeg.exe fallback;
normal manager owns installing the optional bridge, not manual binary injection.

Stock wizard completed; MCP0.1.27 installed through the actual STV manager.
General guarded manager jobs installed FFmpeg0.1.36.20261205.195810/MIM0.4.25,
Web3.3.0.20261205.210152/WAR9acf4f93 and XMLTV3.6.0.37 original stock root hashes include
the original transcoder:36 other files remain unchanged and ffmpeg.exe equals
the preserved official transcoder; only the manager-owned optional bridge is
different. The original214 Non-Pro preferences are now restored and temporary
checkpoints removed. Full client ID44:45:56:30:30:31 resolves only to444556303031.
XMLTV provider FTA_60177/id2/Generic/logos=true/TMDB=false is configured through
stock UI against the existing guide-only share's xmltv_60177.xml. Borrowed
network tuner10703705-3/provider2 imported568 current four-hour guide airings
and107 logos; both importer runs report success without feed failures. Windows
alias windows_rtx is added privately without changing active server selection.

175 share credentials reused privately. New-SmbGlobalMapping failed1312 under
SSH and SYSTEM; bounded tests are not PASS. A SYSTEM-only net use V: mapping
works: result004 verifies real V:/OpenSageTV_Vibe_Tests access and stock UI
actually enumerated the share. Temporary mapping tasks001-004 removed.
Vibe226-MediaMapping now runs at startup using machine-DPAPI encrypted
credentials under SYSTEM/Administrators-only ACL, refuses a foreign V: and
currently passes service-account readback. Persistence was checked during the
single completed reboot; no further boot test is required. Startup requires available networking, starts missed runs
and retries three times at60s; SageTV64 is delayed-auto to allow share setup.
No175 server restart/config/recording change.
User subsequently mapped A: to175/appdata and M: to175/sagemedia. Read-only
SYSTEM check proved neither desktop mapping was initially visible to SageTV.
Owned startup mapper now preserves V: and also establishes M:, with actual
fixture readability under SYSTEM. A: creation fails (net use exit2), remains
unreadable, and is NOT a qualified XMLTV path. Desktop mappings untouched;
no175 share-permission/configuration change. User confirms V: is the same
media share: retain established V: imports to avoid duplicate indexing, with M:
also verified. A: is optional appdata access, not a playback or guide gate;
the existing dedicated read-only guide share remains the XMLTV source.

Native CUDA/NVENC pipeline first use15.6s(SSH)/17.2s(SYSTEM), identical warm
run0.83s, exceeding12s probe. SYSTEM hardware self-test with a bounded30s
site diagnostic budget passes every NVENC decode/filter/encode/pipeline/CC
stage. Absent Intel/AMD and unsupported D3D12 encode are not NVIDIA failures.
Web bounded Windows-only30s CUDA probe fix also exercises YADIF. Focused
hardware/cache smokes pass. Final Java11 Chromium/WebKit HTTP/HLS four rows
pass actual frames, three seeks, captions, Pause/Play, source changes and HLS
EOF (210220 report). Both engines pass800kbps/80ms simulated media pressure,
500kbps stable playback, a safe-rate seek and recovery to600kbps after capacity
restoration (212804 report). This is host-browser/shaper, not physical Safari.
One earlier page-load TCP timeout remains a tooling failure, not a decoder pass.
Windows in-place NVENC revision0
and continuousPush revision0 remain explicitly unavailable; Linux evidence is
not Windows proof. Native MIM engines and default INI remain unchanged.

Java8 could encode but could not establish exact Process.pid ownership for
Hardware Only. Official Temurin11.0.33.1 is now selected through the stock
launcher's JavaSoft registry lookup, with original registration backed up;
MCP confirms the loaded runtime and exact full_gpu/NVENC execution. Core is
unchanged. Native eight-case H264/HEVC x Off/Auto/YADIF/BWDIF output/decode
matrix passes under SYSTEM. Non-Pro HLS/HTTP/WS/legacy Direct starts A/V and
ordinary seeks/Pause/captions pass, with scoped HDMI HTTP/WS/legacy pictures.
Adaptive HLS seek immediately after a quality handoff reproducibly overshoots
by7-8s; burned-in picture time confirms it. Independent provider segment0
starts at120.120s for the requested120s, narrowing investigation to the client.
TRANSPORT-035 now corrects this client-only in exact installed1246/5cf3ef76:
both Exo implementations disambiguate owned-HLS zero at1ms, without changing
actual file clocks/nonzero joins. Both actual automatic1000→1250 handoffs,
120s/45s seeks, captions/A-V/Pause and214 preferences/power restoration pass.
Media3 first-frame traces now1ms; physical burned-in/HDMI pictures confirm.
Direct Copy and classic Fixed also pass, the latter using the ordered FLUSH/
stock-clock verifier, not a guessed decoder offset. See Android035 result.
Owned helper windows226-nonpro.py restores214 settings
and power per run. User approves borrowing tuner3 only while232 is idle;
Live/growing playback now passes all three Android owned deliveries and six
Chromium/WebKit rows, including actual playback beyond the initial write head.
The final WebKit HTTP row was rerun on a fresh recording because the previous
programme ended normally; normal EOF was not counted as a growing-file pass.
Owned recordings32727/75679 and32732/75691 are stopped; their isolated M:
files remain. M: is the sole recording directory; V: retains existing imports.
An additional native opt-in corrects host configuration: active-file decode was
software by default even with NVENC encode. Normal plugin configuration now
enables Live/Growing GPU Decode on this host only. Fresh recording32733/media
75701 has independent active MIM PID11692 proof: activeFile=true, hardware
decode=true, hardware encode=true, caption side-channel=true, exact M: source.
Android HLS reports both hardware stages and recovers ordered30s/5s seeks;
the complete three-delivery growing repeat passes starts3428/3533/3214ms,
ordered seeks and actual progression beyond each initial write head. Legacy
caption-safe global GPU decode stays false. All six host-browser growing rows
pass too. Borrowed tuner3 is removed through normal stock setup; all four
provider IDs0, three owned recordings stopped and their files retained. The
single completed boot observation is historical; no further boot gate remains.

Owned helpers are workspace artifacts/temp/windows226-{control.py,bootstrap.py,
android.py,install.ps1}; control verifies the enrolled SSH fingerprint. Android
helper uses existing AdbClient in reusable SDK container, exact Non-Pro only,
save=false226 connection. Root task.md puts010 first. No publication requested.

2026-12-05 follow-up: MIM-NVENC-002/FFMPEG-NVENC-002/Web157/Android033
qualify previously excluded in-place H264 NVENC on RTX2060/Linux225. Measured
6→2→6Mbps retains encoder PID/startTicks; installed diagnostic and actual
Non-Pro HLS/Transcoded Push plus Chromium/WebKit HLS down/up/seek pass.
Normal plugin manager installs only; image/Core/engines/INIs remain unchanged,
stock20/idle/health/settings restoration verify. See MIM results/MIM-NVENC-002.
Every newly tested GPU/host/backend now requires active-rate qualification
with measured output and affected client routes; unsupported must be explicit.
This does not certify Windows/HEVC/AV1/live/all GPUs or publish any artifacts.

Scoped COMPLETE **STOCK-009**: user requests all selectable deinterlacing/
filter paths, not only automatic NVIDIA transport coverage, and combined
Intel/NVIDIA timing columns. Enumerate actual choices before testing; use
stock225/RTX2060, Non-Pro and host Chromium/WebKit. Preserve source settings,
protected stock files and STOCK-008 evidence; no publication is requested.

2026-12-05 progress: WEB-156 is scoped complete with54 strict browser start/seek
transport/policy/filter rows. Direct-provider24 H264/HEVC × Auto/On/Off × four
interlaced/progressive sources pass actual decoded-output and expected filter
checks.36 Web output cases retain six pathological BWDIF tag-band artifacts;
software reference reproduces them, while deterministic moving-picture MSE
improves with both YADIF and BWDIF. See results/STOCK-009/PROVIDER_FILTERS.json
and Web results/WEB-156/RESULT.md. Combined historical Intel/NVIDIA and labelled
new browser timings are in workspace artifacts/results/PLAYBACK_TIMINGS.md.
Android responsive9/27 seeks, legacy3/9, updated Push/classic and local/IJK
choices qualify with actual output and supported boundaries.1242 Non-Pro-only
E6BD7004 fixes scoped MTK input GL scheduling; two GSY Field repeats pass59.96fps
and234–236 original-field HDMI windows, actual nice-4. Earlier degraded/native
driver observations keep their honest limits. Manager225034317 loads MIM0.4.24
to restore consumed CPU-frame deinterlacing; eight pixel cases plus actual
growing active-file output/finite cleanup pass. Final225stock20/232stockJar,
both idle/no encoders,213prefs/power/tuner audit passes. Results/STOCK-009 and
Android032 own exact scope; no active test/next executable NVIDIA row remains.
No Core replacement, Pro175 mutation or publication in this follow-up.

Current 2026-12-04 **STOCK-008**: user installed RTX 2060 and authorizes replacing
the old Ubuntu .225 test Docker with the new upstream Java11 GPU image,
matching .232 plugins and fully testing NVIDIA with Non-Pro Android/Web Client.
SSH proves RTX 2060 Rev A (10de:1f08), 6 GiB. Driver620.73.04 signed Ubuntu open
modules are loaded on7.0.0-44 after the authorized225-only reboot (NVENCAPI13.1
was rejected by the old580/API13.0 driver). New upstream image05ee6f6/de7ea00b
is healthy as sagetvopen-sagetv-server-java11-gpu; eight actual image runtime
gates, storage, stock20 and stability pass. Old stopped owned container and
unreferenced7df4c648 image were removed, preserving appdata/private backups.
Compose namespace isolation now prevents its reconciliation consuming a renamed
rollback before verification; the first helper failure is recorded, not hidden.
MIM0.4.23 manager snapshot213235 fixes invalid64x64 NVENC availability probe;
new320x180 probe passes, engines/INI/stock unchanged. Web155 fixes its separate
same-dimension probe and NVENC continuous producer-clock overstatement; current
normal-manager Web221823/WARa7ebe75c also fixes local127.0.1.1 recognition.
Non-Pro Media3 four delivery paths, legacy Push/HLS, real12s HDMI A/V/captions,
qualified1250kbps seek retention/EOF and actual800kbps down550/recover650 pass.
Chrome/WebKit six supported delivery rows and actual800kbps down400/recover500
pass. Opt-in Linux native GStreamer repeats its known clock defect, not Safari
or a new NVIDIA inference. Explicit Software and isolated no-GPU Auto fallback
produce decoded media; pinned unavailable QSV correctly refuses. Its stock
setup wizard was safely left using public Home, not a Core/config workaround.
USB HDMI capture was absent for the first Media3 pass, then user reconnected it;
external HDMI capture now passes, without relabelling earlier compositor evidence.
STOCK-008 is scoped COMPLETE2026-12-05UTC. Stock UI imported107channels and
actual logos; live Non-Pro HLS/Push plus Chrome/WebKit HTTP/WS/HLS independently
pass real growing225 captures/absolute seek/new pictures. Normal plugin UI
enables Live/Growing GPU Decode on this qualified RTX2060; live Push retains
caption-safe software decode feeding NVENC. Only borrowed10703705-3 was
configured and then removed through stock setup;225 provider IDs0, physical3
released, original175/232 source assignments match baseline. Both GUI leases
restore preferences/power; no lease remains. Final stock20/healthy service/
zero encoders/provider sessions/recordings/clients and original225 boot ID pass.
See artifacts/results/STOCK-008/RESULT.md, FINAL_INVENTORY/FINAL_RESTORATION
and compact evidence/retirement records. No executable parent gate remains;
future225 live TV needs a dedicated tuner/new loan. Recorded playback works.
New task supersedes the earlier
no-wake/no-replacement scope only for .225; .175/.232 remain untouched. Preserve
stock bytes and existing appdata, use real manager for plugin updates, perform
activity guards and exact owned rollback cleanup after replacement stability.
Evidence belongs under artifacts/active/STOCK-008 then compact results.

Current host milestones: **STOCK-006 Ubuntu225 preparation and STOCK-007
GPU driver preinstallation are complete**. NVIDIA proprietary580-server
580.196.07 headless/NVENC/NVDEC and matching signed kernel modules are ready;
AMD Mesa/firmware retained. See artifacts/results/STOCK-007/RESULT.md and the
STOCK-006 section below. Future cards remain absent/unqualified; exact vx2100
model needs confirmation. No reboot/Core/175/232 change for driver preparation.

## DIAG-ENV-001 complete2026-11-19

Guarded recreation now supports explicit --unset-env,10unit tests PASS.
Approved Web WP14-006 diagnostics flags configured054813 and restored055822
on same stock232 image622ccd8d1f3e. Original environment EXACT (JAVAOPTS
absent), protected20, health/IP stability and independent idle guards verified.
Only exact stopped rollback containers retired by existing helper. Web owns
destination/spool/export proof; original private environment/inspect stays
server-side .vibe-commissioning/WP14-006. No pending restoration, no Core/native/
image payload change, no175/Windows/publication. See owning Web compact result.

## Remaining Linux capability audit complete (2026-11-10; VCE-015/016/017)

Same stock232 image/container; no rebuild or native application payload added.
Real manager now loads Extension0.1.22/MCP0.1.14; FFmpeg0.1.17/MIM0.4.12 and
protected stock Sage.jar/natives/original FFmpeg unchanged. Optional public CC
state, client corrections, preview startup and presented-duration custody pass
affected Non-Pro Linux gates. Compact Extension results/VCE-015/016/017 and
docs/LINUX_STOCK_CAPABILITIES.md replace a blanket parity claim with exact
functional dispositions. All136prefs/hooks/options/power restored, own app
exited, final0activity/protected hashes/no provider child. Windows deferred;
original175/Pro TS field confirmation and independent MCP Time Scroll are
separate, not container/Core requirements. No175/Pro/185 or publication.

## Extended Linux stock qualification complete (2026-11-10)

VCE-014 supplements prior NTSC/ALADDIN with PAL, sparse Copy/Transcode Spanish,
real angle pictures, measured directional scan/recovery and affected fallback/
preview/ordinary Push on stock232/Non-Pro25. Actual manager Extension0.1.17/
FFmpeg0.1.17/MCP0.1.11, MIM0.4.12/Core unchanged; client13. Exact settings/power
restored, final0activity/stock hashes/no child. See Extension
artifacts/results/VCE-014/RESULT.md for tested scope/limits. STOCK-004 retains
only DEFERRED Windows platform qualification; no Linux next-action.
No publication/container replacement/global Docker cleanup.

## Linux migration qualification complete; Windows deferred (2026-11-10)

STOCK-004's Linux VCE-003 dependency passes to compact NTSC/ALADDIN scope.
Same official stock232 container eb2367d7df19/Ubuntu26/Java11; protected Sage.jar,
bundled natives and stock FFmpeg unchanged. Only real manager plugin updates:
Extension1.10/54253028, FFmpeg1.13/f179a083, MCP1.10/78bf1b3d, same MIM0.4.12.
Non-Pro25 client07 fixes exact empty-PES parser exception and DVD viewport.
Native/Copy/Transcode/menus/subtitles/controls/reload/lifecycle/failure/no-ack
fallback gates pass to Extension compact VCE-003 report. All borrowed settings,
blank hook/136prefs/power restored, own app exited;0recordings/UIs/clients,
protected manifest/no DVD process PASS. Windows185 DEFERRED; broader format
and missing AMD/NVIDIA hardware remain unqualified, not container breakage or
blanket modified-Core parity. No175/Pro/185 access or publication this session.

## Current stock commissioning result (2026-11-09)

STOCK-003/005 complete to the compact qualification scope. Final container
eb2367d7/image622ccd8d, fingerprint080d8b2a, started22:20:21UTC, healthy232.
Stock9.2.17 Sage.jar/native/original FFmpeg unchanged; existing manager plugins
and INI preserved. Original-loader preload fixes PNG symbol collision, not a
native rebuild. Production net-tools fixes missing stock ifconfig. Two fresh
idle checks precede replacement; health/IP/hash/45s stability precede automatic
old stopped rollback/image cleanup.175/Pro untouched. Offline image/source
remain local/unpublished; no release/tag changes.

Real manager: MCP0.1.6, FFmpeg Standard local0.1.8/MIM0.4.12, unchanged-content
STVI0.1.7, Extension0.1.0, TMDB0.2.1, Web3.2.30, development XMLTV3.6/SageMC0.1.
All reviewed entries/dependencies persist. Actual STVI/XMLTV registration/TMDB
search/SageMC rendering/Web endpoint and recorded QSV transcode pass. No real
EPG feed/tuner or full Web DVD matrix claimed. Original stock STV restored.

Four ordinary Push backend gates pass with client-only Exo source correction.
Direct Copy/VAAPI transcode/DVB, classic Fixed and unavailable endpoint fallback
pass. Both Extension and server MCP disabled via manager: normal stock Watch/
Resume remains playable with actual Pull fallback/physical controls. Restored
both plugins afterward; optional Extension featurefalse/selected DVD hookblank.
Native DVD adapter and feature-off native gates pass to recorded menu/seek scope.
VCE-003 independent MIM-owned DVD provider and private VM/pusher/STC parity are
NOT implemented; STOCK-004 remains open, with no private-Core injection.

MIM0.4.12 fixes actual unmapped subtitle-only output; plugin0.1.8 fixes proven
caption UDP drops caused by per-packet FUSE stat/locks. Fresh2s and500ms CEA
fixtures now show readable HDMI text, normal CC cycling/seek/pause and0 socket/
kernel drops across161117 datagrams. Teletext/DVB readable evidence retained.
Intel full synthetic VAAPI/QSV decode/filter/encode preserve12 GA94 records;
real active-file row intentionally uses software decode+hardware encode.
Final image Push222205880838 and Direct/DVB222353397000 pass; HDMI readable.

All136 Non-Pro preferences and automatic keep-awake lease restored; own app
stopped/disconnected, final0 recordings/UIs/clients. Compact authoritative
artifacts/results/STOCK-005/RESULT.md/FINAL_INVENTORY.json replace raw captures
when retired recoverably to root deleteme. No unique open-failure evidence is
discarded. Unraid unused Vibe images removed; OpenDCT13.5GB JavaCPP diagnosis
was READ-ONLY, user removed its tmp. Docker51%/19.38GiB free; no balance run.

## Historical commissioning sequence (superseded by result above)

STOCK-005 remains OPEN. `.232` base was explicitly converted from its already
stopped Vibe container to official stock9.2.17, separate appdata
`/mnt/user/appdata/sagetv-stock-u26-gpu-j11`. Old Vibe appdata is preserved.
Base health/IP/protected hashes/45s stability passed, then the guarded helper
removed stopped rollback/unused Vibe imagec8813f8b. No `.175` server restart
or Core/FFmpeg/config modification. Windows removed only the two unused
non-stock Vibe runtime images ac844ebf/f9b4f517; dev/stock/unrelated remain.

Actual first-STV testing subsequently found the documented embedded-PNG1.2 /
global system-PNG16 collision. Native backtrace proves png_set_filler ->
png_error -> abort during official ImageLoader LoadPNG. Do NOT copy the earlier
Vibe rebuilt ImageLoader: all official native/JAR/FFmpeg bytes remain protected.
Container launcher now preloads the original verified ImageLoader before Java
font libraries. Native negative case reproduces failure; preload passes.
An isolated temporary Unraid-host port33199 test renders the stock login STV
on Non-Pro25 without abort (same JVM34); its bridge/NAT route requests a
Placeshifter login, so this is rendering evidence, not plugin/playback proof.
The Windows77:33199 attempt was network-unreachable, not a PNG failure.

New local image production59a9c7f7/debug346ef73b, runtime fingerprint7095108b;
19 focused unit tests and original hash/discovery/non-root/StageCleaner/hooks/
supervisor recovery +3restart/mismatch-refusal gates pass. Last RSS131788KiB,
fd28/thread56/zero zombies. Stock base GID getent and named-user supplementary
GPU-group fixes are included. Actual Intel pipelines now qualify below.

Revised image IS applied to `.232`: portable config7a50ea9a, container09a06620,
started2026-11-09 17:26UTC. User subsequently explicitly granted permanent232
restart authority, including missing-MCP bootstrap; do not ask again. Activity
was UNKNOWN, not an idle API pass. Guarded health/IP/hash/stability passed and
the stopped prior rollback/unreferenced image8cdd4583 were removed. Actual
Non-Pro25 stock wizard and plugin-manager rendering now pass with no PNG
abort. Zero TV sources configured, Intelligent Recording disabled. Stock
Core/native/FFmpeg hashes still pass. All reviewed plugins are installed below;
no complete modified-Core parity claim. No175 restart/mutation.

Exact `.232` Unraid user template has been persisted (repository stock tag,
new appdata, privilegedfalse, obsolete add-on seeding controls removed; media/
IP/GPU preserved). Private original template backup in offline package history
template-20261109T171752859764Z.xml; no server restarted by template update.

Supported custom catalog and verified ZIP downloads installed by REAL manager:
MCP0.1.6, FFmpeg/STVI0.1.6, Extension0.1.0, TMDB0.2.1, Web3.2.30 and development
XMLTV3.6/SageMC0.1. Manager owns extraction/dependencies/registry. Fresh activity
guard proved0 recordings/0 UIs before restart18:58:59UTC; healthy unchanged
Core after. MCP authenticated8270, Web authenticated8080, FFmpeg custom STVI,
TMDB Running/private authorized credentials and XMLTV guarded registration pass.
Private TOML commissioning facts updated without disclosing credentials.
Full VAAPI/QSV hardware decode/filter/encode with12 GA94 records each PASS;
NVENC fails because no NVIDIA runtime/device, not an Intel failure. Media3
Push and Direct Copy, IJK Push playback/seek/pause pass. Exo reverse-seek fails;
client-only fresh-source candidate built da8bd294 and installed settings-
preserving on Non-Pro25; physical retest in progress. No Core/plugin workaround.
Remaining: affected Direct transcode/caption and optional-plugin fallback;
SageMC selected-STV smoke. No publication/commits yet.

Non-Pro started idle/disconnected, GSY(system), selectedPush(dynamic), hardware,
MIM Directoff/OpenGL. All136 private preferences were restored after isolated
UI tests, then checkpointed again before current232 manager commissioning.
Restore the current checkpoint at session completion; no APK/key mapping change.
Earlier STOCK-003 results remain historical, not current deployed full success.

## Canonical plugin names (2026-10-21)

PLUGIN-RENAME-001 updates Xmltv-Plugin source dependencies and FFmpeg-Plugin
documentation links. Six source/helper tests pass. Existing runtime XMLTV JAR,
plugin IDs, images, settings and servers are unchanged; this source integration
does not require a runtime-image replacement or replay of hardware gates.

## XMLTV source rename (2026-10-18)

Default XMLTV_SOURCE/XMLTV_OUTPUT paths now follow the renamed sibling
opensagetv-vibe-xmltv-Plugin. Legacy XMLTVImportPlugin.jar, internal XMLTV
component/seed/image-label names and current runtime/bootstrap behavior are
unchanged. This is source-path integration, not an image replacement or a
claim that existing appdata has enrolled the new Standard wrapper. Install
that wrapper through the SageTV plugin manager as documented by its project.
No Core/container restart or user settings change is required for this edit.

## Top priority: canonical and Vibe current-Ubuntu runtime

The next container milestone must prove the same Ubuntu 26/non-root/Java 11/GPU
driver foundation with both canonical stock Core and Vibe Core. Required Core
reviews are `google/sagetv` #516, #519, #528, and the separable portions of
#529. Only after the stock-Core lane passes should a focused
`OpenSageTV/sagetv-dockers` PR add the current-Ubuntu runtime beside the legacy
image. That PR owns image packages, entrypoint/supervisor, health checks,
device mappings, stock-FFmpeg fallback, and migration documentation; it must
not require Vibe-only Core behavior or plugins.

## Publication policy

Publish this repository's source and the unified pipeline's checksummed
commissioning files only. Do not push the production or debug image to a
container registry. The image tag embedded in the offline archive matches the
Unraid XML so a verified `docker load` is sufficient before commissioning.

## Standard takeover

Read `AGENTS.md`, `README.md`, `TASKS.md`, and `WORKFLOW.md`. The common root
workflow maps install to clean runtime validation, never to an automatic Unraid
deployment. Changed-files packages live in `artifacts/downloads`.

The container repository is now integrated into the one reusable
`opensagetv-vibe-dev` workflow. `stage-artifacts.sh` validates and stages the
exact Core, XMLTV, and Core MCP plugin outputs; `build.sh` labels production/debug
images with all component commits; `tests/runtime-validation.sh` creates a
clean appdata volume, verifies SageTV health, one supervisor-controlled JVM
recovery, three full restart cycles, zero zombies, bounded lifecycle metrics,
UDP discovery, TCP service, XMLTV selection, OpenDCT protocol behavior, and
then proves its temporary container, network, anonymous volumes, and named
volume were removed.

As of 2026-09-20, every Vibe image includes the tested
`OpenSageTVVibeCoreMCPPlugin.jar`, registers it as an enabled SageTV Standard
plugin, and verifies its loopback health endpoint in clean-runtime testing.
The secure default is `127.0.0.1:8270` with LAN access disabled and a generated
bearer token. Existing appdata keeps its administrator-selected enable state,
listener settings, and token across image updates; only a changed seeded JAR
is refreshed.

The current production image is
`sha256:ac844ebf288eab9b3d9be5a77ef5038b5bb179e76ca44ffad3c3b8530bbd8286`
and the debug image is
`sha256:f9b4f5177b003d7f5eb2fafa6dbe7b0d32993f5e60c9bdc3e39e958b51fd8dc2`.
Both carry runtime fingerprint
`4e0bae1443cf5f113495d3d3646912ec641c022a3ae4ba314fa9ec8ff5f8f9b7`
and Core MCP source revision `417fe04c9a75939244f5576ee1638eedd8ae96cd`.
The production image passed the complete clean runtime/JVM-recovery/restart
validation. Its exported config ID
`sha256:c8813f8babe45a47293a15d2606809c5de49bfc5470dfce94a55e5c5107873b6`
is commissioned on `.232`; SageTV loaded Core MCP version `0.1.1` and its
loopback `/health` endpoint returned HTTP 200. On 2026-09-21 the two stopped
Vibe rollback containers and only their unreferenced Vibe images were removed;
the active `sagetv-vibe-server-u26-gpu-j11` container remained unchanged,
running, and healthy. Future verified replacement runs now clean the prior
container/image automatically after a 30-second stability gate. Failure before
that gate still restores the old container.

As of 2026-09-20, the container no longer bundles or seeds Vibe FFmpeg/MIM.
It retains stock SageTV `ffmpeg` and optional GPU/system driver libraries.
`opensagetv-vibe-SageTVFFmpegPlugin` exclusively owns the root
`SageTVTranscoder` bridge and `plugins/SageTVFFmpegPlugin/runtime`. A missing,
disabled, partially removed, or hardware-incompatible plugin falls back to
stock FFmpeg or the plugin runtime's deterministic software path. Historical
MIM component-update notes below describe the superseded pre-plugin design.

On 2026-08-30 the runtime workflow moved to Buildx/BuildKit plus an explicit
environment fingerprint. The production/debug image IDs at that point were
`sha256:89af7475dec66aef328113f9de3b33bf24a656e8b4b6de44153429e4e0d1613a`
and
`sha256:89d55c387a27cacf67c3021c11123cd97b16a897fd2153a9063f3d83c064f127`;
both carry fingerprint
`ffc4bbb4b0e3068245e1dc4abb25441e7be1e0b819510a26b9c278a49c8dfcfd`.
A second `runtime-images` call correctly skipped, and project-scoped cleanup
left zero dangling Vibe images without touching unrelated Docker resources.

Core, XMLTV, and Comskip application updates are independent of the
runtime image. `create-component-update.sh` produces a hashed package;
`install-component-update.sh` backs up and atomically replaces appdata files;
`deploy-component-update.sh` targets the isolated Unraid container; status,
health, and rollback helpers complete the lifecycle. FFmpeg/MIM uses the
separate SageTV plugin lifecycle. Rebuild Docker only for
Ubuntu/Java/driver/system-library or container-infrastructure changes.

TMDB now uses the same component-only path. Its targeted archive validation and
atomic install/rollback self-test pass, including exact JAR comparison and proof
that a pre-existing private `tmdb_config.toml` remains unchanged. The package
contains only the credential-free example. No runtime image rebuild is needed.

The repository's `.gitattributes` must keep both `*.sh` files and the
extensionless scripts under `modern/rootfs/usr/local/bin` on LF line endings.
This is part of runtime correctness: Windows Git clients otherwise preserve LF
in the index but materialize CRLF shebangs in a fresh worktree.

On 2026-08-29 the unified `runtime-all` pipeline rebuilt both image variants
from the clean Core archive, added Ubuntu FFmpeg to satisfy the complete modern
runtime dependency set, and passed clean startup, discovery, XMLTV,
OpenDCT-wire, supervisor recovery, three container restarts, and zero-zombie
validation. The exported production archive SHA-256 is
`144d152d08180496177b4d6b27da9bcffbe3c43e35889d5f0459710ce2cd9887`.
Docker Desktop reported local image-store ID
`sha256:98aa13d5f93b9aa3110a6e33f09058d8cc0cbbffc2554fb89ef14d85d3354ea5`;
the portable archive loaded on Unraid as config ID
`sha256:fb6ebf551d9cc3fbf1ccfd1dffc6ef52aa1270f3edfbdbe9c5be90ad755858c0`.
Both identities are recorded explicitly in release provenance.

A later caption-authority rebuild was loaded as
`sagetv-vibe-server-u26-gpu-j11:caption-state` and replaced only the isolated
test instance. Its runtime and appdata `Sage.jar` SHA-256 is
`10778d299874bbcfbc741d16fa4b464e670b598f0b08af88457aef0441daf15c`.
The retained rollback container is
`sagetv-vibe-server-u26-gpu-j11-rollback-20260829-125101`. The server stayed
healthy and both Android Exo backends rendered captions from the STV state;
production `sagetvopen-sagetv-server-java11` was not touched.

That exact export replaced only the isolated
`sagetv-vibe-server-u26-gpu-j11` instance while retaining the previous
container as `sagetv-vibe-server-u26-gpu-j11-rollback-20260829-085652`.
The replacement is healthy at `192.168.10.232`; pinned/appdata `Sage.jar`
hashes are both
`0a8755fbbd66a4fd96a28fa8d462d3369d58d7769032ffc9d330ee36b365f889`,
the Core launcher reports Ubuntu FFmpeg 8.0.1, and both exact-file and
exact-channel Vibe controls are true on this test instance. Media3 and legacy
ExoPlayer hardware Pull each passed fresh live playback plus 5.1/2.1 exact
transitions. GSY System was deliberately run last and bounded to two
transitions; it also produced advancing A/V and did not crash the Fire TV.
The protected production SageTV container was not touched.

On 2026-08-28 the freshly staged FFmpeg/MIM payload produced both production
and debug images. Clean-appdata runtime validation passed UDP discovery, TCP
service, XMLTV auto-selection, OpenDCT protocol simulation, supervisor-child
recovery, three Docker restarts, and zero-zombie checks. The physical
OpenDCT/HDHomeRun scan remained correctly `SKIPPED` because no commissioned
endpoint was configured for the local Docker Desktop run.

On 2026-08-29 production/debug images were rebuilt after adding executable
payload synchronization for existing appdata. Validation seeded a stale
`Sage.jar`, preserved database/plugin state, passed discovery/XMLTV/OpenDCT
and three restart cycles, and removed its temporary runtime resources. The
exact production image was loaded as
`sagetv-vibe-server-u26-gpu-j11:local` on Unraid. Its pinned and appdata
`Sage.jar` SHA-256 is
`9c8a72652dd09081a306dfd80be44aa7d3ab1b161ed4e3424c3377f1613b814f`.
The real Android exact-path test entered a 1920x1080 full-screen surface and
proved advancing MPEG-2 video and AC-3 audio. `VIBE_TEST_CONTROL=true` is for
this isolated test server only and defaults false in the image/template.

On 2026-08-27 those tests passed from Windows Docker Desktop through the
unified Ubuntu 26/Java 11 development container. A physical OpenDCT scan remains
an explicit target-network gate and was recorded as `SKIPPED`, not passed, when
no commissioned endpoint was supplied.

The restart soak records JVM PID, open file descriptors, threads, RSS, zombie
count, and cumulative supervisor starts after each recovery. Its default is
three Docker restart cycles plus one intentional child exit. The host wrappers
forward `OPENSAGETV_VIBE_RESTART_CYCLES` and the advanced timeout/growth-limit
variables defined in `tests/runtime-restart-soak.sh`.

XMLTV 3.5 profile assets are packaged with the plugin. On first start,
`common.properties` and every `xmltv_*.profile` file are copied to the SageTV
server root only when missing. This location is required by the importer and
keeps user-modified profiles persistent across image upgrades; examples remain
under `.config/xmltv-examples`.

The modern image is built only from the pinned Core archive placed in `artifacts/`; it never downloads `latest` at startup. Both production and debug targets use the same Ubuntu 26.04/OpenJDK 11 Dockerfile. The debug target adds diagnostic tools while preserving identical application bits and supervision.

The Unraid CA template is
`unRAID/opensagetv-vibe/sagetv-vibe-server-u26-gpu-j11.xml`. Commission it as
`sagetv-vibe-server-u26-gpu-j11` with a
user-selected unused `br0` address and the clean appdata path
`/mnt/user/appdata/sagetv-vibe-server-u26-gpu-j11`. Never point it at the current
production appdata.

MIM 0.4.6 is deliberately false by default. Hardware decode defaults true,
but actual acceleration requires the matching host device/runtime. The image
installs both `libvpl2` and `libmfx-gen1.2`; the latter is required for the
Intel media driver to create the QSV session. Clean-image tests assert that the
package is present. The optional license field is retained for plugin
compatibility and is not required by SageTV.

The current build context is staged from unified MIM 0.4.6. Its wrapper
SHA-256 is
`668c056eb05c77e2ad3303ac1b351103f7367a93a44904e7b430b971da724f80`
and `ffmpeg.real` is
`fc36882f4c0bfd94910f15cc285c0daf29b31b11598bc3e2df9f089fb3578519`.
The isolated Unraid server was repaired in place and proved those hashes
persist across restart; Intel VAAPI Fixed is commissioned as opt-in. MIM stays
disabled by default while AMD/NVIDIA physical commissioning remains open.

XMLTV is installed and registered on every startup through
`XMLTV_IMPORT_PLUGIN=xmltv.XMLTVImportPlugin`. This prevents Core from falling
back to the retired licensed Warlock EPG provider. The CA template includes the
required `/mnt/user:/unraid` mapping for XMLTV source paths. On an empty appdata
directory the entrypoint creates an empty `Sage.properties`, then SageTV fills
in its normal defaults on first launch. No old server settings are copied.

Optional private CA roots belong in persistent `/opt/sagetv/certs` (`.crt`,
`.cer`, or `.pem`). The root entrypoint validates and imports them into Java's
CA store before dropping privileges. This is required when an XMLTV or logo
HTTPS endpoint is intercepted by an enterprise proxy whose CA is not part of
Ubuntu; do not replace it with a trust-all TLS implementation.

The 2026-08-26 Unraid commissioning imported the administrator-controlled
Zscaler roots from persistent appdata, loaded XMLTV plugin version 3.2, and
completed the real 107-channel guide import. All 107 logos were valid PNGs at
or below 256x256, the plugin logged zero download failures, and the SageTV
container at `192.168.10.232` remained healthy.

Runtime validation on 2026-08-25 used the production image on Unraid at
`192.168.10.232`: Docker health was healthy, the Sage JVM remained running, the
plugin property and JAR were present, and the configured
`/unraid/appdata/xmltvdata/xmltv_60177.xml` source was readable. The immediately
previous test containers and their obsolete image revisions were removed after
the active instance was renamed and verified healthy on 2026-08-26.

MiniClient discovery uses UDP 31100 and replies through the same wildcard socket that receives the request. Keep `MINI_DISCOVERY_BIND_ADDRESS=auto`; the launcher refreshes the diagnostic property with the container's current IPv4 address on every start and rejects stale explicit addresses. On 2026-08-25 this was tested from a second Unraid br0 container and returned a valid response from `192.168.10.232:31100`.

OpenDCT 0.5.32 requires the patch under `integrations/opendct-0.5.32/` for V3
`AUTOINFOSCAN`. The original Unraid JAR is retained beside the installed JAR as
`opendct-0.5.32.jar.pre-autoinfoscan-fix`. The included protocol regression test
returned real ATSC channel rows from `atsc_hdhomerun_10703705`; it must not be
considered passing if all replies are blank or `ERROR`.
## Ubuntu225 GPU test host — STOCK-006 complete (2026-12-03)

192.168.10.225 now runs the pinned stock9.2.17 image with normal-manager
FFmpeg/MIM, Extension, MCP, XMLTV, Web, SageMC/TMDB and dependencies. Separate
appdata /srv/sagetv225/appdata; service sagetv225 owns lifecycle after required
SMB mounts. Existing175 recordings are read-only in container; new recordings
use only OpenSageTV_Vibe_Test225_Recordings through /var/tv. No shared tuners
assigned. FTA_60177 definition/feed ready, no active capture/guide import claim;
optional metadata credentials not migrated. No175/232 mutation/restart.

MIM/Auto/GPU Decode and caption/Direct listener31910 enabled through plugin
settings; no GPU mapped yet. Software baseline and actual Non-Pro Push/seek/
picture plus Chromium/WebKit HLS decode pass. Real Ubuntu reboot recovers
mounts/service/plugins, protected20, discovery and authenticated Web/MCP.
All214 Non-Pro settings/keep-awake restored, own app stopped; final idle.
No image rebuild/publication or application source change. Exact inventory,
scope and cold Chromium timing caveat: artifacts/results/STOCK-006/RESULT.md.

Future access: ignored config/ubuntu225.local.json and ssh_known_hosts.local.
Read-only scripts/verify-ubuntu225.py; deployment and GPU activation notes in
deploy/ubuntu225/README.md. Keep .232-only commissioning guards intact. After
cards arrive, identify actual vendor/model/driver, enable the matching override
and run vendor hardware gates; no missing-card PASS is claimed.
