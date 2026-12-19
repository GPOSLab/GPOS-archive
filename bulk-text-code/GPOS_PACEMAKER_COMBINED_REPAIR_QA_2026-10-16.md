# GPOS Pacemaker — Combined SQL Recovery, Phase 5
**16 October 2026** • **SOURCE CANDIDATE ONLY / NOT DEPLOYED**

## Mission boundary
Owner requested to continue the agreed repair qualification. No laptop, S8, Cockpit, Remote Desktop Commander, installations, new subscriptions, data deletion, production cron changes, or function updates. Only SQL metadata reads, read-only query attempts, isolated offline fixtures, and creation of this source-only patch were performed.

## Live provenance
- Production snapshot: `private.gpos_pacemaker_snapshot()`; **md5 of `pg_get_functiondef`** `2cead8ff991d20a0185ba75a3e3f777f`.
- Production triage: `private.gpos_medicine_triage_v03()`; source md5 `521427f64290db8d9275f1820d1f39dd`.
- Confirmed both hashes at initial retrieval and a later SQL preflight. The exact CTE/joins and triage-select block replacement markers were found.
- These md5 values are source-currentness checks, **not cryptographic release artifact attestations**.

## Proposed repair—two source transformations, one deployment gate
1. Snapshot: remove global `latest` and `latest_version` `DISTINCT ON` CTE scans over all stored pulses. Use two per-organ `LEFT JOIN LATERAL` lookups with exactly the same exclusions, `observed_at DESC, pulse_id DESC` tie order and `version IS NOT NULL` version fallback. Preserve lease, maintenance override, dependency evaluation, `STALLED`, stale, version and detailed JSON logic unchanged.
2. Triage: replace nine separate calls to the same snapshot with one `FOR snapshot_row IN SELECT ...` loop. Preserve all nine state mappings, four detail mappings, downstream JSON response and treatment rules. No new recovery authority or device command generation.

**Guarded SQL file:** `GPOS_PACEMAKER_DUAL_OPTIMIZATION_HOLD_2026-10-16.sql`. It fails closed if source hashes or expected source markers change. **DO NOT EXECUTE ON PRODUCTION** until all release gates are met. If ever approved for deployment, apply function DDL via a migration with exact preimage rollback source secured.

## Verification completed
- Live hash/candidate marker preflight: **PASS** (both source hashes and all relevant markers).
- Prior database-side PL/pgSQL mapping tests for one-pass triage: **3/3 PASS** (mixed states, missing organs, all green); no existing function replaced.
- Isolated offline (SQLite/Python) equivalence tests: **6/6 org rows PASS**, **11 synthetic pulse rows** including tied timestamps/pulse IDs, excluded Finger operational source, fallback to older non-null version and missing orgs.
- Static surgery checks: presence of retained `WITH` CTE, two preserved tie-break sorts, nine states, bounded original-definition hashes; **PASS**.
- Query planner previously estimated ~37,418 cost for global latest scan and ~709 for a per-organ lateral alternative. **Planner costs are not measured execution speedups.**

## Failure evidence / unresolved release gates
- Actual `EXPLAIN ANALYZE SELECT count(*) FROM private.gpos_pacemaker_snapshot()` timed out.
- A bounded live per-organ LATERAL lookup also timed out. Another benchmark failed internally.
- A database-side larger synthetic comparison SQL request was blocked by platform safety; did NOT retry around block.
- Some ordinary read-only SQL calls on the live project also experienced connection timeouts. Independently, the Supabase project reports `ACTIVE_HEALTHY`, but this does not certify SQL performance or device connectivity.
- Production Pacemaker v0.8 cron has shown repeated statement/timeouts; earlier historical stats showed high average latency. The live cron and F1 watchdog have not been disabled, slowed, restarted or redeployed in this mission.
- No full SQL compile test of the new `CREATE OR REPLACE` function bodies, no independent end-to-end output equivalence on live state, no 10 consecutive healthy cron cycles, no measured post-change performance, no rollback dry run. **Therefore DEPLOYMENT IS ON HOLD.**

## Required deployment acceptance before turning GREEN
1. Capture and securely preserve complete live `pg_get_functiondef` for both functions as rollback files and exact owner/grant attributes. Keep backups independent of this ChatGPT workspace.
2. Confirm source hashes still match. If either changes, discard/refresh patch, do not force it.
3. Restore a stable zero-additional-cost SQL test road; investigate DB statement timeouts or get an explicit Owner-gated short maintenance window. Do not create paid branches or change cron by default.
4. Compile candidate function bodies on disposable test data without touching production objects; compare entire JSON output under stale, offline, maintenance, failed dependency, progress stall, exact-version and missing-evidence fixtures.
5. Confirm no new old-device `grandma-s20fe` commands are enqueued during test; old command-creation paths in Pacemaker base/v0.7 remain **a distinct defect** not corrected by this optimization.
6. Record actual query plans, end-to-end latency and resource effect; independent Pumpkin review.
7. Only then apply the minimal migration with authority gate and a validated rollback, then verify multiple independent cron successes, heartbeat freshness and no abnormal database load.

## Other GPOS services/status
- Old S20 FE cloud identity remains retired from prior verified step; Relay85 automatic reactivation policy remains disabled. This phase did not alter either.
- Cockpit has a separate production chat. The existing other-chat production owns it. No Cockpit source or branch changed in this phase.
- S8 photos remain untouched; avoid phone work before verified backup.
- No table truncation, history purge, broad cleanup or new autonomous watcher.

## Two opinions
- **GPOS 🟡 YELLOW**: The patch shape is appropriate, but STOP at qualification gate; do not mislabel a source candidate as a functioning recovery.
- **DM 🟡 YELLOW**: Do not ship even if query-planner estimates look excellent; actual LATERAL execution timing out is a counter-signal that must be diagnosed.

## Bone Watch
Candidate: avoid N repeated full-history health scans by using an indexed latest-record lookup and one per-cycle snapshot, preserving timestamp freshness and all safety predicates. No new Bone or XP awarded.
