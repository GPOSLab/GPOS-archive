# CGW95 LAPTOP COCKPIT CARD — 2026-09-09

**Stage:** 3 → 4  
**Objective:** Re-establish one authoritative Beerlicity migration state across **local → GitHub main → live Supabase**.  
**Scope:** Source reconciliation only. **No new backend feature work tonight until this gate is GREEN.**

## CURRENT EXPECTATION
- `origin/main` contains **18** migration files.
- Live Supabase history contains **21** applied migrations.
- The exact three missing sources are:
  1. `20260908053949_create_provider_expected_sessions_v1.sql`
  2. `20260908054650_fix_provider_session_expiry_clock_v1.sql`
  3. `20260908124636_create_provider_callback_intake_v1.sql`
- Known source branches:
  - `origin/backend/provider-expected-session-v1`
  - `origin/backend/provider-callback-intake-v1`

If any of those facts are different tonight: **WTFK / HOLD. Do not “fix” around the contradiction.**

---

## GATE A — READ-ONLY WORKBENCH PROOF
Open PowerShell **inside the Beerlicity repo** and run one block at a time. Bring the output back to ChatGPT before any consequential change.

```powershell
Get-Location
git --version
git status --short --branch
git remote -v
git rev-parse HEAD
git rev-parse origin/main
supabase --version
```

**STOP** if `git status` shows unexplained tracked modifications/deletions.

If local Supabase/Docker replay may be used later, also check:

```powershell
docker --version
supabase status
```

A failure here is information, not permission to repair anything yet.

---

## GATE B — REFRESH SOURCE VISIBILITY
Read-only network/source refresh:

```powershell
git fetch --all --prune
git branch -r
```

Confirm these refs exist:
- `origin/main`
- `origin/backend/provider-expected-session-v1`
- `origin/backend/provider-callback-intake-v1`

Then re-run:

```powershell
git status --short --branch
git rev-parse origin/main
```

---

## GATE C — PROVE THE 18 ↔ 21 CONTRADICTION
Count migration files on `origin/main` without checking out another branch:

```powershell
$mainMigrations = git ls-tree -r --name-only origin/main -- supabase/migrations | Where-Object { $_ -match '\.sql$' }
$mainMigrations.Count
$mainMigrations | Sort-Object
```

Inspect the callback branch migration list:

```powershell
$callbackMigrations = git ls-tree -r --name-only origin/backend/provider-callback-intake-v1 -- supabase/migrations | Where-Object { $_ -match '\.sql$' }
$callbackMigrations.Count
$callbackMigrations | Sort-Object
```

Inspect the expected-session branch too:

```powershell
$expectedMigrations = git ls-tree -r --name-only origin/backend/provider-expected-session-v1 -- supabase/migrations | Where-Object { $_ -match '\.sql$' }
$expectedMigrations.Count
$expectedMigrations | Sort-Object
```

Then obtain Supabase migration truth:

```powershell
supabase migration list
```

**Expected:** main = 18; remote/live = 21; callback branch contains the exact three missing timestamps.  
**Anything else:** **HOLD and reconcile before touching source.**

---

## WRITE GATE — DO NOT CROSS UNTIL CHATGPT + OWNER REVIEW THE ABOVE
Only after Gates A–C match expectation:

**Candidate method**
1. Start from current clean `origin/main`.
2. Create a dedicated source-sync branch.
3. Recover **only** the exact three known-good migration files from known Git history.
4. Do **not** merge the whole old callback branch.
5. Do **not** rerun already-applied migrations on live.
6. Do **not** use `migration repair` to hide missing source files.
7. Do **not** invent replacement migrations/new timestamps.
8. Do **not** change live schema during source recovery.

We will generate/review the exact write commands only after the read-only evidence is in front of us.

---

## ACCEPTANCE — TASTE THE BATCH
Source drift becomes GREEN only when:
- current `main` is identified;
- worktree is clean or every difference is explained;
- exact three migration sources are recovered from known history;
- no unrelated old-branch changes are included;
- local migration order becomes 21 and matches remote timestamps;
- original 18 migration sources remain unchanged;
- no remote schema mutation occurs;
- Git diff contains only intended source recovery;
- local replay is used only if local DB is confirmed safe to reset;
- rollback remains simple: discard sync branch / return to current main.

## TONIGHT'S STOP CONDITIONS
Stop immediately for:
- unexplained local changes;
- unexpected branch/migration state;
- missing expected source branch;
- source contents that do not match known live-proven history;
- a command that would mutate live state during diagnosis;
- unsafe local reset;
- unrelated files appearing in the intended sync diff;
- any result contradicting the 18/21 expectation.

## HANDOFF
If GREEN: **Stage 4 Beerlicity Rebaseline receipt → then define the next bounded build.**  
If not GREEN: **HOLD only source-sync. Do not restart the backend.**
