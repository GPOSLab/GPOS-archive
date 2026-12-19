# GPOS Central Pacemaker — Phase 6 Live Database Diagnosis

Date: 2026-10-16 UTC. **Mode: read-only diagnostics; no production changes.**

## What was proven

- Project: existing Supabase `GPOS Grandma Relay`, ID `jovkiokgorpwfblcmyce`.
- Active scheduler: `cron.job` #4 (`gpos_pacemaker_tick_v1`, despite name invokes `private.gpos_pacemaker_tick_v08()`), schedule `* * * * *` (once per minute). F1 watchdog job #2 has same one-minute schedule.
- In the last hour at the point checked: Pacemaker **0 succeeded / 41 failed**, F1 watchdog **39 succeeded / 21 failed**. Earlier Pacemaker runs around 16:35–16:38 UTC repeatedly failed after timeouts; an active `pg_cron` process had already run 123 seconds.
- One database lock check reported **zero blocked sessions and zero waiting on locks**; not proof no locks ever, but the observed failure is not a conventional blocked-lock deadlock.
- `statement_timeout` is **120,000 ms** (2 minutes). `work_mem` is **2,184 kB** (~2.13 MiB). `temp_file_limit` is unlimited (-1).
- Supabase `pg_stat_statements` accumulated aggregates for v0.8: 7,212 completed executions, mean 16,642 ms, max 111,867 ms, 350,473,342 temporary blocks written, 349,423,235 temporary blocks read. With 8 KiB blocks this is ~2.87 TB temporary writes in the accumulated interval, averaging ~380 MiB writes per completed execution. The preceding v0.7 query had 5,282 completed executions, mean 3,042 ms, 16,718,554 temp blocks written. These are cumulative historical counters; failed/cancelled statements may not contribute to the same figures.
- `private.gpos_pacemaker_pulses`: ~169 MB total, ~265,353 estimated rows, ~3,226 estimated dead rows. Existing b-tree index `(organ_id, observed_at DESC)`; there is a separate primary key on `pulse_id`.
- Current snapshot definition MD5 `2cead8ff991d20a0185ba75a3e3f777f`; triage definition MD5 `521427f64290db8d9275f1820d1f39dd`. They matched both prior source recovery and this pass.
- Snapshot presently uses global `DISTINCT ON` latest and version scans; a read-only EXPLAIN estimated ~270,865 sorted index rows (approx cost 37,418). Per-organ indexed LATERAL lookup EXPLAIN estimated cost ~709. **Cost estimates are not measured latency or release proof.**
- `EXPLAIN ANALYZE` for the existing snapshot previously timed out, and even the proposed indexed per-organ read timed out on the overloaded live database. There is currently no real measured benchmark establishing that the candidate is fast enough.
- `private.gpos_medicine_triage_v03()` invokes `private.gpos_pacemaker_snapshot()` nine times per call. Single-snapshot mapping tests passed three PostgreSQL anonymous-DO fixture cases; offline tests also passed. No live replacement was compiled/deployed.
- Existing Pacemaker base and v0.7 still include old-S20FE diagnostics that would enqueue into old Grandma command tables. `grandma-s20fe` is disabled. All **8/8** currently registered bounded recovery policies are now disabled, including Relay85; none was turned on in this pass. Three factory workers report effective `offline`.

## Diagnosis / confidence

**HIGH confidence:** Pacemaker v0.8 is suffering repeated long-running executions and timeouts, with substantial historical temporary-disk spill. Health monitoring is therefore not currently reliable; repeated heavy status snapshots are a credible principal source.

**MEDIUM confidence:** The rewrite to one snapshot + indexed per-organ latest/version lookup will reduce work. It still needs execution plan and latency proof under a stable workload; an actual bounded indexed lookup timed out on the currently distressed database.

**NOT PROVEN:** Which individual subquery is the dominant fraction of runtime; whether changing `work_mem` or indexes would cure it; whether aggregate resource contention is exclusively caused by Pacemaker. Do not increase shared database memory or create a paid instance speculatively.

## Proposed guarded next operation — awaiting explicit Owner permission

A short Pacemaker-only maintenance window:

1. Capture `cron.job` #4 complete existing state (job name, schedule, command, active), current source hashes and selected most recent errors.
2. **Temporarily set `active=false` for job #4 only using the existing `cron.alter_job` API**, leaving F1 watchdog (#2) active. Do not unschedule/delete either job.
3. Allow in-flight Pacemaker execution to finish or time out naturally; do not terminate database processes.
4. During the bounded window, execute one controlled index/source performance proof and a no-side-effect output-equivalence check using the prepared SQL candidate. Stop testing if query timeouts persist.
5. **Re-enable job #4 and independently verify both jobs' active state before completing the session**, regardless of whether candidate testing passes. This job restoration is mandatory, not optional.
6. If profiling demonstrates a genuine safe optimization, seek final Owner approval for the DDL deployment. Execute using `Supabase apply_migration` only after backing up current definitions and testing rollback. Do not deploy the existing combined candidate based only on query cost estimates.
7. After controlled deployment, verify several consecutive Pacemaker cycles, correct stale/future-status behavior, and absence of commands to the retired S20FE. If evidence fails, restore original exact definitions.

**Caution:** A maintenance pause is a production health-observation interruption. It is **not yet authorized or performed**; the Owner's earlier “Go” authorized the diagnostic and gated repair plan, not an unqualified shutdown. If session continuity is lost, the first action must be to verify/re-enable job #4 before any other work.

## Non-negotiable boundaries

No S8 / photos / installs / scans; no Grandpa, no Remote Desktop Commander; no Cockpit duplicate production; no queue replay; no purge/truncation of pulses or historical evidence; no new paid database; no unauthorized process termination; keep existing F1 watchdog enabled.

## Receipt

**FIRED:** Read-only SQL catalog/statistics/cron/source analysis.  
**HOLD:** Production changes, job pause, DDL optimization, new device pairing.  
**BONE WATCH:** Distinguish query-plan improvements from measured production relief; device retirement must include autonomous probe creators, not only recovery policies.
