# WIN95 MAYA SUPPORT / RECOVERY / DISPUTE PROOF LAB CONTRACT v0.3

Status: DEEP-HARDENED BUILD CANDIDATE
Program ID: PLAN-008
Owner: Maya
Coordinator: Chef

## Job

Maya answers:

**Is this support/recovery/dispute case complete, evidence-bound, routed to the right authority, and resolved truthfully for the patron?**

Maya does NOT own:
- Auth/session authorization (Tom);
- account lifecycle truth or lifecycle mutation (Marusya);
- Ledger/Pints/payout financial truth or correction (Koshey);
- adversarial attack simulation (Scammer);
- production mutation.

## Finite case types

1. GENERAL_SUPPORT
2. ACCOUNT_RECOVERY
3. ACCOUNT_APPEAL
4. MISSING_PINTS
5. PAYOUT_DISPUTE

Do not invent another case type unless a real backend requirement cannot be represented by one of these.

## Finite case states

OPEN
WAITING_FOR_PATRON
UNDER_REVIEW
ESCALATED
RESOLVED
CLOSED

CLOSED may reopen only to UNDER_REVIEW with a reopen request, new evidence and review owner.

## Evidence binding

Every case request requires:
- `case_ref`;
- `account_ref`;
- `case_type`;
- `current_case_state`;
- `case_state_proof`;
- `case_type_proof`;
- top-level `request_evidence_refs`.

Every proof:
- has a unique `proof_id`;
- names a `proof_type`;
- binds to the same `case_ref` and `account_ref`;
- has current nonempty evidence refs.

Evidence refs cannot be reused across distinct proof types in one decision.

Unknown extra proof -> HOLD.
Explicit contradiction -> RED.

## Intake

GENERAL_SUPPORT needs subject + description + case request.

ACCOUNT_RECOVERY additionally needs recovery channel + recovery request and routes to Tom/Marusya.

ACCOUNT_APPEAL needs the underlying account case reference + appeal request and routes to Marusya.

MISSING_PINTS needs activity reference/date + activity evidence and routes to Koshey.

PAYOUT_DISPUTE needs payout reference + payout evidence and routes to Koshey.

## Resolution authority

Maya may resolve GENERAL_SUPPORT herself with an evidence-backed response.

Maya cannot decide:
- whether authentication/recovery actually succeeds;
- whether an account suspension/restriction is overturned;
- whether Pints must be credited;
- whether a payout is valid/reversed/paid.

For those, `resolution_authority` evidence must name the required specialist.

## Patron-truth rule

A case cannot become RESOLVED without:
- resolution record;
- patron notice;
- correct resolution authority.

A case cannot become CLOSED without prior RESOLVED state and closure notice.

No false success message merely because a ticket was received or escalated.

## Safety boundary

Allowed:
- read structured support evidence;
- validate case intake/state/transition;
- validate routing and specialist authority;
- emit findings and Chef findings;
- recommend next checks.

Forbidden:
- modify Auth/RLS;
- reset passwords;
- change account lifecycle;
- modify Ledger/Pints/payouts;
- award missing Pints;
- execute/refund payout;
- close/restrict/suspend/delete a real account;
- mutate production database;
- accept policy;
- approve release.

## Stop rule

Do not turn Maya into:
- another account state machine;
- another Ledger engine;
- another Chef;
- a ticketing database.

She is an evidence and resolution-flow proof lab.


## v0.2 semantic evidence hardening

A proof wrapper is not enough.

### Global proof identity
`case_state_proof`, `case_type_proof`, and every regular proof require unique `proof_id` values.
The same evidence reference cannot be reused to satisfy different semantic proof roles.

### Intake semantic binding
- ACCOUNT_RECOVERY: recovery proof binds exact `recovery_channel`.
- ACCOUNT_APPEAL: account-case proof binds exact `account_case_ref`.
- MISSING_PINTS: activity evidence binds exact `activity_ref` and `activity_date`.
- PAYOUT_DISPUTE: payout evidence binds exact `payout_ref`.
- GENERAL_SUPPORT: case request binds subject.

### Waiting / review / escalation
WAITING_FOR_PATRON requires a concrete requested-items list and patron-visible message.

UNDER_REVIEW requires concrete review owner evidence when the transition rule calls for `review_owner`.

ESCALATED requires concrete reason, allowed case-specific target, and patron-visible message.

### Resolution
RESOLVED requires:
- concrete `resolution_outcome`;
- concrete patron-visible message;
- correct authority;
- proof details matching those values.

ACCOUNT_RECOVERY, ACCOUNT_APPEAL, MISSING_PINTS and PAYOUT_DISPUTE additionally require a specialist `authority_decision_ref`.

### Closure / reopen
CLOSED requires a concrete closure message and closure record that confirms the case was closed from RESOLVED.

Reopen requires concrete reason, summary of new evidence and review owner.

These rules stop evidence labels from becoming empty green boxes.


## v0.3 review-return hardening

Two deeper handoff gaps were found after the v0.2 false-GREEN retest:

1. WAITING_FOR_PATRON -> review could accept a patron_response wrapper without proving what the patron actually supplied.
2. ESCALATED -> review could accept a specialist_response wrapper without proving which allowed specialist answered or which response was received.

v0.3 requires:
- `patron_response_summary` matching patron-response proof details whenever `patron_response` is required;
- `responding_specialist` and `specialist_response_ref` whenever `specialist_response` is required;
- responding specialist must be one of the case-type's allowed escalation targets;
- specialist-response proof details must match both specialist and response reference.

No new case states or case types were added.
