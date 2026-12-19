# GPOS — Grandma Hands / Job003 | S9 Stage 5 Core Action Constraint HOLD

**Date:** 2026-11-16 America/Toronto. **Home:** Existing `/GPOS/Tool Room/Grandma Hands/Job003/`. **Evidence:** Connected GPOS Supabase `jovkiokgorpwfblcmyce` read-only database checks and one owner-authorized conditional `PING` insertion attempt. No phone actions and no worker start.

## Owner scope
Owner authorized exactly one `PING` job with `{}` payload for S9 device `core-d881358430718cbea4afcb19`, only if no queued or claimed jobs existed; read back actual job ID and state; no other devices, no worker or job execution.

## Preflight proof
- `gpos_core_devices`: exact S9 ID `core-d881358430718cbea4afcb19`, enabled `true`, public-key SHA-256 `d881358430718cbea4afcb19d4c182854f5062d96d07677a85116999df01aa8e`.
- `gpos_core_jobs`: no existing rows for S9 before insertion. Existing `id` defaults to `gen_random_uuid()`, `payload` defaults `{}`, `state` defaults `queued`.

## Actual attempted operation and error
One SQL `INSERT ... SELECT` guarded on S9 enabled and exact public-key fingerprint, and absence of queued/claimed jobs; requested `device_id=S9`, `action='PING'`, `payload='{}'::jsonb`, `state='queued'`.

Postgres rejected the statement with **SQLSTATE 23514**: `new row for relation "gpos_core_jobs" violates check constraint "gpos_core_jobs_action_check"`. No row was committed.

Read-only follow-up retrieved the live constraint:

`CHECK ((action = ANY (ARRAY['FINGER_PHONE_LOOP'::text, 'FINGER_RETURN_CHATGPT'::text, 'UPDATE_CHECK'::text])))`

Also `gpos_core_jobs_state_check` permits `queued, claimed, done, failed, cancelled`. Readback confirmed **zero S9 jobs** after rejection and S9 identity still enabled. The client allowlist in S9 source-only candidate is only `PING` and `TOOLS`, hence it would not execute any of the current Core-accepted actions.

## Correct action / gates
- **STOP**: do not convert `PING` into an unrelated permitted action, loosen/remove the constraint, enqueue an `UPDATE_CHECK`, deploy a new function, or run `--poll-once` as a workaround.
- **KEEP**: S9 signed source-delivery PASS and private receiver staging PASS; existing Core v3, S8 Job003/LKG and existing device keys untouched.
- **NEXT — GPOS/DB & QA**: prepare a bounded candidate to reconcile the Core allowed actions with the restricted S9 Hands action vocabulary, using a device-specific admission rule and tests that older devices remain unchanged. Review the server-side `/poll` claim-before-admission seam. No schema mutation without separate explicit Owner GO.
- **NEXT — Owner**: approve or HOLD that specific database-contract repair when reviewed. The intended eventual one-time phone command (NOT YET TO RUN) is `python "$HOME/GPOS/Hands/s9_job003_core_client_v01.py" --poll-once`, only after one permissible queued PING is confirmed.
- **Receipt gate**: after a legitimate enqueue, Owner initiates the one-shot receiver; GPOS checks the same ID as `done` and actual matching `PING` result. Do not promote Stage 5 until verified.

## Status / continuity
Heartbeats unchanged: **Stage 4 of 6 GREEN (67%)**, Stage 5 🟠 HOLD, Stage 6 🟣 HOLD. S9 Core authorized, source shelf signed field PASS, private receiver source staged; no automatic receiver or queued job.

**Jerry:** no misleading claim of Stage 5 passed merely because the schema guard worked. **Marusya:** preserve this as additive Job003 checkpoint; original cases stand. **Dobby/Gertruda/Bone Smuggler:** candidate reusable action-vocabulary mismatch at authenticated producer/consumer boundary; appraisal/dedupe only, no fabricated Bone or XP.
