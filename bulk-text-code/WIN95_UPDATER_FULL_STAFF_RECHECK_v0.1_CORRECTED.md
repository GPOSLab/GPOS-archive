# BEERLICITY WIN95 UPDATER — FULL-STAFF RECHECK v0.1

**Date:** 2026-09-07
**Scope:** Safety Contract v0.1 + Program Registry v0.1 + Updater Scanner v0.1
**Change policy:** Recheck only. No fixes applied to Scanner/Registry during this pass.

## Verdict

**Overall: YELLOW / NOT READY FOR UPDATE DISCOVERY YET**

**Angry Jury:** 3/13 expected behaviors passed; 10/13 exposed gaps.

The architecture is worth keeping. The scanner needs one hardening sheep before it is allowed to become the foundation for external update discovery.

## Findings — highest threat first

### RED R1 — Explicit HOLD is not authoritative
**Reviewers:** Marusya + Jenny + Professor

If the registry says HOLD, the scanner can still return YELLOW/GREEN for that entry. HOLD must be fail-closed.

### RED R2 — ACTIVE_VERIFIED does not require evidence
**Reviewers:** Professor + Jenny + Chef

A label can claim VERIFIED without file/path/hash/test/evidence metadata. This conflicts with evidence-before-confidence.

### RED R3 — Malformed registry input can crash the scanner
**Reviewers:** Scammer + Tom + Professor + Maya

Malformed JSON and wrong field types can raise raw Python exceptions instead of a controlled RED/HOLD report.

### RED R4 — Safety boundaries rely on free-text keyword checks
**Reviewers:** Jerry + Koshey + Scammer

Jerry/Ledger protection can be bypassed by wording that contains the expected keyword. Use explicit capabilities/forbidden_actions fields.

### YELLOW Y1 — Dependency graph is not validated
**Reviewers:** Jenny + WIN95 + Professor

Self-dependencies and cycles are not detected, which can break future update ordering.

### YELLOW Y2 — Dependency identities are free text
**Reviewers:** Jenny + Chef + WIN95

C1/C2/etc., WIN95 runtime, registry and evidence pack should use canonical registry IDs instead of aliases/free text.

### YELLOW Y3 — Near-duplicate names are not normalized
**Reviewers:** Jerry + Scammer

Case/whitespace variations can evade duplicate-name detection.

### YELLOW Y4 — PLANNED is counted as GREEN
**Reviewers:** Kirill + Maya + Jerry

This is technically non-dangerous but misleading. PLANNED should be SKIP/NOT_INSTALLED, not a successful green check.

### YELLOW Y5 — Reports are not severity-first and lack remediation
**Reviewers:** Maya + Kirill + Chef

Output follows registry order. WIN95 standing practice is highest threat first, with clear next action.

### YELLOW Y6 — Updater subcomponents lack implementation evidence in the registry
**Reviewers:** WIN95 + Professor + Jenny

The Updater remains PLANNED while Scanner v0.1 now exists. Register scanner as a TRIAL component with path/hash/test evidence rather than promoting the whole updater.

## Every staff/guest contribution

- **Ilya / Publican:** Final authority remains intact; recheck made no production or registry changes.
- **Chef:** Correlated findings, separated shared root causes from duplicate symptoms, and kept the next fix set small.
- **Jenny:** Found dependency-graph, canonical-ID, schema/evidence, and lifecycle architecture weaknesses.
- **Tom:** Checked fail-closed behavior and input trust boundary; malformed inputs must not turn into uncontrolled crashes.
- **Marusya:** Found the HOLD/lifecycle-state defect and the absence of controlled status-transition evidence.
- **Koshey:** Confirmed no current financial mutation; requested explicit authority/capability fields rather than relying on prose.
- **Scammer:** Fuzzed malformed JSON/types, duplicate variants, cycles, fake verification, and keyword bypasses.
- **Maya:** Flagged raw tracebacks, missing remediation text, and non-prioritized reporting.
- **Kirill:** Flagged PLANNED-as-GREEN as confusing to a normal human reading the report.
- **Jerry the Mouse:** Caught normalization, metadata, and free-text safety-check weaknesses; Ledger boundary remains no-modification.
- **WIN95:** Needs canonical component/dependency IDs and scanner evidence registered as a component.
- **Professor Farnsworth:** Expanded deliberate-failure testing and rejected the original narrow sabotage test as insufficient.
- **Angry Jury P1–P13:** Ran 13 independent attack lenses: 3 passed, 10 exposed gaps.
- **Michelin Star Guest:** NO STAR YET: coherent foundation, but crash handling and truth-state semantics must be hardened before polish approval.

## Angry Jury P1–P13

| Jury | Attack | Result | Observation |
|---|---|---|---|
| P1 | Baseline real registry | **PASS** | Real registry scans and returns YELLOW without destructive action. |
| P2 | Malformed JSON | **FAIL** | Uncaught JSONDecodeError / traceback instead of controlled RED/HOLD. |
| P3 | Wrong status type | **FAIL** | Unhashable list can crash validation. |
| P4 | Malformed dependency item | **FAIL** | Unhashable dict can crash dependency validation. |
| P5 | Exact duplicate ID | **PASS** | Duplicate ID is detected and forces HOLD. |
| P6 | Case/whitespace duplicate name | **FAIL** | Normalization is missing; near-duplicate names can pass. |
| P7 | Explicit HOLD status | **FAIL** | A registry item marked HOLD is not forced to HOLD by the scanner. |
| P8 | ACTIVE_VERIFIED without evidence | **FAIL** | ACTIVE_VERIFIED can exist without explicit proof fields. |
| P9 | Self dependency | **FAIL** | A program can depend on itself without detection. |
| P10 | Circular dependency | **FAIL** | Dependency cycles are not detected. |
| P11 | PLANNED shown as GREEN | **FAIL** | PLANNED entries inflate GREEN instead of using neutral SKIP/NOT_INSTALLED. |
| P12 | Jerry Ledger phrase bypass | **FAIL** | Keyword-based boundary test can be fooled; explicit capability policy is needed. |
| P13 | Forbidden auto-update | **PASS** | auto_update_allowed=true is detected as RED and blocked. |

## What is already good

- 🟢 Real registry baseline scans without mutation.
- 🟢 Exact duplicate IDs are detected and force HOLD.
- 🟢 Forbidden automatic updating is detected as RED.
- 🟢 Scanner is read-only with respect to Beerlicity/Registry; it only writes reports when asked.
- 🟢 The safety contract correctly forbids silent migrations, Ledger changes, payouts, bans, policy acceptance, destructive cleanup and silent rule replacement.
- 🟢 Existing registry and scanner hashes remained unchanged during the recheck.

## Recommended next sheep

**Sheep #4 should be Updater Hardening v0.2, not Update Discovery yet.**

Fix in this order:
1. Fail-safe JSON/type validation.
2. Make HOLD authoritative.
3. Add explicit evidence requirements for ACTIVE_VERIFIED.
4. Replace prose/keyword authority checks with explicit capability and forbidden-action fields.
5. Canonical dependency IDs + self/cycle detection.
6. Normalize IDs/names and reject blank/duplicate dependency values.
7. Add neutral SKIP/NOT_INSTALLED reporting for PLANNED.
8. Severity-first output with plain-language remediation.
9. Register scanner v0.1/v0.2 as a TRIAL Updater component with path/hash/test evidence.
10. Re-run the same P1–P13 matrix and require 13/13 before Update Discovery.