# GPOS Mission Control — Seven Lessons × Mission Pulse: real retrieval and disposable proof

**Date:** 2026-10-28 America/Toronto  
**Mission:** Owner requested applying some of the existing seven GPOS Learning v0.5 lessons to the current Worker2 → Mission Pulse problem and proving something concrete.  
**Status:** **GREEN — 20/20 disposable executable checks**; **YELLOW — proposed source-only contract, not deployed**; **ORANGE — production automatic emission still unproven**; **PURPLE HOLD — no unauthorized production mutation**.  
**Authority:** Existing Front Door v11, governing Current Truth v30, `/GPOS/00_CURRENT/GPOS_MISSION_PULSE_CURRENT.md`, the Oct 28 Worker2 emitter trace, historical Seven Expeditions v0.5 learning receipt. This note is **additive evidence**, not a replacement CURRENT, Owner-approved lesson, automatic cross-chat hook or release instruction.

## In My English
We used our **real recovered Learning Runtime v0.5** to choose lessons for an actual GPOS problem. Its briefing ranked the lesson about **contracts between components** highest, followed by **signals and warnings**, then **checking the age and authority of sources**. We built and executed a throwaway contract that refuses to advertise a Worker2 job as successfully finished until the **right** job result and matching receipt are proven. It caught a material mistake in the previous proposed hook: `/finish` says whether a *queue command* closed, not whether the Factory F1 job itself was successful. The authoritative event is `/lifecycle` with `EXECUTED`, resulting in database state `done` and a matching green receipt.

**No real Worker2 job was replayed, no new Mission Pulse event was inserted, and no production source was patched.**

## Source recovery and actual GPOS Learning v0.5 execution

- Exact existing Library installer `GPOS_INSTALL_LEARNING_RUNTIME_v0.5_CHAT_CATCHER_v0.2_ONECLICK.cmd` inspected **as data only**; the Windows installer was not run.
- Embedded **original Learning Runtime v0.5 ZIP:** 58,216 bytes, SHA-256 `edaf72c3f47351bb388763d7e5e60fe79e0c1be1ba313f7ff1a0a13249e53adc`, extraction/CRC PASS.
- Embedded Chat Catcher v0.2 ZIP: 7,978 bytes, SHA-256 `b403aebe8006b07b7334dc74bd85316c0ed79dcd9c5438d7c83dc2818ad43aee`, CRC PASS; **not invoked** for this job.
- Created **fresh disposable SQLite** via the actual `LearningRuntime` class, then added **seven neutral candidate Experiences reconstructed from the already-verified** `/GPOS/Donkeys_Laboratory/GPOS_LEARNING_V05_EXPEDITIONS_INTEGRATION_2026-10-21.md` record. This is *not* the actual original seven-observation intake database, a live Grandpa install, or automatic capture. Database was discarded after the test.
- Called original `LearningRuntime.mission_brief(...)` for the Worker2 Mission Pulse lifecycle contract. Its top three similar experiences were **(1) Bacterial logic, score 0.2982; (2) Plant electrical signals, 0.2197; (3) Pigeon navigation, 0.0746**. Similarity is a ranking score, not a probability of correctness or independent outcome quality.
- Confirmed **7/7 lessons `PENDING`**, **0 `APPROVED`**; no v0.5 automatic cross-chat routing, new Bone, owner acknowledgement, or GPOS-wide rule asserted. Do not inflate the existing evaluator/holdout counters.

## Corrected real Worker2 contract (critical lesson-5 finding)

Verified deployed existing `factory-f1-worker2` Edge Function **v5** source and live `public.f1_worker2_internal_lifecycle` and `public.f1_worker2_internal_finish` SQL definitions read-only.

| Actual live operation | What it proves | Correct Pulse implication |
|---|---|---|
| `POST /lifecycle`, event `EXECUTED` → RPC returns `{"status":"OK", "job_id":..., "state":"done", ...}` | The RPC changes matching Factory F1 job to `done` and inserts a green receipt for its assigned worker | **Eligible candidate** only after job/receipt readback and identity/currentness tests |
| `POST /lifecycle` → `TERMINAL_NOOP` | Job was already terminal; no new successful lifecycle transition established | **No new success event** |
| `POST /finish` → RPC returns text `OK` or `NOOP` | The Worker2 **queue record** moved to delivered/failed/hold, or was unchanged | **Cannot prove the Factory F1 job succeeded**; don't derive 100% progress |

**Correction to previous October 28 emitter trace:** that report proposed `/lifecycle` **or** `/finish` as potential hooks. The actual RPC definitions establish that `/finish` alone is not sufficient. A future minimal live patch, if separately authorized, should use the authenticated `/lifecycle` post-confirmation result and verified matching receipt instead.

## Concrete disposable tests — 20/20 PASS

Reused **one actual historical, read-only Factory F1 completed-job/receipt pair** as input provenance:
- job `48a6fb96-cdd9-490a-bd52-047080af7b98`, project `CHA_REANIMATION`, job type `organ004_candidate_set_mobile`, worker `worker-002-action-v06`, historical state `done`, completed `2026-10-07 23:29:02.092688+00`;
- receipt `31f38317-f60b-4248-bba3-4d7eb48fbd0b`, `green`, worker matches, receipt timestamp `2026-10-07 23:29:02.069352+00`.

The **real October 7 record is deliberately REFUSED** as a fresh October 28 heartbeat. To exercise a positive fresh-completion path without inventing an actual new job, the test used an **explicitly synthetic timestamp-shifted copy** of those same fields. No external write or new real job was performed.

Targeted checks passed: historical replay refusal; positive fresh *uncommitted candidate* generation; `TERMINAL_NOOP` refusal; `/finish` text `OK` refusal; lifecycle result job-ID mismatch refusal; lifecycle nonterminal state refusal; receipt job-ID mismatch refusal; wrong worker refusal; failed receipt refusal; unconfirmed job state refusal; receipt time/order refusal; same-receipt duplicate skip; stale active signal flagged as `SLACKING` *declaration*; true HOLD preserved; missing signal remains UNKNOWN; `done` remains terminal; fresh `active` remains only a reported state; plus actual v0.5 seven-pending intake, no fake Owner approvals, and original v0.5 relevant-candidate retrieval.

**Local original candidate test source:** `proof_lessons_worker2_v2.py`, SHA-256 `dfda7e9c7cb7035b5f5e442d13d5eaf03e11529785d21562ccb61e32852b1ad6`, Python syntax compile PASS. **Machine receipt:** `worker2_lesson457_disposable_test_receipt.json`, SHA-256 `641128b2eb58343ac9a95feceaa3d25ce0d39f95eb386c669fd7ff3e29924c65`, 20 PASS / 0 FAIL. Both are scratch-only proof assets, **not an app to send to Grandma**.

### What this proves / does NOT prove

**Proven:** original Learning v0.5 source retrieved and executed; seven-pending candidate briefing; actual Worker2 API/RPC distinction; a narrow isolated contract that refuses unsafe or ambiguous input under 20 tests; stale-vs-HOLD signal classification; protection against retroactive fake progress.

**NOT proven:** patched Worker2 source, live end-to-end emitter, idempotency under concurrent real database writes, delivery retries, signed Cockpit HTTP endpoint, Android notification, automatic cross-chat v0.5 activation, a prospective lesson holdout, Owner lesson approval, live Cloud/Grandma source migration. The local `COMMITTED`/`OK` proof input in the final test is derived from the **real `/lifecycle` JSON RPC contract**, not the unrelated `/finish` text return. Local duplicate suppression via a supplied set is **not** a production idempotency guarantee.

## GPOS judgment / crew effects

- **GPOS OPINION 🟢 GREEN** on the isolated three-lesson proof; **🟠 ORANGE** live integration remains absent/unqualified.
- **Ray/TOOL005, Gertruda, Dobby:** recovered the SHA-pinned original Learning Runtime and historical candidates; source currentness distinguished from byte validity.
- **Mario / Lesson 5:** inspected genuine `/lifecycle` and `/finish` RPC behavior; corrected previously proposed integration seam.
- **Donkey / Lesson 4:** executable positives, adversarial negatives, no fabricated heartbeat or signed result.
- **Jerry:** UNKNOWN is not outage, old `active` is not a running process, `/finish OK` is not job completion.
- **Farnsworth method:** actual run receipt 20/20 and Python compile; not a separately executed independent external verifier.
- **Marusya:** this additive durable evidence; preserve the earlier trace as the earlier diagnosis, with this later narrower correction; do not rewrite governing CURRENT.
- **Source Fairy:** not required; original local v0.5 runtime and immutable Library recovery sufficed; no theatrical Fairy invocation.
- **Spike / AUSWEISE:** no live Worker2, database, security policy, KeyGen, app, installer, release, or Owner signer changes.
- **DM OPINION 🟡 YELLOW:** Strong source-backed contract candidate; actual delivery needs a separately approved minimal patch, not a new factory or global lesson deployment.

## NEXT BABY STEP

**GPOS:** If a separate, scoped live trial is authorized, recover exact *current* Worker2 version/source and RPCs again. Apply Lesson 5 at the existing authenticated `/lifecycle` post-confirmation readback; emit at most one true terminal event keyed to the verified receipt via a concurrency-safe existing DB contract; test one disposable Worker2 job for finish, terminal, replay and signed Cockpit view. Keep logs/credentials private, RLS and last-known-good versions preserved. **Do not append a production event just to make the table look alive.**

**OWNER:** Nothing to accept the isolated test. Explicit approval remains necessary before altering a live Edge Function, real job queue, or database policy.

**MARUSYA DELTA:** Historical October 28 trace superseded **only as to sufficiency of `/finish`**; live emitter gap remains. No source/deployed artifact moved or modified. Root archive parked; KeyGen active elsewhere; Actors portfolio deferred.

**BONE WATCH:** The confirmed distinction between a queue-finish acknowledgment and a job-lifecycle result is reusable contract evidence; the seven original lessons remain unpromoted. No Bone or XP awarded. **LAST CALL:** no repeated tests for this specimen.
