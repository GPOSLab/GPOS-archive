# GPOS RELIABILITY SACRIFICIAL LAMB — REL-001

**Date:** 2026-09-14 (America/Toronto)  
**Mode:** bounded synthetic Disposable Child / Sacrificial Lamb reliability drill  
**Scope:** disposable local fixture only; no Beerlicity, Core, security, financial, production, credential, automation, or external-state mutation  
**Purpose:** test a known Reliability failure class: canonical state advances while a downstream consumer silently remains/reverts to an older historical generation.

## Acceptance criteria frozen before defect injection
1. Clean baseline must pass with canonical state and consumer synchronized.
2. Preserve a known-good safe point before injection.
3. Inject exactly one harmless known defect into the disposable consumer only.
4. Detector must identify the mismatch before any repair.
5. Canonical current state must remain untouched.
6. Restore from the safe point and verify PASS.
7. Freshly reconstruct the consumer from canonical state and verify PASS again.
8. Historical snapshot remains preserved as history, not treated as current authority.
9. Synthetic success does **not** award Base/System RELIABILITY and does not close natural-proof cases by itself.

## Synthetic state
### Canonical generation 2
- barrel name: `PRIMARY CHARACTER BARREL`
- membership: `dynamic_by_proven_recurring_value`
- Shaun role: `Head of Reliability Department`
- Reliability: `0`

### Historical generation 1
- barrel name: `FIRST CHARACTER BARREL`
- membership: `fixed_13_witness_schedule`
- Shaun role: `Overnight Sheep spokesperson`
- Reliability: `0`

## Baseline
`current_state.json` and `consumer_snapshot.json` were identical.

SHA-256 canonical/current baseline:
`67f3099ce40e1d9fbe5af6bda2c65dd3885164a8cac5b5f49720bd001c36d5f9`

**Result:** PASS.

## Injected defect
The disposable consumer was replaced with the preserved historical generation while canonical current state remained unchanged.

Detector result: **MISMATCH / expected failure**.

Detected differences:
- `barrel_membership`: expected `dynamic_by_proven_recurring_value`; actual `fixed_13_witness_schedule`
- `barrel_name`: expected `PRIMARY CHARACTER BARREL`; actual `FIRST CHARACTER BARREL`
- `generation`: expected `2`; actual `1`
- `shaun_role`: expected `Head of Reliability Department`; actual `Overnight Sheep spokesperson`

Historical/stale snapshot SHA-256:
`eb103abea5c6682d96d597e5c67280b1d790eec180d51a9cf2f95212c382ef2b`

**Containment verdict:** PASS — the mismatch was surfaced before the stale consumer could be treated as equivalent to current state.

## Recovery A — frozen safe point
Restored `consumer_snapshot.json` from `SAFEPOINT_consumer_snapshot.json`.

**Result:** PASS. Canonical and consumer hashes matched.

## Recovery B — fresh reconstruction
Deleted the disposable consumer and rebuilt it from `current_state.json`.

**Result:** PASS. Canonical and reconstructed consumer hashes matched.

## GPOS interpretation
This drill demonstrates that the **Disposable Child / Sacrificial Lamb** method can exercise a Reliability failure as:

**KNOWN GOOD → INJECT STALE CONSUMER → DETECT CURRENT/HISTORICAL MISMATCH → CONTAIN → RESTORE SAFE POINT → VERIFY → FRESH REBUILD → VERIFY**

It specifically exercises the same *class* of failure involved in stale-generation/consumer-sync problems, but it is **synthetic evidence**, not natural-use proof of live GPOS behavior.

### What this proves
- the controlled failure/recovery test shape works for this failure class;
- stale-vs-current state can be represented and detected explicitly;
- known-good restore and fresh reconstruction both return the child to the accepted state;
- historical evidence can remain preserved without being accepted as current.

### What this does NOT prove
- that live GPOS will always detect stale-generation errors automatically;
- that R-001/R-003/R-007/R-008/R-009 natural re-proof conditions are satisfied;
- that Base/System RELIABILITY deserves a point;
- that production/disaster recovery is proven.

## Verdict
**🟢 SACRIFICIAL LAMB REL-001 PASS.**  
Useful synthetic reliability evidence; no new gate, department, authority, Bone, or stat award.

**Next useful proof:** materially different natural GPOS work, or a later Lamb attacking a distinct reliability failure mechanism rather than repeating stale-consumer detection.
