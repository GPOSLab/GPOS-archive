# WIN95 BUILD CHECKPOINT v0.3

Program ID: OPS-008
Shortcut: BUILD CHECKPOINT
Role: On-demand verification entry point during construction.

## Process

BUILD CHUNK
→ declare checkpoint
→ Chef dispatch
→ validate smallest sufficient specialist set
→ Runner executes only supplied Registry-approved specialist tasks
→ Chef correlates evidence
→ emit checkpoint record
→ Day/Night consume that record

## Safety rules

- BUILD CHECKPOINT never writes backend code.
- It never invents specialist inputs.
- It never mutates production.
- It never invokes Updater/Governed Apply.
- It never substitutes itself for Chef.
- It never upgrades Chef YELLOW/HOLD to GREEN.
- It never calls unselected specialists “just in case.”
- Missing required specialist tasks -> HOLD.
- Active write/build lock -> HOLD in EXECUTE mode.
- PLAN mode may run while work is active, but is informational only and returns BLUE.

## Scope rule

Chef chooses reviewers/checks from the existing Registry/routing policy.
BUILD CHECKPOINT maps only executable specialist reviewers:

Jenny -> WIN95-006
Tom -> PLAN-002
Koshey -> PLAN-003
Scammer -> PLAN-004
Jerry/Kirill -> PLAN-005
Marusya -> PLAN-007
Maya -> PLAN-008

Chef and WIN95 are orchestration roles and do not create extra specialist tasks.
Professor Farnsworth and other non-program reviewers are carried forward as pending manual/milestone review, never fabricated.

## Completion states

GREEN:
- Chef dispatch GREEN;
- all selected executable specialist programs supplied exactly once;
- all specialist executions GREEN;
- no pending non-program reviewer;
- correlation has no blocker.

YELLOW:
- Chef dispatch YELLOW, a specialist is YELLOW, or a non-program reviewer remains pending.
- Work may continue only with the residual explicitly carried forward.

ORANGE:
- significant residual requiring fix before expanding scope.

RED:
- evidence-backed defect or contradiction. Stop affected workstream.

HOLD:
- missing/stale evidence, active write lock, incomplete required specialist coverage, malformed task, or unresolved machinery problem.

BLUE:
- PLAN mode only; no verification claim.

## Shift handoff

Every EXECUTE result emits a `shift_handoff` object containing:
- checkpoint identity;
- changed components/domains;
- threat-ordered state;
- Chef-selected checks;
- executed specialist programs;
- unresolved findings;
- evidence refs;
- `consume_by = ["Day","Night"]`.

Day/Night must consume this before deciding whether to repeat tests.

## 5 / 13 rule

An optional `integration_sequence` may be supplied.
- divisible by 5 -> I5_due = true;
- divisible by 13 -> I13_due = true.

Until Operations Clock owns the counter, the field is optional and must not be fabricated.

However, once `integration_sequence` is supplied:
- if I5 is due, `integration_gate_evidence.I5` must be GREEN with evidence refs;
- if I13 is due, `integration_gate_evidence.I13` must be GREEN with evidence refs;
- missing or non-GREEN due-gate evidence -> HOLD.

This prevents a declared 5th/13th integration from bypassing the standing integration policy.


## v0.2 specialist-task binding

Every supplied specialist Runner task must contain a top-level:

`checkpoint_binding = {checkpoint_id, project_id, domains, changed_components, evidence_refs}`

The values must exactly match the checkpoint request after normalization.

This prevents a valid result from a different change, component, domain or evidence set from being reused to make the current checkpoint GREEN.

Specialist tasks must also use operation `analyze`; BUILD CHECKPOINT does not expose specialist-specific alternate operations.

## Correlation handoff

The shift handoff carries Chef `root_causes`, `contradictions`, and `issues` from correlation, rather than pretending Chef returns a flat finding list.


## Audit-selection note

Chef `selected_checks` are preserved in the checkpoint and shift handoff.
BUILD CHECKPOINT does **not** falsely label them as executed.
They remain available for Day/Night or a separately invoked audit control.
Chef's own routing state is still part of checkpoint state, so its caution cannot be erased.
