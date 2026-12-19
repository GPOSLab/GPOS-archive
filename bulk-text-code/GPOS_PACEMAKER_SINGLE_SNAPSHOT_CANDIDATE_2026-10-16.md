# GPOS Pacemaker v0.8-L5 — single-snapshot surgical patch CANDIDATE
**2026-10-16 | SOURCE-ONLY | NOT DEPLOYED | NO S8/GRANDPA USE**

Target inside existing `private.gpos_medicine_triage_v03()`:
remove nine repeated invocations of `private.gpos_pacemaker_snapshot()` and replace with a single read. This is **not a new HQ, controller, or autonomous agent**.

## Minimal source edit A — `DECLARE`
Add after the existing `authdetail jsonb;` field:

```sql
  snapshot_row record;
```

## Minimal source edit B — replace ONLY the nine SELECT INTO statements
Start with `select effective_state,detail into f,fdetail` and end with the `f1-auth-bridge` SELECT. Substitute:

```sql
-- Read every organ from ONE snapshot; preserve all existing output fields.
FOR snapshot_row IN
  SELECT organ_id, effective_state, detail
  FROM private.gpos_pacemaker_snapshot()
LOOP
  CASE snapshot_row.organ_id
    WHEN 'universal-finger' THEN
      f := snapshot_row.effective_state;
      fdetail := snapshot_row.detail;
    WHEN 'grandma-relay' THEN
      r := snapshot_row.effective_state;
    WHEN 'grandma-supervisor' THEN
      s := snapshot_row.effective_state;
    WHEN 'f1-worker2' THEN
      w := snapshot_row.effective_state;
      wdetail := snapshot_row.detail;
    WHEN 'grandma-ptt' THEN
      p := snapshot_row.effective_state;
      pdetail := snapshot_row.detail;
    WHEN 'grandma-5g' THEN
      g := snapshot_row.effective_state;
    WHEN 'artifact-ingress' THEN
      a := snapshot_row.effective_state;
    WHEN 'remote-updater' THEN
      u := snapshot_row.effective_state;
    WHEN 'f1-auth-bridge' THEN
      auth := snapshot_row.effective_state;
      authdetail := snapshot_row.detail;
    ELSE
      NULL; -- Preserve behavior for organs not referenced by this triage.
  END CASE;
END LOOP;
```

**Preserve the rest of the triage function byte-for-byte** including maintenance immunity, evidence fields, conditional diagnostics, security settings, function signature, and return contract.

## Evidence
- Active cron: `gpos_pacemaker_tick_v1` invokes private Pacemaker v0.8-L5.
- v0.8 calls v0.7 plus `private.gpos_medicine_triage_v03()`.
- v0.3 triage does 9 separate `gpos_pacemaker_snapshot()` SQL calls.
- The snapshot reads `gpos_pacemaker_pulses` (~265k estimated records, ~169 MB).
- READ-ONLY EXPLAIN for `DISTINCT ON (organ_id)` estimated ~270,865 rows, `Index Scan -> Incremental Sort -> Unique`.
- Historical `pg_stat_statements`: v0.8 7,212 calls, mean 16,642 ms, max 111,867 ms; v0.7 5,282 calls, mean 3,042 ms. Numbers accumulate over time, and do not by themselves isolate the exact subroutine.
- Cron run history shows many recent timeouts; database intermittently refused read requests.

## Static equivalence expectations
- Nine named organ mappings still present.
- Four `detail` mappings retained: `universal-finger`, `f1-worker2`, `grandma-ptt`, `f1-auth-bridge`.
- If an organ is absent, its PL/pgSQL variable stays NULL as with SQL SELECT INTO.
- One call to the snapshot replaces nine; all downstream output expressions remain unchanged.
- No new remote commands, no change to credential checks, no environment endpoints.

## Required pre-deployment gates
1. Fetch and hash the exact currently deployed function definition; save rollback source.
2. Have independent reviewer check output shape and edge cases (no data, stale, maintenance, offline, all-green).
3. Compile/test isolated against representative synthetic rows or a free/qualified test database; no paid Supabase branch.
4. Measure snapshot plan/runtime and at least 10 no-error cycles under controlled conditions; check changes in load.
5. Verify no old-device queue generation or credential side effects on either original or candidate.
6. Deploy only after Owner approves the change to the active function; use the Supabase migration path for DDL and preserve rollback.
7. Independently check cron success frequency, pulse growth, stale-status handling, and downstream consumers.

## Other discovered defect — NOT FIXED BY THIS PATCH
The existing Pacemaker base/v0.7 still conditionally enqueue `PING`, `RELAY_STATUS`, `TERMUX_SELFTEST`, `STORAGE_STATUS`, Supervisor `STATUS`, Universal Finger diagnostic/receipt and `WINDOWS_STACK_HEALTH` for old `grandma-s20fe`. The requester helper hard-codes that lost identity. Correct these paths with a separate guarded, device-enabled check and preserve the other production-health functions. Do NOT blindly disable the whole Pacemaker or clear its old queue: that could cause repeated new insertions.

## Correct status
- `grandma-s20fe`: disabled (previously verified).
- Relay85 automatic old-device recovery policy: disabled (previously verified).
- Pacemaker watchdog + cron schedules: left active.
- This optimization: SOURCE-ONLY, not compiled/tested/deployed.
- Old queue: preserved. No deletions.
- S8/Grandpa/Cockpit: untouched in this phase.

## BONE WATCH
**Candidate:** one per-cycle snapshot reused for multiple organ readings; historical observations must not be confused with fresh evidence. No Bone awarded.

## Additional offline QA (synthetic, non-PostgreSQL)
- 3/3 representative mapping fixtures PASSED (mixed states, missing organs, all READY).
- 9/9 named state mappings and 4/4 detail mappings preserved in the proposed one-pass CASE.
- This is **not** a SQL compiler, database-execution test, load test or production acceptance.
