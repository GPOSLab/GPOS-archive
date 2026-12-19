# GPOS Pacemaker — bounded maintenance-pause diagnostic receipt

**Date:** 2026-10-16 (Toronto local time)  
**Scope:** existing Supabase GPOS Grandma Relay Postgres and pg_cron; no hardware or Cockpit work.

## Owner instruction
User delegated the choice of simplest safe approach after explicit proposal for a temporary pause of Pacemaker job #4, diagnostic benchmarking, and mandatory restoration. This receipt records the observed result, not a claim of successful optimization.

## Before pause
- `cron.job` #2: `f1-lifecycle-watchdog`, active=true, `* * * * *`, command MD5 `b18181d95f6433462e8ff6c76296804c`.
- `cron.job` #4: `gpos_pacemaker_tick_v1`, active=true, `* * * * *`, command MD5 `078574ea9a432ce40c705aebc1de7138`; actual command invokes private `gpos_pacemaker_tick_v08`.
- Earlier hour: 0 successes / 41 failures for #4 and 39 successes / 21 failures for #2.
- No observed lock-waiting sessions at earlier sample; a `pg_cron` Pacemaker SQL execution was already active after >100 seconds.
- Existing pulse table ~169 MB, ~265k estimated rows, with existing index `(organ_id, observed_at DESC)` and primary key `pulse_id`; `work_mem=2184 kB`, statement_timeout 120s.
- Historical pg_stat_statements v0.8 aggregates: 7,212 calls, mean 16,642ms, ~350 million temporary 8KiB blocks written, not a causal benchmark by itself.

## Change and confirmation
1. Executed `SELECT cron.alter_job(job_id := 4, active := false)`.
2. Read `cron.job`: #4 `active=false`, #2 `active=true`, both schedules and command hashes unchanged.
3. Observed a previously started #4 invocation still active ~51s after query start; setting `active=false` prevents new scheduling but does not terminate already-running executions.
4. Ran bounded read-only `EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)` on an indexed per-organ LATERAL latest-pulse query, inside a READ ONLY transaction with `SET LOCAL statement_timeout='8000ms'`.
5. Benchmark failed with PostgreSQL `57014 canceling statement due to statement timeout` (8 seconds). No successful runtime measurement; cannot attribute failure solely to query cost because a pre-existing Pacemaker invocation was still executing.
6. Restoration was invoked in a `finally` block: `SELECT cron.alter_job(job_id := 4, active := true)`.
7. Independently queried `cron.job`: both #2 and #4 `active=true`, original `* * * * *` schedules and exact original command hashes intact.
8. Later recent-run check: Watchdog still sometimes succeeds, Pacemaker still has failures and a newly running invocation. **Restoring schedule is proven; Pacemaker health is NOT proven.**

## Production changes
- Only temporary pg_cron job #4 `active=false`, subsequently restored to `active=true`.
- No function deployment, SQL migration, new index, data deletion, existing command replay, secret changes, new subscription, or device operations.
- Retired S20 FE registration and relay-recovery policy remain under their prior retirement decisions. No reactivation.

## Root-cause confidence
- High: Pacemaker v0.8 is overloaded with repeated expensive reads and frequent timeouts; snapshot reads old history repeatedly.
- Moderate: missing sort-key support (`pulse_id DESC`) and multiple latest-per-organ sorts contribute; precise relative contribution unmeasured.
- Not established: true uncontended runtime of the candidate indexed query. Previous invocation outlived the scheduling pause.

## Next diagnostic/design gate
1. Do not claim performance restored. Avoid further resource-intensive probes while prior sessions remain active.
2. Preserve both source-hash guarded candidate functions and exact rollback copies; production source remains unchanged.
3. Prepare read-only planner and static equivalence review of combined one-snapshot + indexed latest/version lookups; one source function currently invokes snapshot nine times.
4. Before a future timed benchmark, independently verify `pg_stat_activity` shows **no in-flight** Pacemaker execution after pause. Use strict timeout and `finally` restoration again.
5. Promote only after benchmark, source/contract equivalence, backup and rollback, and post-deployment cron receipts; do not recreate outdated `grandma-s20fe` commands.

**Marusya:** this is a working receipt, not a mutation of canonical Atlas CURRENT.  
**Pumpkin:** NO false green.  
**Devices:** S8, Grandpa and Cockpit not touched.
