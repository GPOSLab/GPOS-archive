# GPOS — Grandma Hands Job003 | S9 Stage 5 PING QUEUED (Marusya)

**Observed:** 2026-11-16, America/Toronto (EST); Supabase timestamps UTC. **Home:** existing GPOS / Tool Room / Grandma Hands / Job003. **Classification:** live database schema repair, single-job enqueue and independently verified readback; **no device execution**. This supersedes the earlier PING constraint HOLD only as to *database action admission*, not as to real job execution or automation.

## Owner GO boundary
Owner authorized repairing only `public.gpos_core_jobs` CHECK action constraint to permit `PING` for exact S9 device `core-d881358430718cbea4afcb19`, retaining all previously allowed actions for all devices and denying PING for other devices; then enqueue exactly one empty-payload PING after checking queue. No worker/phone execution, polling, source/signer or other-device changes. Stop on blocker.

## Preflight / observed original
- Existing `gpos_core_jobs_action_check` validated: `CHECK ((action = ANY (ARRAY['FINGER_PHONE_LOOP'::text, 'FINGER_RETURN_CHATGPT'::text, 'UPDATE_CHECK'::text])))`.
- Existing other constraints preserved: primary key, device foreign key, state check; no custom triggers on `gpos_core_jobs`; no jobs existed in target device queue.
- S9 registration enabled; public-key fingerprint exactly `d881358430718cbea4afcb19d4c182854f5062d96d07677a85116999df01aa8e`.
- Existing Core v3 `/poll` claims a queued job; `/receipt` accepts signed result. Staged S9 receiver source is pinned at SHA-256 `003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799`, recognizes only `PING` and `TOOLS` with empty dict payload. No phone launch.
- Earlier PING insert rejected by old constraint; failed statement left no row.

## Executed constrained repair
- Supabase `apply_migration` succeeded: `s9_hands_job003_device_scoped_ping_action_20261116`.
- The migration contained hard preconditions for the *exact old validated constraint*, exact enabled S9 identity+public-key hash, and no existing queued/claimed S9 jobs; then atomically replaced only the action check under the same name.
- Verified new **validated** constraint exactly: `CHECK (((action = ANY (ARRAY['FINGER_PHONE_LOOP'::text, 'FINGER_RETURN_CHATGPT'::text, 'UPDATE_CHECK'::text])) OR ((device_id = 'core-d881358430718cbea4afcb19'::text) AND (action = 'PING'::text))))`.
- Read-only simulated permission truth-table: S9 PING true; other device PING false; all 3 original actions true for other device; S9 SHELL false. This is check-expression logic, not a real negative insertion trial.

## Exactly one authorized job
- Conditional `INSERT` selected only exact enabled S9 identity and validated constraint and required no conflicting queued/claimed jobs. One returned row.
- **Job ID:** `16077610-e0b0-4dc3-b6b3-ad7d8f212ab6`.
- **Device:** `core-d881358430718cbea4afcb19`.
- **Action:** `PING`.
- **Payload:** `{}` (empty JSON object).
- **State:** `queued`; `created_at=2026-11-16 05:09:10.838375+00`.
- `claimed_at=NULL`, `completed_at=NULL`, `result=NULL`, `error_text=NULL`.
- Independent SQL SELECT confirms exactly 1 S9 job, 1 queued, 0 claimed, and readback of same ID and state. No other device rows were updated by this operation.

## Current stage, owner, next
- Overall Grandma 4/6 = 67%; stages 1–4 GREEN; stage 5 YELLOW (queued, not executed); stage 6 PURPLE HOLD.
- **WHOSE TURN:** Owner controls the next physical phone action; no phone command executed under this GO. A separate authorization may permit one-time native `python "$HOME/GPOS/Hands/s9_job003_core_client_v01.py" --poll-once`. Verify local pinned source and exact job ID/receipt after that test. This script claims a job when polling; do not run now without authorized next step.
- **GPOS NEXT:** After Owner authorizes and performs one one-shot local run, independently read back the same job `done`, exact receipt and relevant contact. Do not set up a background loop/boot, enable arbitrary shell, or fabricate autonomous command execution.
- **Unresolved:** live phone job claim/receipt, Core identity-to-client field integration, TOOL006 dispatch. Keep S8 LKG and protected source/signer untouched.

## Specialist/learning
Jerry: combined heartbeat + exact work order + whose-turn and no couriers. Marusya: one canonical additive Job003 checkpoint; no transcript noise. Dobby/Gertruda/Bone Smuggler: candidate reusable pattern 'device-scoped allowlist extension guarded by exact old constraint and readback'; also persistent client/server action drift, for existing Bone appraisal. No invented Bone IDs/XP.

### BONE WATCH / MINING FINDINGS
Verified database action drift between Core and S9 Hands. Repaired through a gated, narrowly scoped CHECK addition preserving prior actions, followed by a single conditional insert; queued state independently verified. Field execution remains unproven.
