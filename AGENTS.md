# OpenSageTV Vibe Container contributor rules

## Stock-first image contract

Default production builds use the pinned official stock Sage.jar, native
libraries and FFmpeg fallback unchanged. Keep OS/Java/GPU libraries in the
image, but install application add-ons only through SageTV's plugin manager;
never seed JARs/binaries, fabricate registrations or select an EPG importer.
No plugin is needed merely to boot. Verify protected files after plugin
staging as well as at entrypoint. Keep any legacy Vibe lane explicitly opt-in
with separate tags/appdata; never migrate a live server implicitly. Record
real manager/GPU/playback gates separately from image-build/startup success.

## Task fix and server-boundary policy

Apply this policy to every task workflow, including dependency fixes across
Vibe repositories. Fix and test necessary plugins and update the test-server
plugin without asking again solely for repository-boundary approval.

Prefer the Android client, then a stock-compatible plugin. `.232` was converted
to official stock Core on 2026-11-09: protect its Sage.jar, original FFmpeg and
bundled native files too. The historical non-stock Core exception is superseded;
it does not authorize replacing those bytes. Container-only OS/launcher fixes
remain allowed and must pass separate UI/playback gates, not TCP health alone.

Stock `.175` installation changes are limited to plugin installation/update.
Do not modify its stock Sage.jar, stock FFmpeg, Core binaries, or server
installation/configuration files. Preserve user settings, recordings and
unrelated clients; reversible supported SageTV playback APIs remain allowed.

User permanently authorizes `.232` restarts, reaffirmed2026-11-09 in response
to this missing-MCP bootstrap. Do not ask again. Observe activity where possible;
record unavailable recording APIs as UNKNOWN, never as a verified idle pass.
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

Read `README.md`, `HANDOFF.md`, `TASKS.md`, and `WORKFLOW.md` first. Use only
the unified development image/container. `TASKS.md` is the sole local backlog;
move completed items to its checklist change ledger and update
`CHANGELOG.md`/`HANDOFF.md` immediately.

Never migrate or package user appdata, `Sage.properties`, `Wiz.bin`, recordings,
credentials, or license data. Preserve clean-install defaults, external
FFmpeg-plugin ownership, software hardware fallback, Tini/supervisor behavior,
Unraid coexistence, and
temporary-resource cleanup. Do not create per-version/prompt/review documents.

For every Unraid Vibe runtime-image replacement, use
`scripts/recreate-unraid-test-container.py`. Keep the previous container only
until the replacement passes health, expected-IP, and stability verification;
then remove that stopped Vibe rollback container and its unreferenced Vibe
image as part of the same task. Use `--retain-rollback` only when the user
explicitly requests a rollback investigation. Never touch the protected
production SageTV container or unrelated Unraid resources.

Release validation is impact-based: rerun only gates the release changes could
affect. Do not repeat unrelated completed gates. Run the full gate suite only
when the user explicitly requests it or a broad dependency/architecture change
requires it, and document that reason and scope.


## Stock-server test-control policy

- For any new testing, commissioning, diagnostic, or automation control, first
  implement or extend the stock-compatible `opensagetv-vibe-core-MCP-Plugin`
  using supported `sage.SageTV.api`/`apiUI` calls and verify it against an
  unmodified stock SageTV server.
- Do not patch `Sage.jar`, add private MiniClient events, or change Core merely
  to make a test easier. Existing public APIs, the bounded MCP bridge, and
  external test tooling are the required first option.
- All server fixes must preserve stock SageTV. Use container OS/launcher fixes
  or SageTV plugins only. Document unsupported API gaps; never replace Core as
  the fallback. This supersedes historical per-project Core-change exceptions.

## Pre-commit task-list maintenance

Immediately before every repository commit, clean `TASKS.md`: move every
completed `[x]` item out of the active task sections and into
`## Checklist change ledger`. Preserve stable IDs, acceptance evidence, order,
and enough source/parent context to understand the result. Never delete
completion history. Active task sections must contain unchecked work only;
checked boxes may appear only inside the checklist change ledger. Regenerate
the project manifest when the repository tracks one.
