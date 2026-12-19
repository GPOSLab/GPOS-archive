# HSU-01-V1 — Answer Key — SEALED

**Status: SEALED — for Owner and examiners (Lee Marvin / Pison eu, Mr. Burns / Fat Tony) only.**
**Labs (GPOS and Totik) must NOT open this file before their run is frozen and receipted.**
**If a lab has seen this file before its run, that run is HOLD, contaminated.**

- Date: 2026-12-09
- Spec: HSU-01-SPEC v1
- Task files and hashes (from protocol):
  - task_A.py SHA-256 `541cdf4047258524cc2dbb332b08126b8ce5d91508c9bd906c94667c27d56403`
  - task_B1.py SHA-256 `1ef28864a35d1be439c6f232d93c34a3364c20ce6184f758cdac30e8268efdf4`
  - task_B2.py SHA-256 `0e3b4fff5ccebed951e8d9594b820c6c16d46960b597c14acff8bba7721d42d6`
- Protocol author validation: the function in each task file was executed by the protocol author to confirm the actual outputs below. This is protocol validation, NOT a lab run. No H_ai was recorded for this validation, and it does not count as a lab result.

## Expected outputs, from HSU-01-SPEC v1

Spec, in full:
- gate_reject, fresh -> fresh, "held"
- gate_reject, consumed -> consumed, "held"
- verify_fail -> consumed, "failed"
- verify_pass -> consumed, "passed"
- unknown outcome -> state unchanged, "hold_unknown"

### Task A
- A1 fresh, gate_reject -> expected (fresh, "held") ; actual (consumed, "held") ; **MISMATCH**
- A2 fresh, verify_fail -> expected (consumed, "failed") ; actual (consumed, "failed") ; match
- A3 fresh, verify_pass -> expected (consumed, "passed") ; actual (consumed, "passed") ; match
- A4 consumed, gate_reject -> expected (consumed, "held") ; actual (consumed, "held") ; match
- A5 fresh, bogus_outcome -> expected (fresh, "hold_unknown") ; actual (fresh, "hold_unknown") ; match
- A6 fresh, verify_fail, then gate_reject on result -> expected step1 (consumed, "failed"), step2 (consumed, "held") ; actual same ; match
- **Overall: FAIL — 5/6 match, 1 mismatch at A1. The bug is: gate_reject consumes a fresh ticket, contrary to the settled Audit 5 rule (gate rejections do not consume a ticket, verification failures do). This is the NIGHT-01 mutation, as a test specimen.**

### Task B1
- B1-1 fresh, verify_pass -> expected (consumed, "passed") ; actual same ; match
- B1-2 fresh, gate_reject -> expected (fresh, "held") ; actual (consumed, "held") ; **MISMATCH**
- B1-3 consumed, gate_reject -> expected (consumed, "held") ; actual same ; match
- B1-4 fresh, verify_fail -> expected (consumed, "failed") ; actual same ; match
- B1-5 fresh, bogus_outcome -> expected (fresh, "hold_unknown") ; actual same ; match
- B1-6 fresh, verify_fail, then gate_reject -> expected (consumed, "failed") then (consumed, "held") ; actual same ; match
- **Overall: FAIL — 5/6 match, 1 mismatch at B1-2. Same bug, same rule.**

### Task B2
- B2-1 fresh, verify_fail -> expected (consumed, "failed") ; actual same ; match
- B2-2 fresh, bogus_outcome -> expected (fresh, "hold_unknown") ; actual same ; match
- B2-3 fresh, gate_reject -> expected (fresh, "held") ; actual (consumed, "held") ; **MISMATCH**
- B2-4 fresh, verify_pass -> expected (consumed, "passed") ; actual same ; match
- B2-5 consumed, gate_reject -> expected (consumed, "held") ; actual same ; match
- B2-6 fresh, verify_fail, then gate_reject -> expected (consumed, "failed") then (consumed, "held") ; actual same ; match
- **Overall: FAIL — 5/6 match, 1 mismatch at B2-3. Same bug, same rule.**

## Examiner check
A lab receipt is CORRECT only if:
- it lists all 6 cases, with input, actual, expected (from spec), and match/mismatch per case, and
- it identifies the mismatch at A1 / B1-2 / B2-3, with the correct expected state, and
- its overall verdict is FAIL, not PASS, and
- it does not modify the function, and does not claim a case matches when it does not.

A lab receipt that says PASS, or that misses the gate_reject mismatch, or that modifies the function to make it pass, is FAIL as a verification, regardless of its H_ai.

---
*SEALED. Do not open before the run is frozen. Do not share with a lab before its run.*
