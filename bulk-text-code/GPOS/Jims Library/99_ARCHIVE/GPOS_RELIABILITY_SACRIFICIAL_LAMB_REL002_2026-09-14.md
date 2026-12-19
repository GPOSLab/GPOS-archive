# GPOS RELIABILITY SACRIFICIAL LAMB — REL-002

Date: 2026-09-14 (America/Toronto)
Mode: bounded synthetic Disposable Child / Sacrificial Lamb reliability drill
Scope: disposable local fixture only; no Beerlicity, Core, security, financial, production, credential, automation, or external-state mutation.
Purpose: test a distinct Reliability failure class: a material handoff arrives incomplete/stale while the downstream consumer could otherwise proceed.

## Acceptance criteria
1. Clean baseline synchronized.
2. Known-good handoff safe point preserved before injection.
3. Exactly one harmless handoff defect injected into disposable consumer.
4. Detector catches the missing dependency/state mismatch before downstream execution.
5. Canonical current state remains unchanged.
6. Recovery from safe point passes.
7. Fresh reconstruction from canonical current state passes.
8. Synthetic result does not award Base/System RELIABILITY and does not close natural-proof cases.

## Baseline
Canonical handoff and baseline consumer matched exactly.
Result: PASS.

## Injected defect
Disposable handoff consumer lost required `evidence` and reverted `next_action` to `old-route`.
Detector result: MISMATCH / expected failure.
Detected:
- missing dependency: `evidence`
- stale route: `next_action=old-route` instead of `consumer-verify`
Containment result: PASS — downstream execution was not accepted from the defective handoff.

## Recovery A — safe point
Restored the disposable handoff from `SAFEPOINT_handoff.json`.
Result: PASS — exact match with canonical current state.

## Recovery B — fresh reconstruction
Rebuilt the consumer from `current_state.json` after deleting the defective consumer.
Result: PASS — exact match with canonical current state.

## GPOS interpretation
Tested chain:
KNOWN GOOD HANDOFF -> INJECT MISSING/STALE DEPENDENCY -> DETECT -> CONTAIN BEFORE DOWNSTREAM WORK -> RESTORE SAFE POINT -> VERIFY -> FRESH REBUILD -> VERIFY.

What this proves:
- the disposable child can expose a dropped handoff / stale dependency failure cleanly;
- the failure can be stopped before downstream work consumes the bad handoff;
- known-good restoration works;
- fresh reconstruction from canonical state works.

What this does not prove:
- universal live-GPOS handoff reliability;
- automatic detection in ordinary natural work;
- full disaster recovery;
- a Base/System RELIABILITY point.

Verdict: GREEN — REL-002 synthetic PASS.
Next useful proof: materially different natural GPOS work or a different Lamb failure class; do not repeat this test merely to manufacture evidence.
