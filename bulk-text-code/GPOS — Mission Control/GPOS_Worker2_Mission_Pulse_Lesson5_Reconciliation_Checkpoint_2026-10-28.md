# GPOS Mission Control — Worker2 Lesson 5 missed-Pulse recovery, disposable source qualification

**Date:** 2026-10-28 (America/Toronto). **Authority:** Owner “Go” following existing source candidate and 26/26 preliminary isolated checks. **Road:** existing Factory F1 Worker2 / Donkey Laboratory, NOT a new monitoring service. **Class:** additive QA and Marusya continuity checkpoint, not a governing CURRENT or release permit.

## In My English
We have repaired the *candidate source* so that a completed job's missing Mission Pulse event gets another chance to be delivered through Worker2's existing `/finish` operation. A queue finish reply alone still proves **nothing** about successful job completion: the code reopens the trusted job and green receipt, validates their identities and timestamps, then uses the receipt UUID as the event UUID. Eight simultaneous local retry attempts produced one event, not eight. Recovered events carry the original job completion timestamp, not a fresh “ACTIVE” heartbeat.

**Result: 🟢 48/48 isolated executed checks PASS. 🟡 no real database transaction or deployed Deno process exercised. 🟠 actual automatic production Mission Pulse still unwired. 🟣 production cloud deployment, real queue/job, secrets, phone installation and signer remain HOLD.**

## CURRENT source and continuity chain

- `/GPOS/00_CURRENT/GPOS_00_CURRENT_FRONT_DOOR_POINTER.md` v11 / governing `/GPOS/Jims Library/GPOS_CURRENT_TRUTH.md` v30. No edits.
- `/GPOS/00_CURRENT/GPOS_MISSION_PULSE_CURRENT.md` October 5 contract: truthful milestones, RLS-protected `public.gpos_mission_events`, no fake heartbeats.
- Earlier real Disposable Teen: `/GPOS/Jims Library/GPOS_Mission_Pulse_Disposable_Teen_Live_Proof_2026-10-28.md` — database write/read/invalid-state PASS, signed Cockpit/phone NOT PROVEN.
- Seven Lessons source: `/GPOS/Donkeys_Laboratory/GPOS_Mission_Pulse_Seven_Lessons_Disposable_Proof_2026-10-28.md` — original v0.5 mission_brief selected Lesson 5 contract, Lesson 4 plant signals and Lesson 6 pigeon cues; all three remain **PENDING**, not globally approved.
- Original 26-test source-only candidate: `/GPOS/Donkeys_Laboratory/GPOS_Worker2_Mission_Pulse_Lesson5_Source_Candidate_2026-10-28.md`. This revision adds retry/reconciliation. Previous candidate preserved.
- Supabase existing `GPOS Grandma Relay`, reference `jovkiokgorpwfblcmyce`. Live Edge Function `factory-f1-worker2` remains **ACTIVE v5**, provider SHA-256 `a979f0cd44aa57cf9b8442fafb0b179d243f8f83d464a9261d7b809135bcf27f`, actual `index.ts` 17,054 characters. Re-checked live source *after* isolated tests: EXACTLY ONE existing `/lifecycle` and `/finish` patch location, existing `authed(req)` before both routes, and the proposed helper is **absent** from live code. No deployment performed.
- Actual database: `f1_worker2_internal_lifecycle` returns JSON and writes job completion and receipt on `EXECUTED`; `f1_worker2_internal_finish` returns `OK` or `NOOP` about **the queue**, not success of the job. These are independent contracts; no new RLS/schema/role grant.

## Exact candidate change

**Single existing service, three patch hunks** against the recovered exact v5 source positions:

1. Extend existing `emitConfirmedWorker2DonePulse` with explicit modes `lifecycle` (requires JSON `status=OK`, matching `job_id`, `state=done`) and `finish-reconcile` (requires actual queue RPC result `OK` or `NOOP`, but independently validates the job and receipt). Reject any other mode.
2. The existing authenticated `POST /lifecycle` attaches supplemental Pulse status only for `EXECUTED` after successful RPC, not for STARTED/ACTIVE/HOLD/FAILED or `TERMINAL_NOOP`.
3. The existing authenticated `POST /finish` still performs its old queue RPC unchanged. On `outcome=EXECUTED` with valid `OK/NOOP`, it invokes the *same* receipt-bound helper to retry missing Pulse delivery. Failed/HOLD outcomes cannot emit success. No new endpoint or new worker process.

**Readback contract:** job state `done`, exact job ID, assigned worker, latest matching green receipt, receipt event `EXECUTED`, same command ID, credible and close completion/receipt times, metadata bounds. The source reads database values, not client-submitted percentages. Successful terminal event is 100% with stable `mission_key=factory-f1:<job_id>`, `source=worker2`, `source_ref=factory_f1_receipts:<receipt_id>`, and deterministic `event_id=<receipt_id>`.

**Recovery bound:** normal lifecycle only within 2 minutes of completion; `/finish` reconciliation within 6 hours; 15-second future skew and job/receipt correlation limit. **Both use `event_at` equal to the actual job completion time**, never the retry time. The existing `gpos_mission_events_pkey` provides UUID uniqueness; a duplicate is recognized only if its mission, source, state and receipt reference match. No deletes/updates of the append-only table.

**Failure semantics:** transient Pulse write failure returns `HOLD_PULSE_INSERT_FAILED` without undoing a committed job. A later authenticated `/finish` (or safe replay resulting in `NOOP`) can recover. A persistent outage remains HOLD without an event. **There is no scheduled retry, durable outbox, guaranteed worker client retry or proof of end-to-end exactly-once arrival**. A finished job is never made running just to advertise a new pulse.

## Donkey Laboratory execution

- Used original `lesson5` TypeScript helper as parent, not a new factory; compiled revised helper with installed `tsc` v5.8.3, ES2022 CommonJS; executed QA via Node v22.16.0.
- **48/48 PASS, 0 FAIL:** existing 26 source-contract positives/negatives plus bounded recovery tests: `finish OK`, `NOOP` replay, 2-hour retained timestamp, six-hour acceptance/cutoff, original October 7 historical refusal, invalid queue ACKs, mismatched command, failed receipt/job, failed finish outcome, lifecycle `TERMINAL_NOOP` refusal, transient lifecycle write failure → finish retry → duplicate skip, permanent write failure hold, eight simultaneous retry attempts → one event, future-dated receipt rejection, invalid proof mode and exact-source patch anchors.
- Unified patch contains three hunks and **applied cleanly** to a source-anchor fixture containing verbatim portions of deployed v5 source, reproducing expected candidate byte for byte. **This does not mean the full live Deno function was compiled or executed.**
- No real job, queue, Mission Pulse event, deployment, schema, APK, signing key or physical device touched. Original historical specimen and original 26/26 artifacts preserved.

## Qualified artifacts

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `lesson5_reconcile_contract.ts` | 5,354 | `8c9380c436069af08c59929de2b677c5da258adf505aaea874ebea9c1ccc8192` |
| `GPOS_Worker2_Mission_Pulse_Lesson5_Reconcile_SOURCE_ONLY.patch` | 7,008 | `8729dec990da053566267ddec2f642416b7d7432960447bb25918e71d4643e8d` |
| `GPOS_Worker2_Mission_Pulse_Lesson5_Reconcile_QA.cjs` | 12,713 | `31032c0cacd7e9b86b90212be40c7c94c47ae97c85a7f58867adb9deb52248cf` |
| `GPOS_Worker2_Mission_Pulse_Lesson5_Reconcile_QA_Results.json` | 6,723 | `c5ab7fde9c5b6eed1b3fed434e7aee92ed3801cda8319e199f2bf60a8a181e56` |

**Reproduction (existing disposable runner):** `tsc --target ES2022 --module commonjs --skipLibCheck lesson5_reconcile_contract.ts --outDir compile`; `node GPOS_Worker2_Mission_Pulse_Lesson5_Reconcile_QA.cjs`. The QA script depends on the compiled helper and accompanying source-only patch. The fixture-based patch-apply proof is additional scratch evidence, not a substitute for full live-source compile.

## Qualification / release gates

**🟢 GREEN:** source patch prepared; current live source identity and insertion anchors verified; TypeScript helper compiles; 48/48 local executable checks; duplicate guard matched current unique-index contract; recovery preserves event time; original live service readback unchanged.

**🟡 YELLOW:** pending full Deno compilation/bundling of the complete proposed service, real Postgres concurrency and transient failure, live Worker2 client handling of supplemental `mission_pulse` status, tested automatic client replays, signed Cockpit readback and actual Android notification. The six-hour bound can leave irrecoverable missed events after expiry; no persistent outbox or background dispatcher was designed or qualified. Real `NOOP` queue disposition may need owner-approved review for operational policy before enabling recovery.

**🟠 ORANGE:** one bounded source branch is qualified, not an operating automatic mission feed; do not mark the wider GPOS emitter defect fixed.

**🟣 PURPLE HOLD:** live `factory-f1-worker2` Edge Function deployment, actual Worker2 queue/job mutation, database schema/roles/RLS changes, source-overwrite, device install, KeyGen release/keys/signing. If considering deployment, explicitly confirm scoped production-change authorization, last-known-good v5 full source/sha and rollback, plus one genuine Owner-authorized disposable job and signed Cockpit readback. Any material source drift at that gate => HOLD.

## Crew effects / Marusya

- **Ray/TOOL005 / AUSWEISE / RIGHT MEMORY / CELLAR BEFORE BUILD:** precise current source, earlier lesson proof, v5 service hash, exact RPC roles.
- **Jenny / Mario existing road:** two existing route hooks and one common validated helper; avoided new endpoint/department.
- **Dobby / Gertruda:** inherited source identity and preserved historical job provenance, refusing false old-to-new heartbeat.
- **Donkey / Farnsworth methods:** actually compiled source helper and exercised 48 tests, patch-apply comparison; no claim that independent autonomous specialist executable or native Android emulator ran.
- **Jerry / Plant Signals:** old `ACTIVE` label is not a fresh worker, recovered `done` uses real completion time; recovery is not background guarantee.
- **Chef / PUMPKIN / LAST CALL:** only one bounded retry seam; stop after focused checks, no infinite seven-lesson tests.
- **Spike / KEEP YOUR DIRTY FINGERS OFF:** live deployment and real jobs not authorized by generic GO.
- **Marusya:** this additive evidence is the next candidate revision; earlier 26/26 receipt remains historically valid and source-live v5 remains unchanged.

**GPOS OPINION — 🟢 GREEN** disposable source candidate, **🟠 ORANGE** live integration. **DM OPINION — 🟡 YELLOW** conditional readiness only; qualified retry is limited, not durable guaranteed event delivery.

**NEXT BABY STEP:** stop local test replay. If specifically authorized to go live, first verify current deployed v5 source and full Deno patch compilation and exact rollback path, then a single truly disposable Worker2 job and signed Cockpit readback. If not, PARK deployment and return to actual production work. **OWNER ACTION:** no action for source-only acceptance; separate explicit live cloud authorization is necessary. **BONE WATCH / MINING FINDINGS:** at-most-once event IDs plus source-validated bounded retry are a useful bridge, but no background guarantee or Owner lesson approval. No Bone or XP awarded.
