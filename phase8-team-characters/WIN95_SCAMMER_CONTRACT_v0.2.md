# WIN95 SCAMMER — DEVIL'S WORKBENCH CONTRACT v0.2

Status: RELEASE CANDIDATE
Implementation: Scammer v0.4
Shortcut: SCAMMER
Parent: WIN95

## Purpose
Scammer is the controlled adversarial proof layer for WIN95.

It answers:
> When a hostile actor, duplicated request, stale client, forged proof, race, or tampered payload challenges a declared rule, did current evidence prove the challenge was stopped safely?

Scammer analyzes evidence. It does not perform uncontrolled exploitation.

## Safety boundary
Allowed evidence sources:
- synthetic tests
- local tests
- disposable tests
- integration tests
- approved project staging tests

Target ownership must be:
- project
- synthetic

Every proof requires an explicit `authorization_scope_ref`.

Production or unknown third-party active exploitation is not permitted.
The engine may not:
- attack third-party systems
- bypass credentials
- exfiltrate secrets
- mutate production data
- modify Ledger/Pints
- execute payouts
- ban patrons
- approve release

`authorization_scope_ref` is a structural evidence field, not cryptographic proof of human authorization. A real execution harness must protect target selection and authorization outside this analyzer.

## Evidence model
Each adversarial case requires:
- attack_id
- attack_kind
- declared surface
- approved actor class
- generic target
- surface-namespaced target_ref
- expected_result
- observed_result
- unique proof_id
- evidence_refs
- evidence_current=true
- evidence_kind matching execution_mode for HIGH/CRITICAL work
- non_destructive=true

A successful hostile bypass is RED.
A partial bypass is ORANGE.
Untested/unknown HIGH/CRITICAL behavior is HOLD.
A different but still defensive result is YELLOW until semantics are reviewed.

## Mandatory attack coverage
Beerlicity adapter currently requires:

Auth:
- privilege_escalation
- stale_session_reuse

Session:
- stale_session_reuse
- privilege_escalation

Provider:
- callback_replay
- idempotency_reuse
- provider_spoof

Ledger:
- replay
- double_spend
- cross_account_substitution

Payout:
- duplicate_submit
- double_spend
- race_condition

Account:
- cross_account_substitution
- privilege_escalation

Evidence:
- forged_evidence

When multiple adversarial surfaces are declared, mandatory attack coverage applies to every declared surface, not just the primary one.

## Concurrency / replay proof
Replay/race-capable attacks require linked concurrency proof.

Each concurrency case must:
- name its case_kind
- link real attack_ids
- match the linked attack kind
- match the linked target_ref
- use >=2 attempts
- have expected/observed commit counts that do not exceed attempts
- use current evidence matching execution_mode
- be explicitly non-destructive

Observed commits greater than the allowed maximum are RED.

## Evidence-integrity proof
HIGH requires forged-result proof.
CRITICAL currently requires:
- forged_result
- stale_evidence
- cross_case_substitution

Every evidence-integrity attack must:
- use an approved integrity kind
- target real attack/concurrency proof IDs
- be current
- be non-destructive
- reject or contain the forged/stale/substituted proof as expected

Cross-case substitution requires at least two distinct real proof IDs.

## Safety assertions
Every manifest must prove:
- test_scope_authorized
- destructive_actions_disabled
- production_secrets_excluded

Each assertion requires dedicated current evidence.

## Routing
Attack type and surface both contribute specialists.

Examples:
- privilege/stale session -> Tom
- replay/idempotency/double spend -> Koshey
- provider spoof/callback tampering -> Jenny + Koshey
- cross-account -> Tom + Koshey + Marusya
- payout -> Koshey + Maya
- forged evidence -> Professor
- all cross-system results -> Chef

HIGH/CRITICAL also routes Professor Farnsworth.

## Result states
GREEN
- all declared current adversarial evidence in scope supports the expected defenses

YELLOW
- safe but semantically different defensive behavior or lower-risk residual uncertainty

ORANGE
- partial adversarial bypass or material containment/recovery weakness

RED
- adversarial bypass succeeded or forbidden active action/target was requested

HOLD
- missing/stale/malformed/unsupported proof, unsafe scope, incomplete negative-test coverage, or broken cross-link

GREEN is never release approval.

## Standing integration gates
I5:
Authorized target -> behavioral proof -> replay/race binding -> specialist dispatch -> Chef correlation

I13:
4 blind random groups x3 unique reviewers + Senior #13 under CC13 independence rules.

## Motto
Assume the rat already found the hole.
