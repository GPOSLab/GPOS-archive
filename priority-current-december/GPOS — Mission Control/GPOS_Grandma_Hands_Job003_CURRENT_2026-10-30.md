# GPOS — Grandma Hands Job 003 | CURRENT checkpoint after corrective provider v5

**Date:** 2026-10-30 America/Toronto (cloud timestamps UTC 2026-10-31). **Classification:** 🟢 local/offline 15/15 acceptance + cloud provider v5 deployed/readback; 🟡 native S8 install/poll pending one Owner paste; 🟠 reliable unattended screen-off/reboot not proven. **Not a finished automatic phone worker.**

## Why now
Owner's Galaxy S8 screen is failing, and repeated hard tapping causes finger pain. Stop unnecessary manual interaction; use established GPOS Termux + S8 Hands + Fairies methods, and work until the actual device/user boundary.

## Baseline preserved
- Job 001: real manual Termux fixed folder creation passed, `GPOS_FOLDER_PERK_PASS`; legacy `GPOS/APK` preserved because `rmdir` refused, no moves/deletes/install.
- Job 002: two separate real S8 PING cloud receipts PASS 2026-10-30 23:08 local: `bb6ba5bb-19e3-4a30-9f1b-5442716e1023`, `c2de6a95-1b63-4cf2-be16-8f33b2561a81`, result `S8_HANDS_PING_OK arch=aarch64 sdk=28`; manual phone launch only.
- Existing original authenticated `gpos-s8-hands-v1` cloud client is 1493 bytes, SHA-256 `30193d979fb5de5ca3e337bbb1f2fc0f5a61a16a55a56979c6d4566143d26bc7`; no change to PING/TOOLS or authorization.

## Actually performed in this job
- Reused existing Supabase project `jovkiokgorpwfblcmyce`, existing `gpos-s8-hands-v1` function. Implemented an additive `/auto-v1/worker` + `/auto-v1/bootstrap` script shelf, **not** a new production controller or app. Original v3 function version/hash preserved in prior receipts: SHA `e4b11dbf26885bb4f73f0f6da285e3b2bd352d505ffd44ce834316e1009c605c`.
- Built private Termux Bash worker: original signed-in S8 key remains private; every polling run checks pinned original client, executes only existing PING/TOOLS; no generic shell. Runs at best-effort 300-second interval with no wake-lock, bounded logs, STOP sentinel, PID-lock/stale lock handling, three-failure HOLD. Worker SHA-256 `f35404e43af282f4a0b3fb932d35a4819ea74e4c645e56332fa776fa65b3cb08`, 2556 bytes.
- Built guarded bootstrap: uses only existing tools, stages source under `~/GPOS/Hands/Auto` with exact SHA validation and no-overwrite, refuses symlinks, no app install or credential changes; may stage **separate nonblocking** `~/.termux/boot/99-gpos-hands-job003` if preexisting `com.termux.boot` add-on/config are present. No overwrite of older startup files. Does not prove Termux:Boot installed/launched or guarantee reboot handling.
- Initial disposable test harness had mocked curl argument-order bug (5 fixture FAILs); corrected test stub, then **13/13** local worker/bootstrap safety tests PASS. First boot-hook candidate had literal `\\n` in a line (syntactically accepted but wrong runtime semantics); caught by actual text review, fixed so hook has a real LF and `exit 0`, added regression assertion. Reran 13/13 PASS. Separate one-paste fake-transport tests **2/2 PASS**, including positive delivery and altered bootstrap rejection. **Total final current: 15/15 local PASS**, not native S8.
- v4 provider briefly deployed with the pre-correction bootstrap; **no S8 phone action or known download during v4**. This was superseded by corrected provider **v5 ACTIVE**, readback exact: provider `ezbr_sha256=c03003cfba26bc450fa495a2be922a4ff676d15aab48f7e0d97554b6a4bd4474`, corrected bootstrap 3683 bytes SHA-256 `0fb274c23eaf963d715071b413639b0a5cb77cf1c2e0598b2514d6ce50fb3739`. Unchanged worker and original client independently compared in v5 readback. The server's original authentication, POST /poll, /receipt, and PING/TOOLS command allowlist were not broadened.
- Preloaded exactly one harmless PING (`9d1c28fd-ac55-4175-a7f0-32c71d841b03`) to test that the new phone worker really polls without a separate manual `/client` invocation. Readback from cloud after v5 showed `state=queued`, no exit receipt yet. Do not generate additional stale jobs.
- Public endpoint could not be fetched externally from current audit sandbox (network access/DNS). This is **not** a server-failure proof; native phone GET and field results remain required. `ACTIVE`/source-readback != real Android automatic runtime.

## Current approved files
- `/GPOS/Tool Room/Grandma Hands/Job003/GPOS_S8_Hands_Job003_Worker_v1.sh` — SHA `f35404e43af282f4a0b3fb932d35a4819ea74e4c645e56332fa776fa65b3cb08`.
- `/GPOS/Tool Room/Grandma Hands/Job003/GPOS_S8_Hands_Job003_Bootstrap_v1_FIX01.sh` — **USE THIS**, SHA `0fb274c23eaf963d715071b413639b0a5cb77cf1c2e0598b2514d6ce50fb3739`; supersedes earlier boot candidate v1 with escaped newline.
- `/GPOS/Tool Room/Grandma Hands/Job003/GPOS_S8_Hands_Job003_One_Paste_FIX01.txt` — exactly the Owner copy-button launch command, hash pins the FIX01 bootstrap, no ZIP/app install.
- `/GPOS/Tool Room/Grandma Hands/Job003/test_GPOS_S8_Hands_Job003_FIX01.py`, `test_GPOS_S8_Hands_Job003_One_Paste.py` — proportional disposable local testing. Exact source and test fixtures preserved for audit.
- Original client `/GPOS/Tool Room/Grandma Hands/gpos_s8_hands_client_v1.sh` (or historical Library source) remains unchanged; no claim these files are automatically present in Termux before Owner paste.

## Minimum next Owner action
One paste into already installed Termux, using owner-visible Copy command; no GO typing or screenshots required. The short command downloads `/auto-v1/bootstrap` to a private temporary file, verifies `0fb274c23eaf963d715071b413639b0a5cb77cf1c2e0598b2514d6ce50fb3739` and Bash syntax, executes it. Expected local messages: `JOB003_PIN_OK=client_v1.sh`, `JOB003_PIN_OK=worker_v1.sh`, `JOB003_LOCAL_SETUP=PASS`, plus boot hook state and worker start-request status. This is not a proof of unattended execution by itself.
After Owner paste (may be deferred for hand pain), GPOS should query actual cloud id `9d1c28fd-ac55-4175-a7f0-32c71d841b03` and last_seen. Need state `done` exit 0 + Android9 S8 result for live first automatic poll. If queue remains queued, diagnose no worker/startup before asking for extra tapping. **Do not reboot phone just to prove Boot**, don't install Termux:Boot without explicit separate authorization, don't turn on wake lock by default.

## STOP
A private `~/GPOS/Hands/Auto/STOP` file stops the worker on next loop, and makes staged boot hook exit before background launch. STOP remains available as a simple manual Termux copy command; no broad remote STOP authority granted.

## Stage / whose turn / next
**CURRENT STAGE:** Technical-only Stage 9 cloud delivery completed + Stage 10 local QA PASS; Stage 10 native phone/boot runtime gate OPEN, Stage 15 final closeout HOLD.
**WHOSE TURN:** Owner **only for one genuine phone-side Termux paste whenever physically comfortable**. GPOS has completed code/cloud/test work within tools, no background work ongoing from assistant.
**NEXT:** Independently inspect cloud PING receipt after phone setup; qualify current live worker, then later test idling/reboot only if appropriate. Until native proof: 🟡 phone worker pending, 🟠 unattended reliability open.

## Specialist results / Bone Watch
RIGHT MEMORY/CELLAR BEFORE BUILD (reused exact original client); AUSWEISE (unchanged authentication/allowlist, no new apps); Jenny-Mario-Luigi (transport and boot-seam repair); Dobby/Gertruda (SHA/canonical source); Donkey proportional tests 15/15 via local disposable harness; Source/Evidence/Delivery Fairy **methods** (file provenance, receipts, bounded delivery) employed through available tools but no false claim named Fairy software ran on the S8; Disposable Teen live native host not available, not invented; Jerry caught Owner friction and linebreak-seam; Marusya saved exact supersession. Bone candidate: literal JS string replacement `$'` and literal boot-hook `\\n` can silently corrupt shell-source assembly; require literal-safe callback insertion and a real boot-hook text assertion. No Bone ID/XP.
