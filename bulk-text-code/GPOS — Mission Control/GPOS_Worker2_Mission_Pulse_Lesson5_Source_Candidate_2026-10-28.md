# GPOS Mission Control — Worker2 Mission Pulse Lesson 5 disposable source integration candidate

**Date:** 2026-10-28 America/Toronto  
**Class:** Source-only surgical candidate and Donkey Laboratory evidence; **NOT** a deployment, approved new Learning lesson, cloud release, APK, KeyGen action, database migration, or phone integration.  
**Owner instruction:** “Go” following verified Seven Lessons × Mission Pulse proof. Interpreted as bounded candidate implementation/test, not explicit waiver of existing live deployment/Owner sign-off gates.

## Practical result

An exact two-hunk patch is prepared for the **existing** authenticated Supabase Edge Function `factory-f1-worker2` v5 (status ACTIVE, 347 source lines / 17,054 characters, provider `ezbr_sha256` `a979f0cd44aa57cf9b8442fafb0b179d243f8f83d464a9261d7b809135bcf27f`). The source readback confirmed exactly one insertion site immediately before `Deno.serve` and one `/lifecycle` response site; `/finish`, the existing `authed(req)` gate, RPCs, configuration, and all other handler routes are preserved by the patch. Both insertion anchors were verified against the real v5 source, **not** merely filename search.

**Lesson 5 / Bacterial Contracts:** On a valid *new* `EXECUTED` lifecycle response only, query actual `factory_f1_jobs` and latest `factory_f1_receipts`. Require same job UUID, same assigned worker, `done` state, green receipt, `details.event=EXECUTED`, exact command ID and credible completion/receipt timing. `/finish OK` and `TERMINAL_NOOP` cannot create a new job-completion claim.

**Lesson 4 / Plant Signals:** Reject historical job timestamps and contradictory clocks; preserve an explicit `HOLD_*` visibility failure rather than quietly presenting stale evidence as a running job. This first slice deliberately emits only `done` (100% of the completed job); it does **not** yet provide STARTED/ACTIVE heartbeat coverage or proper terminal FAILED/HOLD Pulse projection.

**Lesson 6 / Pigeon Cues:** Exact source/version readback and actual RPC/table contracts, not agreement among outdated historical source copies. The historical October 7 job+green receipt were used as read-only field-shape evidence, with timestamps **synthetically shifted only in local fixtures**. No historical completion was replayed into the live Pulse table.

## Existing road and modification boundaries

`WORKER2 /lifecycle (existing authentication) → f1_worker2_internal_lifecycle RPC → committed job/receipt → newly proposed helper readback → append-only gpos_mission_events insertion → return original RPC payload plus supplemental mission_pulse status`.

- Original `/finish` queue-close endpoint untouched. Existing service role and RLS contracts preserved; no public write/API or new department.
- Proposed `event_id` equals independently verified `factory_f1_receipts.receipt_id`. Live `gpos_mission_events_pkey` is a unique index on `event_id`. This offers at-most-once even for competing insert attempts; collision only accepted as an identical mission/source/receipt identity. **This is not an exactly-once delivery guarantee.**
- Pulse failure reports `HOLD_PULSE_INSERT_FAILED`, `HOLD_PULSE_TRANSPORT_EXCEPTION`, or a precise contract HOLD, without changing the job's already-committed result. Client visibility of that supplemental status and durable retry/reconciliation are NOT verified.
- Job/project/task metadata are read from existing trusted database rows rather than submitted client progress. Freshness guard allows 15 seconds future skew and up to 120 seconds after successful job completion.

## Actually executed checks — 26/26 PASS

1. Compiled isolated original TypeScript helper with the installed TypeScript compiler, target ES2022, CommonJS emission. Local tests executed using Node v22 and an **in-memory simulated DB** (not a real Supabase sandbox).
2. Positive validated completion specimen and exact event UUID/receipt reference/100% terminal evidence.
3. Negative controls: STARTED/ACTIVE/HOLD/FAILED cannot claim success; queue `/finish` text `OK` is not job proof; lifecycle `TERMINAL_NOOP`, wrong job ID or running state rejected; job or receipt worker mismatch, bad state, failed receipt, incorrect command/event or job ID rejected.
4. Historical 2026-10-07 completion rejected as fresh event; contradictory or missing completion timestamps, unknown metadata, missing request identity rejected.
5. Failed database insert and read exceptions return HOLD without altering the job fixture; unrelated event UUID collision remains HOLD; exact duplicate returns `ALREADY_EMITTED`.
6. 8 simultaneous simulated attempts using one receipt UUID resulted in one `EMITTED`, seven `ALREADY_EMITTED`, one event in the simulated store. Real Postgres concurrency **NOT** independently exercised; the existing live primary key was separately confirmed read-only.
7. Generated unified patch applies **cleanly to an exact-anchor surrogate fixture**, reproducing the expected candidate excerpt byte for byte; this does not constitute compilation/installation of the complete live 347-line service.

**Machine receipt:** 26 tests, 26 passed, 0 failed.

| Candidate artifact | Bytes | SHA-256 |
|---|---:|---|
| `GPOS_Worker2_Mission_Pulse_Lesson5_Source_Only.patch` | 5520 | `ad5eda4b8d96029ce8bd05f3e4910c9fc23eb1dd9a8d2e31e1e6905fb0c1f2c4` |
| `pulse_contract.ts` | 4583 | `a3eebe76580f9497b21c5a70917c3d5cdc257eb63d0681809a239e5930e08a15` |
| `test_pulse_contract.cjs` | 5919 | `3bd4748d4e8c93930b9a0d3b804b891f3240299f81104266e8da0d193629bbae` |
| `test_results.json` | 3488 | `08f70e86f296e9607b4ecfbb1b98370332b2980da73f709d11727138e802b442` |

## Live data/source preflight facts

- Existing Supabase project: `GPOS Grandma Relay`, ref `jovkiokgorpwfblcmyce` — no new project, table or function.
- Live `factory-f1-worker2` v5 still ACTIVE. Existing `f1_worker2_internal_lifecycle` returns JSON and inserts green receipts upon true EXECUTED, while `_finish` returns text about the queue. Neither currently writes `gpos_mission_events`.
- Historical read-only specimen: job `48a6fb96-cdd9-490a-bd52-047080af7b98`, receipt `31f38317-f60b-4248-bba3-4d7eb48fbd0b`, worker `worker-002-action-v06`, receipt details `event=EXECUTED` and correlated command. Actual finished `2026-10-07`; no Oct 28 event was fabricated for that job. The receipt UUID was not already used as a Pulse event at preflight.

## Honest limits / required production gate

**GREEN:** source identity and source patch anchors; isolated TypeScript syntax and 26 local contract checks; negative and duplicate simulated behavior; real DB unique-index existence.

**YELLOW:** candidate not compiled as a complete Deno Edge Function, not exercised against a live disposable Worker2 queue/job, no authenticated Cockpit HTTP/phone test, no Postgres concurrency/retry fault test, and only successful terminal completion currently covered. **No durable delivery retry exists in this candidate:** if the Pulse append fails after a confirmed job completion, the future lifecycle RPC may return `TERMINAL_NOOP`, correctly preventing a false second completion but leaving the event absent. This failure must be designed and qualified before treating the road as fully reliable.

**ORANGE:** routine automatic Worker2 emission remains absent from the deployed service. This patch is a **candidate**, not an operating production feed.

**PURPLE HOLD:** any live Edge Function deployment, database schema/role/RLS change, real disposable Worker2 job insertion, phone update/install, KeyGen modification, signer/release or permanent-key action. No live code/DB/event mutations were performed in this turn.

**NEXT GPOS ACTION:** before any deployment, address the missed-emission-on-write-failure replay/reconciliation seam within existing contracts, then run one bounded, Owner-authorized end-to-end Disposable Teen with signed request, real job/receipt, replay, and Cockpit readback. Compare v5 provider hash again, preserve rollback source, and request the specific Owner production-change approval. Do not perform a full seven-lesson retest or bootstrap a new monitoring service.

**OWNER ACTION:** review the source-only outcome; a **specific go-live approval** is still required, because a bare “Go” was not treated as permission to change existing live cloud code/queue.

## Crew / commands / Marusya / Bone Watch

**GPOS OPINION 🟢 GREEN source-only engineering / 🟡 YELLOW operational readiness.**  
**Jenny/Factory:** one narrow patch to existing Worker2 service, no replacement factory.  
**Mario/UFO route:** existing authentication → lifecycle RPC → job/receipt → Pulse contract, with `/finish` explicitly excluded.  
**Gertruda/Dobby/Ray / RIGHT MEMORY / AUSWEISE / CELLAR BEFORE BUILD:** historical 20/20 lesson source distinguished from current deployed v5 and actual SQL schema.  
**Donkey / Farnsworth method:** actual local Node/TypeScript tests, negative/replay/duplicate checks and independent index look-up; no autonomous external Donkey/Farnsworth actor/executable asserted.  
**Jerry:** surfaced fault-visibility gap, truthful percent, stale-history risk and operational arrival; no false UI PASS.  
**Chef / PUMPKIN / LAST CALL:** stop after one candidate and focused checks, not endless repetition.  
**Spike:** no deployment, keys, app or protected original touched.  
**Marusya:** this additive Lab checkpoint, no authority supersession. Learning v0.5 Lessons 4, 5, 6 remain **PENDING**, no lesson approval, Bone promotion or XP.  
**DM OPINION 🟡 YELLOW:** useful engineering reduction of risk; integrate only after delivery-retry design and a real scoped field trial.

**BONE WATCH / MINING FINDINGS:** reusable candidate: evidence-backed post-commit event emission needs both receipt-bound idempotency **and** failure recovery; at-most-once without reconciliation can silently omit notifications. No new Bone or XP awarded.
