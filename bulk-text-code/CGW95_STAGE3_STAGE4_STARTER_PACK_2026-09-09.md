# 🏛️ CGW95 — STAGE 3 → STAGE 4 STARTER PACK
**Date:** 2026-09-09  
**Status:** 🟡 PREPARED / OWNER REVIEW + LAPTOP PROOF REQUIRED  
**Scope:** Physical Workbench → Beerlicity Rebaseline  
**Mode:** Read-only preparation completed; no GitHub/Supabase/live writes performed.

> **SMALL ENOUGH TO FINISH. DEEP ENOUGH TO BE MONUMENTAL.**

---

## 1. 🧭 CURRENT POSITION

### Master Map
- **Stage 3 — Physical Workbench:** requires laptop proof.
- **Stage 4 — Beerlicity Rebaseline:** requires BOTH mode: phone for control/decisions, laptop/connectors for physical evidence.
- Do **not** jump to Stage 5 construction until Stage 4 source/live/local truth is reconciled.

### Current device model
- 📱 PHONE — review, decisions, checklist, approvals, interpretation.
- 💻 LAPTOP — filesystem, Git, Supabase CLI, local test environment, source-sync proof.
- 📱💻 BOTH — preferred for the rebaseline: phone = cockpit, laptop = engine.

---

## 2. 🔁🏚️ ALREADY IN THE CELLAR — PROVEN BEERLICITY STATE

### Older September 7 baseline
The September 7 checkpoint was valid at the time:
- GitHub `main` and live Supabase aligned at **18 migrations**.
- Reward Account + append-only Ledger foundation existed.
- Pending → Available + reversal primitives existed.
- Provider transaction/event audit foundation existed.
- No RED was proven.
- Leaked-password protection was YELLOW.
- Expected-session layer was then the next build step.

### September 8 work already completed
The work did **not** stop there.

Live Supabase now contains **21 migrations**, including:
1. `20260908053949_create_provider_expected_sessions_v1`
2. `20260908054650_fix_provider_session_expiry_clock_v1`
3. `20260908124636_create_provider_callback_intake_v1`

The exact source files still exist in GitHub feature branches:
- `backend/provider-expected-session-v1` — first two migrations.
- `backend/provider-callback-intake-v1` — all three migrations.

### Expected-session checkpoint — already live-tested
The September 8 checkpoint records:
- server-resolved Reward Account ownership;
- private expected-session table;
- restrictive table/function privileges;
- append-only UPDATE/DELETE blocking;
- normal creator + binder path;
- sequential replay;
- invalid TTL rejection;
- missing account rejection;
- malformed provider/placement rejection;
- wrong identity rejection;
- expired-session rejection using wall-clock time;
- inconsistent pre-existing transaction rejection;
- zero Reward Ledger movement;
- all test writes rolled back.

### Callback fact-writer checkpoint — already live-tested
The September 8 callback checkpoint records:
- pre-existing expected-session requirement;
- immutable provider fact events;
- provider-namespaced idempotency;
- exact replay returns stable existing event;
- changed-fact replay rejection;
- forged-session rejection;
- mismatch rejection;
- unsupported/blank input rejection;
- new callback after expiry rejection;
- exact replay after expiry allowed;
- UPDATE/DELETE blocked;
- zero Reward Ledger movement;
- all test writes rolled back.

**Result:** do not rebuild either layer.

---

## 3. 🏛️🤯 MINISTRY OF WTFK — CURRENT CONTRADICTION

### Live Supabase
- **21 applied migrations**
- Project: `Beerlicity pub`
- Status observed: ACTIVE_HEALTHY

### GitHub `main`
- Migration directory ends at:
  `20260906182206_harden_provider_transaction_identity_whitespace.sql`
- therefore **18 migration files**

### GitHub feature branch
`backend/provider-callback-intake-v1` contains the exact three migrations that live Supabase reports as applied.

### Verdict
**🟠 SOURCE ↔ LIVE DRIFT / HOLD NEW BACKEND CONSTRUCTION**

This is not a database failure.

It is a source-control alignment failure:
> live database and feature branch know about 21 migrations; `main` knows about only 18.

**Do not run a new migration or build the next provider feature until this is reconciled.**

---

## 4. 📹 CAMERA ROOM — CURRENT LIVE EVIDENCE

Read-only checks performed today confirmed:

### Private data boundary
For:
- `provider_expected_sessions`
- `provider_transactions`
- `provider_transaction_events`

`anon` and `authenticated` currently have no SELECT/INSERT/UPDATE/DELETE authority.

### Privileged function boundary
These functions exist:
- `create_provider_expected_session_v1`
- `bind_provider_transaction_v1`
- `record_provider_callback_v1`

Observed current EXECUTE authority:
- anon: NO
- authenticated: NO
- service_role: NO
- postgres: YES

### Immutable provider history
UPDATE/DELETE blocking triggers are active on:
- expected sessions;
- provider transactions;
- provider transaction events.

### Current live counts
- expected sessions: **0**
- provider transactions: **0**
- provider events: **0**
- Reward Ledger entries: **0**

This is consistent with the recorded transactional harnesses rolling test writes back.

---

## 5. 🚦 CURRENT ADVISOR STATE

### 🟡 Security
**Leaked Password Protection Disabled**
- existing Auth production-readiness warning;
- not caused by the provider migrations;
- do not confuse it with the source-sync problem.

### 🔵 Performance INFO
Observed:
- composite expected-session foreign-key coverage advisory;
- currently unused provider-related indexes.

The September 8 checkpoint deliberately did **not** add/remove indexes speculatively because provider tables have no real traffic yet.

**Action now:** record; do not optimize blindly.

---

# 6. 💻 LAPTOP GATE — FIRST PHYSICAL WORKBENCH SESSION

## 🎯 Single objective
**Prove local → GitHub main → live Supabase state, then prepare a clean source-sync change containing only the known-good missing migration sources.**

Do not build a new feature in the same session.

---

## 📱 PHONE TASKS
1. Read this Starter Pack.
2. Confirm the objective is only **source reconciliation**.
3. Keep ChatGPT open as the checklist/control lane.
4. Review each command/result before consequential action.
5. If a new idea appears, put it in 🛢️📝 Small Batch Barrel or 🟣 PARK it.
6. Do not redesign provider architecture during the sync session.

---

## 💻 LAPTOP TASKS — READ/VERIFY FIRST

### A. Workbench proof
Record:
- current Beerlicity local folder;
- Git version;
- current branch;
- `git status`;
- remote URL;
- current local HEAD;
- current `origin/main` HEAD;
- Supabase CLI version;
- whether the project is linked to `Beerlicity pub`;
- whether Docker/local Supabase is available if local replay testing will be used.

**STOP if the worktree has unexplained tracked changes/deletions.**

### B. Refresh source visibility
Fetch remote refs.

Then confirm the branches exist:
- `origin/main`
- `origin/backend/provider-expected-session-v1`
- `origin/backend/provider-callback-intake-v1`

### C. Migration truth
Compare:
- `origin/main/supabase/migrations`
- feature-branch migration files
- `supabase migration list` local/remote output

Expected evidence:
- main = 18 migration files;
- remote/live history = 21;
- callback branch contains the exact missing three.

**Any different result → 🏛️🤯 Ministry of WTFK / HOLD.**

---

# 7. 🔧 PROPOSED SOURCE-SYNC METHOD — DO NOT EXECUTE UNTIL REVIEWED

The callback feature branch is **diverged** from `main` and contains many unrelated files.

Therefore:

## 🚫 DO NOT
- merge the entire old callback branch into current `main`;
- re-run the already-applied migrations on live;
- use `migration repair` to pretend missing source files exist;
- create replacement migrations with new timestamps merely to hide the history gap;
- change live schema while fixing Git history.

## ✅ SAFER CANDIDATE METHOD
From current clean `origin/main`:
1. create a new dedicated sync branch;
2. recover **only the exact three known-good migration files** from the callback/expected-session branch;
3. compare their contents against the live definitions/evidence;
4. run `supabase migration list`;
5. use local testing/reset only after confirming the local database is safe to reset;
6. run a dry-run/no-change verification against remote where appropriate;
7. inspect Git diff — it should contain only the intended source recovery;
8. only then seek owner approval for commit/push/merge.

Current Supabase guidance: when local/remote migration state diverges, use migration listing to diagnose. `migration repair` changes history tracking only; it does not recreate missing SQL. Remote schema/source recovery must preserve the actual schema state rather than merely editing history.

---

# 8. 📱💻 BOTH MODE — OWNER + CHATGPT SESSION

Phone:
- this card;
- current status;
- decision/approval lane.

Laptop:
- Git/CLI/file evidence;
- local replay test if safe.

ChatGPT:
- interpret each output;
- call 🐭 Mouse Hole, 🥖 Stale Bread, 🏛️🤯 WTFK, or STOP when appropriate;
- do not cross a write gate without explicit owner authorization.

---

# 9. 🧪 TASTE THE BATCH — ACCEPTANCE CRITERIA FOR SOURCE SYNC

Before source drift can become GREEN:

1. Current `main` baseline is identified.
2. Local worktree is clean or every difference is explained.
3. Exact three missing migration sources are recovered from known Git history.
4. No unrelated old-branch changes are accidentally included.
5. Local migration order is 21 and matches remote timestamps.
6. Existing 18 migration sources remain unchanged.
7. Local replay/test is performed if the local environment can safely support it.
8. No new remote schema mutation occurs during synchronization.
9. Git diff is reviewed.
10. Provider test harness/checkpoint evidence remains recoverable.
11. Supabase advisors are re-read after any future DDL—not required for source-only recovery.
12. Rollback is simple: discard the new sync branch / restore from current main.
13. 🔔🍺 LAST CALL: once source/main/local/live are aligned, stop repairing history and proceed to the real next stage.

---

# 10. 🚫 NOT YET — TRUE NEXT FEATURE

After source alignment + Stage 4 rebaseline:

**Provider-specific callback verification adapter / fail-closed HTTP intake boundary**

Why NOT YET:
- provider callback fact-writer is already GREEN;
- an HTTP callback must not be exposed until provider-specific signature/hash/authentication rules are current and tested;
- provider verification must fail closed;
- no provider status may directly mint Pints;
- Ledger/payout authority remains separate.

Do not design or deploy this during the source-sync session.

---

# 11. 📅 FIRST DAILY BUILD CARD — EVENING LAPTOP SESSION

**Current Stage:** Stage 3 → Stage 4  
**Main objective:** Re-establish one authoritative source/live/local Beerlicity migration state.

### 📱 PHONE
- keep checklist open;
- approve/deny gates;
- record questions;
- park unrelated ideas.

### 💻 LAPTOP
- verify workbench;
- inspect Git/local state;
- fetch branches;
- compare 18 vs 21;
- prepare clean recovery branch;
- recover exact three migration files;
- perform read-only/dry-run/local verification as safe.

### 📱💻 BOTH
- ChatGPT interprets outputs;
- Ilya performs/authorizes physical laptop steps;
- record evidence after each gate.

### 🧪 Evidence expected
A reviewed source-sync diff and migration-list proof showing the exact historical 21-migration state without changing the live database.

### 🚨 STOP CONDITIONS
- unexplained local changes;
- unexpected branch/migration state;
- source content differs from the live-proven branch;
- command would mutate live state;
- local reset could destroy needed local data;
- merge includes unrelated files;
- migration history result contradicts expectations;
- owner is not comfortable with the next consequential action.

### ➡️ Handoff
If GREEN:
**Stage 4 Beerlicity Rebaseline receipt → then define the next bounded build.**

If not GREEN:
**HOLD only the source-sync issue; do not restart the whole backend.**

---

# 12. 🛢️📝 SMALL BATCH BARREL CANDIDATES

These are useful but not blockers for source synchronization:

- Consider preserving provider SQL test harnesses/checkpoint files into the current main evidence trail after migration sync.
- Revisit leaked-password protection before production readiness.
- Revisit composite-FK/index advisor only when traffic/query evidence justifies it.
- Update the September 7 checkpoint with a superseding September 9 rebaseline receipt rather than rewriting history.

---

# 13. 🏷️ STATUS RECEIPT

### 🟢 Proven
- Supabase project active/healthy.
- Exact 3 missing migration source files still exist in Git history.
- Expected-session layer had live transactional proof.
- Callback fact-writer had live transactional proof.
- Current private table/function access boundaries remain restrictive.
- Provider audit tables remain empty after rolled-back tests.
- No Ledger movement exists.

### 🟡 Open
- leaked-password protection;
- performance INFO advisors;
- current local laptop/workbench state not yet proven today.

### 🟠 HOLD
- GitHub `main` migration history is behind live Supabase by 3 migrations.

### 🔴 Proven blockers
- none beyond the specific source/live progression HOLD above.

### 🔔🍺 LAST CALL FOR THIS PREP
Enough evidence exists to stop researching the historical provider build.

**Next useful work requires the laptop: verify local state and repair source alignment only.**

