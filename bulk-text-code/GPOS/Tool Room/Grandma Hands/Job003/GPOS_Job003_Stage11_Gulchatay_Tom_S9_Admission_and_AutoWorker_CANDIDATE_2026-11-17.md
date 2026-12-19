# GPOS / Grandma Hands Job003 — Stage 11 Gulchatay + Tom security tightening, worker candidate

**Date:** 2026-11-17, America/Toronto. **Durable home:** existing `/GPOS/Tool Room/Grandma Hands/Job003/`. **Class:** LIVE database admission repair with direct poststate proof + SOURCE-ONLY S9 receiver supervisor QA. Does not supersede Stage 10 real remote PPF FIELD PASS. No new security department, UI, factory, phone installation, APK build, or general remote shell.

## Owner meaning
Owner asked GPOS to use existing commands/specialists to prevent mistakes and continue toward no-touch Termux. The existing Gulchatay (authenticate identity separately from action authorization) and Tom (security gate) methods revealed the database still accepted legacy action names on S9 even though the live Core v9 pre-claim guard rejected them. Those rows could strand the receiver queue. This was corrected at the actual DB job-admission boundary; the original Core and other device routes were left unchanged.

## Live implementation and evidence
- Existing Supabase project: `jovkiokgorpwfblcmyce`, `gpos-core` **ACTIVE v9**, SHA256 `f383819d32932a25ff90ec826d8b88dc34f70920de1ae9f15e0e37401bf4a066`; Edge source NOT modified this turn.
- Existing global `gpos_core_jobs_action_check` preserved and still VALIDATED. Added **one additional** validated `gpos_core_s9_tom_admission_check` through database migration `stage11_s9_tom_gulchatay_exact_job_admission_20261117`.
- New narrow rule: for device `core-d881358430718cbea4afcb19` alone, action MUST be `PING` or `PPF_SELF_INSPECT`, and job payload must be exactly empty JSON `{}`. Other devices preserve the existing action rule and original semantics. This is *additional* admission enforcement, not expanded permission.
- Read-only candidate evaluation **10/10 PASS**. Existing three S9 records compatible, zero outstanding. Migration succeeded after exact original constraint, device and three-job baseline checks. Live post-migration `pg_constraint` readback confirmed both action and new S9 constraint VALIDATED.
- Active SQL subtransaction probes: legacy S9 action rejected with expected new CHECK constraint; S9 PPF command-text payload rejected with expected new CHECK constraint; a valid S9 PING insert accepted and intentionally rolled back within its own SQL savepoint. Follow-up count confirmed exactly **3 original S9 jobs**, zero queued/claimed. No fixture job persisted. No repeated real PING or PPF dispatch.
- Core's existing RSA signature verifies the S9 device identity; **native user/chat instruction → TOOL006 cryptographic Owner authorization has NOT been proven**. Distinguish device authentication from Owner's permitted command. A source-only diagnostic or handbook mnemonic is not a live authorization hook.

## Existing worker reuse — locally qualified, not on phone
- Recovered actual original S8 Hands Job003 worker and its S8-only bootstrap/Termux:Boot logic. Reused the design (STOP, private PID lock, stale-lock handling, bounded logs, closed failure) in an **additive S9 candidate**; did NOT copy S8 keys or obsolete client.
- New file `s9_job003_ppf_auto_worker_v01.sh`, **3,873 bytes**, SHA256 `c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448`.
- Validates pinned real S9 original client, Stage 10 `gpos_s9_ppf_selfinspect_v01.py`, and original PPF file before and between sessions. Checks local S9 private key presence but never exports/prints it. Runs **only** the existing bounded `--session` adapter; does not interpret remote shell strings or accept new command types. Stops on malformed result, client error, unsafe paths, suspicious receipts folder or source drift. STOP sentinel, single-worker lock, exact stale-lock recovery, 64KB log rotation and 500 receipt-file limit. It does not create a boot hook, install apps, modify system permissions, or auto-run on publication. No wake-lock configured.
- Test `test_s9_job003_ppf_auto_worker_v01.py`, QA log and JSON receipt saved next to source; **16/16 Linux disposable fixture tests PASS** (positive/negative, pins, STOP, duplicate/stale lock, no overwrite, receipts limit, no boot/install). **Not Android field proof.**
- S9 Termux:Boot package presence and actual reboot/screen-off startup are UNKNOWN. The older S8 `JOB003_BOOT_HOOK=UNAVAILABLE` cannot be transported as S9 proof. Supabase signed source shelf has NOT been updated with this worker. No background worker has started.

## Exact current stage / next authorized move
- 🟢 Stage 8: real remote PING/receipt PASS.
- 🟢 Stage 9: three PPF sources staged on real S9 PASS.
- 🟢 Stage 10: remote S9 Pocket Finger `inspect` and matched cloud receipt PASS.
- 🟢 Stage 11a: Tom/Gulchatay S9 DB job admission repaired and checked with live negative inserts PASS.
- 🟡 Stage 11b: S9 receiver supervisor **source-only** 16/16 PASS; signed delivery and actual S9 operation NOT RUN.
- 🟠 True no-touch startup/reboot/liveness qualification OPEN, no native ChatGPT-to-TOOL006 dispatch hook proven. General allowlisted Termux commands beyond fixed PING/PPF inspect not admitted.
- 🟣 Owner approval and qualified phone startup controls required before creating a boot hook or activating persistent background polling. Froggy v0.2 recipe safety HOLD, native APK baking/signing/install/release remain unchanged.

**NEXT:** Inspect actual S9 Termux:Boot/Android startup capability under a bounded Owner-approved local probe (without asking for repeated ZIP/PY manual courier); if an approved method is present, stage source through existing signed Core channel with hash check and one-time STOP-controlled field test. If absent, show exact missing permission/component, do not invent working persistence. Then extend useful PPF operations one allowlisted recipe at a time with identity/authority and real receipts.

## Crew / Bone Watch
Gulchatay technically separates RSA device identity from action permission. Tom's real effect is a validated S9-only DB constraint; Jerry caught that a rejected-but-queued job can block progress and that recurring manual boot is still a seam. Marusya stores this checkpoint in the current Job003 home; Dobby/Gertruda/Bone Smuggler capture the reusable S9 admission + no-duplicate-worker pattern before dedupe. **No new Bone, XP or automatic character execution asserted.**

### 🦴 BONE WATCH / MINING FINDINGS
Candidate: Server-side pre-claim rejection must be paired with narrow job-insertion admission or old/unauthorized rows can strand the queue. Proved by actual schema gap and live DB repair; dedupe against prior Job003 preclaim/R-014F discoveries. No Bone ID/XP awarded.
