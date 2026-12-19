# GPOS — Post-Funeral Pacemaker Phase 4 QA Receipt
**Date:** 2026-10-16 (America/Toronto)  
**Mission:** Test the proposed cloud-only Pacemaker optimization while preserving the existing source, scheduled operations, dead-device retirement, Grandpa, S8, and Cockpit production authority.  
**Status:** 🟠 ROOT CAUSE IMPROVED / 🟡 SQL CANDIDATE PARTLY VERIFIED / **PRODUCTION CHANGE HOLD**.

## Exact live function and scope
- Existing Supabase GPOS Grandma Relay project.
- `private.gpos_medicine_triage_v03()` live source was re-read, October 16, 15:44:09 UTC, MD5 `521427f64290db8d9275f1820d1f39dd` (source fingerprint, **not** an artifact-security proof).
- This function calls `private.gpos_pacemaker_snapshot()` **nine** times to obtain nine different organ states, although each invocation returns the same fleet-wide snapshot shape.
- Pacemaker v0.8 calls v0.7 and medicine triage; v0.7 invokes the base legacy monitoring logic. Existing schedule remains minute-based.
- **NO live function, cloud scheduler, device registry, command queue, updater, GitHub production branch or worker was changed in this Phase 4 task.**

## FIRED — tests and receipts
1. **PL/pgSQL syntax + mapping fixtures:** A DB-side anonymous `DO` statement ran successfully (no table changes, migrations or deployed functions). Three fixtures covered mixed MAINTENANCE/STALE/OFFLINE, absent organs, and all READY states. This checked all nine state and four detail assignments against expected values; **3/3 PASS**. This checks the proposed loop/mapping, **not compilation of the full replacement function**, nor full behavioral equivalence under concurrent pulses.
2. **Live original snapshot `EXPLAIN ANALYZE` benchmark:** **FAILED with `canceling statement due to statement timeout`** within the underlying SQL snapshot function. It cannot be promoted as healthy merely because the source-level single-snapshot change passed.
3. **Read-only proposed `LATERAL ... ORDER BY observed_at DESC, pulse_id DESC LIMIT 1` latest-row query planner:** The index-based plan estimated total cost **709.34**, compared with **37,417.81** for the prior `DISTINCT ON ... ORDER BY` plan that processed an estimated ~270,865 pulse rows. These are **estimates for different query shapes, not observed runtime or a proven speedup**.
4. **Live `EXPLAIN ANALYZE` for indexed LATERAL query:** **FAILED internally**, so no comparative actual timing was obtained. Do not retry automatically under database timeout conditions.
5. **Source structure evidence:** `gpos_pacemaker_pulses` was previously estimated at ~265,353 rows, approximately 169 MB. Existing index `gpos_pacemaker_pulses_organ_time_idx (organ_id, observed_at DESC)` can support per-organ latest-row lookups; the current snapshot reads/sorts the full history twice for latest row and latest non-NULL version.

## Root cause and surgical candidate v2
**Candidate A — triage single snapshot:** Inside `private.gpos_medicine_triage_v03()`, fetch fleet snapshot once, reuse the nine organ rows; source/mapping candidate in `GPOS_PACEMAKER_SINGLE_SNAPSHOT_CANDIDATE_2026-10-16.md`.

**Candidate B — optimize snapshot source itself:** Preserve its return table, maintenance lease handling, dependency evaluation, version policy, stale/FAILED/OFFLINE rule ordering, and receipt timestamps. Replace two full-history `DISTINCT ON` CTE scans with indexed per-organ `LEFT JOIN LATERAL (...) ORDER BY observed_at DESC, pulse_id DESC LIMIT 1` for (a) latest pulse and (b) latest pulse with non-null version. Apply the original `universal-finger` excluded-source rule to both. It is **not deployed** and has **only a planner estimate**, not runtime proof. Do not drop historical pulses or indexes.

Proposed source pattern (design fragment, NOT a complete deployable migration):

```sql
-- In a read-only candidate rewrite of the current snapshot's base row source:
FROM private.gpos_pacemaker_organs o
LEFT JOIN LATERAL (
  SELECT p.observed_at, p.state, p.version, p.progress_percent,
         p.source, p.detail, p.pulse_id
  FROM private.gpos_pacemaker_pulses p
  WHERE p.organ_id = o.organ_id
    AND NOT (p.organ_id = 'universal-finger'
             AND p.source = 'UNIVERSAL_FINGER_RECEIPT:OPERATIONAL')
  ORDER BY p.observed_at DESC, p.pulse_id DESC
  LIMIT 1
) l ON TRUE
LEFT JOIN LATERAL (
  SELECT p.version, p.observed_at AS version_observed_at,
         p.source AS version_source
  FROM private.gpos_pacemaker_pulses p
  WHERE p.organ_id = o.organ_id
    AND p.version IS NOT NULL
    AND NOT (p.organ_id = 'universal-finger'
             AND p.source = 'UNIVERSAL_FINGER_RECEIPT:OPERATIONAL')
  ORDER BY p.observed_at DESC, p.pulse_id DESC
  LIMIT 1
) lv ON TRUE
-- Retain original live maintenance-lease, state and dependency clauses.
```

**Other separate bug (not fixed by A/B):** Base/v0.7 Pacemaker may enqueue `PING`, `RELAY_STATUS`, `TERMUX_SELFTEST`, `STORAGE_STATUS`, Universal Finger diagnostic/receipt, Supervisor `STATUS`, and `WINDOWS_STACK_HEALTH` for the permanently lost `grandma-s20fe`. Its helper hard-codes the dead device. Any new probe generation must be suppressed for the retired identity using a guarded condition; preserve existing monitoring of other organs, and never copy those historical jobs to a successor phone.

## Required release gates
1. Recover exact source and independently archive/hash rollback of both existing functions; verify nothing changed since the captured MD5.
2. Prepare complete source-only replacement for both candidates; independently compare output schema, stale behavior, version fallback, exclusion rules, maintenance immunity, dependency degradation, all-NULL and no-row cases.
3. Obtain *actual* SQL compilation and live/synthetic runtime proof through existing no-cost isolated test method **when the cloud database is healthy**. No new paid project/branch or unapproved clone.
4. Prove one candidate snapshot can complete reliably and more efficiently, then prove the 1-snapshot triage call and full Pacemaker after the read-only stage. Avoid triggering old-device command-generation routes during QA.
5. Obtain Owner's deployment approval and submit versioned migration using the official migration mechanism, with independent rollback. Do not modify a function in place from a partial candidate.
6. Verify consecutive cron success, latency, pulse correctness, workers, and no old-device command inserts after rollout. Preserve all legacy receipts.

## Independent views
- **GPOS:** HOLD deployment until the snapshot itself passes, not only its consumer loop.
- **DM:** Repeat-snapshot elimination is sound design, but timed-out full-history snapshot suggests the underlying query/index access also needs repair.
- **Pumpkin/Jerry/Marusya:** No false green, no parallel Cockpit, no S8/Grandpa actions; record this evidence and hand off to the existing Pacemaker/Atlas authority.

## BONE WATCH
Reusable candidate: A measurement-and-proof gate must flag both repeated heavy queries and an individual query that times out; reduce work without discarding history or weakly asserting performance.
**No formal Bone/XP awarded.**
