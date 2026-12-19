# GPOS — Grandma's Hands / Job003 | Stage 12D exact remote disk-status admission GATE CARD

**Prepared:** 2026-11-18 America/Toronto. **Home:** existing `/GPOS/Tool Room/Grandma Hands/Job003/`.  
**Classification:** READ-ONLY LIVE SOURCE REVIEW + SOURCE-ONLY PATCH CANDIDATE, NOT a cloud migration/deployment, new job, S9 worker start, authenticated ChatGPT ingress, or build/release approval.

## My English / precise goal
The real S9 executed existing PPF v0.1 fixed `df -k .` disk status locally in Stage12C and printed an actual read-only result. Next, let a specifically authorized ChatGPT/Supabase management operation submit **one exact S9 `PPF_DISK_STATUS` job with `{}`** after the Owner starts a strictly bounded receiver session, and verify that **the same job ID** appears in Core's completed receipt. The goal is **no per-job Termux courier**; it does not imply permanent automatic chat-to-TOOL006 authentication or long-lived worker.

## Existing live inputs (inspected)
- Current `gpos-core` **ACTIVE v11**, SHA-256 `bb84991c3b98facaceb4dde50419cf13caba0c8c43f3ef04a622ac0869705a06` (connected Edge source read). Single `index.ts` source.
- Exact signed S9 identity `core-d881358430718cbea4afcb19`, existing RSA/nonce authenticated `/poll` and `/receipt` transport unchanged.
- S9 source v02 handler `gpos_s9_ppf_selfinspect_v02.py`, size 14091 and SHA256 `200cd3515576380bc65dc0ffa88e61302e5acf95b275d2ebe3a3b926ea3bd10d`; S9 v02 worker `s9_job003_ppf_auto_worker_v02.sh`, size 3873 and SHA256 `074c642aff518884af452c1cbe89a7428c94a721eae881f0dfb785e133e49e49`. Previous Stage12B actual S9 source staging and Stage12C physical PPF disk-status field proof are separate GREENs.
- `gpos_tool006_owner_intent_guard.py` is a *fail-closed source-only* guard (`HOLD_UNAUTHENTICATED_ORIGIN`); it cannot authorize jobs itself. Connected Supabase management access is distinct from native authenticated Owner-message ingress.
- At 2026-11-18 05:27:03.698359 UTC read-only Core query returned 3 historical S9 jobs, none outstanding. Never enqueue a job before receiver readiness and exact approval.

## Minimal server/DB proposed change — NOT EXECUTED

1. After exact Owner cloud/action-admission gate, **source-readback/check version first**. In the original v11 `index.ts` pre-claim `gposS9PpfInspectPreClaim`, replace exactly one line:

```diff
-if(job.action!=='PING' && job.action!=='PPF_SELF_INSPECT') return false;
+if(job.action!=='PING' && job.action!=='PPF_SELF_INSPECT' && job.action!=='PPF_DISK_STATUS') return false;
```

No other source changes, including `/register`, signed GET shelves, request authentication, replay nonces, `/poll` claim, `/receipt`, other-device action path, response semantics, or existing worker/PPF bytes. Reconstructing the exact v11 bytes by reversing that one line is required. Preserve v11 digest and a separately read-back v12 digest if eventually deployed. **Do not deploy from reconstructed/minimal pseudo-source**; patch the actual read-back full source with version precondition.

2. Only after exact secure Core approval and a separately reviewed migration, expand **both** existing validated constraints on `public.gpos_core_jobs` for this sole S9 identity, adding `PPF_DISK_STATUS` to the currently allowed `PING`/`PPF_SELF_INSPECT` actions, still requiring `payload = '{}'::jsonb` and a non-null payload. Preserve unrelated original action families and their existing rules exactly; never use a generalized `LIKE`, wildcard, arbitrary command, JSON script, or cross-device allowance. Keep DB and pre-claim guard synchronized, inspect active migration state and rejected negatives. Prefer ordered fail-closed staging: version-controlled Edge pre-claim expansion *first*, DB gate *second*; if DB gate is not ready, the command remains blocked. Use a transactional, validated migration and exact rollback plan; read back both constraints.

3. Pre-admission negative QA requirements: S9 `PING` `{}` admitted; S9 `PPF_SELF_INSPECT` `{}` admitted; new S9 `PPF_DISK_STATUS` `{}` admitted; new action with nonempty payload rejected; arbitrary shell rejected; other-device disk action rejected; existing other-device action family unchanged; invalid/stale/claimed jobs rejected at worker. In the just-performed isolated assistant-side **predicate model only**, 8/8 comparison cases matched expectations, and the exact single-line source replacement was unique and reversible. **Those checks are not a deployment test, full Edge source compilation, full DB migration validation, or phone evidence.**

## Real supervised phone test after secure admission
- Use an **exact versioned, hash-pinned foreground/bounded v02 receiver launcher** with the old S9 STOP present and mode 0600 at admission, no LOCK or OWNER_BOOT_ENABLE, no persistent boot activation. It must explicitly and narrowly remove STOP only for this authorized trial, arm an independent best-effort shutdown/watchdog, restore STOP after the window, verify worker exit and unchanged protected files, and report FAIL/HOLD honestly if Android kills the supervisor. Do **not** invoke the v02 `--session` directly while STOP is present: that handler does not itself inspect STOP. Reuse the earlier Stage11B proven supervised-control pattern, but point to **v02** and check its new pinned hashes rather than bypassing the guard.
- Owner pastes only this supervised startup command once. After an observed `WORKER_STARTED` receipt, assistant performs one Owner-authorized Supabase job submission for `PPF_DISK_STATUS` and `{}` with a fresh UUIDv4 and S9 device ID. The command includes NO remote shell text. Cloud admission and target receiver must be active simultaneously; do not queue a stale job in advance.
- Verify Core claim and `done` state, source action, S9 device identity, matching job ID, valid PPF disk fields and SHA receipt, no phone build/sign/install, and no outstanding jobs. Then STOP present, ENABLE absent, LOCK absent, worker stopped: require actual S9 evidence. Count as **one supervised remote Core→S9 job FIELD PASS**, NOT native ChatGPT→TOOL006 automatic ingress.
- Afterwards return to the original TOOL006 work card: how the current connected management action could feed a verified, separately authenticated Owner-purpose admission path without an unrestricted bot or guessing identity from chat text. Live cross-chat first-pass routing remains open until a distinct proof.

## Current disposition and Owner gates
🟢 Stage12C actual S9 local proof preserved; exact current Edge/DB/read-only inspection completed.  
🟡 Single-line allowlist candidate + 8/8 isolated model cases; source-only—not ready to deploy on that evidence alone.  
🟠 No automatic Owner-chat→TOOL006 authenticated ingress or fully automatic receiver.  
🟣 **HOLD:** No `PPF_DISK_STATUS` Core deployment, DB admission mutation, new job, STOP removal, worker start, boot activation or protected Froggy/Lil Baker action without separate exact scoped authorization and applicable tool QA/receipts. User's general instruction to progress permits source engineering and checkpointing, not silently breaking historical protected gates.

## Crew/return
Mario/Luigi traced exact pre-claim and S9 v02 worker; Tom/Gulchatay exact DB/device/payload admission; Jerry identified STOP-bypass trap in bare `--session`, no more manual per-job source courier; Farnsworth distinguishes predicate simulation/local device/remote same-job result; Dobby/Gertruda preserved originals; Marusya saves this as ADDITIVE candidate in Job003. No independent characters/Ant Farm agents fired. The `gpos-core` function and DB remain unchanged by this card.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: a prequalified local operation becomes a remote-capable command only with matching **device-specific dual admission + authenticated delivery + bounded local worker + same-job receipt + protected STOP restoration**. Identify an otherwise easy STOP-bypass when running a handler directly; appraise/dedupe in existing Bone route. No Bone/XP awarded.
