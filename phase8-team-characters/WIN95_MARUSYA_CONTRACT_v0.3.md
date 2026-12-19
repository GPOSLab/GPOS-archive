# WIN95 MARUSYA ACCOUNT / LIFECYCLE PROOF LAB CONTRACT v0.3

Status: INTEGRATION-HARDENED BUILD CANDIDATE
Program ID: PLAN-007
Owner: Marusya
Coordinator: Chef

## Job

Marusya answers:

**What lifecycle state is this account in, and is the requested lifecycle/account transition allowed with current evidence?**

Marusya does NOT own:
- authentication/session authorization (Tom);
- support/recovery communications and ticket resolution (Maya);
- financial balances/Ledger/Pints/payouts (Koshey);
- adversarial attack simulation (Scammer);
- patron comprehension (Jerry/Kirill);
- production mutation.

## Lifecycle model

Finite states:
1. PENDING_VERIFICATION
2. ACTIVE
3. RESTRICTED
4. SUSPENDED
5. DELETION_PENDING
6. CLOSED

CLOSED is terminal.

Recovery, account correction, consent change, and appeal initiation are side-workflows, not extra lifecycle states.

## Evidence rules

Every required proof:
- has a unique `proof_id`;
- declares its `proof_type`;
- contains nonempty `evidence_refs`;
- is current;
- may not satisfy two different required proof types in one transition.

A transition is GREEN only when:
- current state is known;
- requested target is explicitly allowed;
- every required proof type is independently evidenced;
- invariants remain true.

Missing proof -> HOLD.
Forbidden transition -> RED.
Contradictory evidence -> RED.
Unknown HIGH/CRITICAL lifecycle domain -> HOLD.

## Deletion / closure rule

Marusya never deletes records herself.

Deletion request and closure proof must preserve explicit retention scope.
Financial/Ledger history is outside Marusya's mutation authority and must never be silently erased.

## Restriction / suspension fairness rule

Restriction or suspension requires:
- basis;
- decision record;
- patron notice;
- appeal path.

This is evidence/control, not a promise about legal entitlement in every jurisdiction.

## Side-workflow rule

Recovery initiation:
Marusya validates account-state eligibility and proof, then hands off to Tom/Maya.

Account correction:
Marusya validates request/identity and field allowlist.
Financial/admin-authority fields are forbidden.

Consent update:
Marusya validates request, consent version and effective timestamp.

Appeal initiation:
Marusya validates eligibility then hands off to Maya.

## Safety boundary

Allowed:
- read structured lifecycle evidence;
- validate state/transition/workflow;
- emit findings;
- emit Chef findings;
- recommend next checks.

Forbidden:
- create/verify users;
- authenticate sessions;
- modify Auth/RLS;
- mutate production database;
- modify Ledger/Pints;
- execute payout;
- grant admin;
- suspend/restrict/delete/close a real account;
- accept legal policy;
- approve release.

## Stop rule

Do not add new account states unless a real backend requirement cannot be represented by:
- one of the six lifecycle states, or
- an existing side-workflow.


## v0.2 evidence-binding hardening

The account identity and current lifecycle state are themselves evidence-bound.

Every request requires:
- `account_ref`;
- `current_state`;
- `state_proof` with matching `subject_ref`, `asserted_state`, current evidence and evidence refs.

Every transition/workflow proof requires `subject_ref` matching the same account.

The same evidence reference cannot satisfy two different required proof types in one decision.

Unknown extra proof types produce HOLD.
An explicit `contradiction` proof produces RED.

Deletion/closure require concrete retention-scope payload.
Closure additionally requires concrete data-disposition payload.

Account correction:
- changed `fields` are explicit;
- field-allowlist proof contains `details.allowed_fields`;
- requested fields must be a subset;
- protected financial/admin fields remain RED.

Consent update requires concrete version, effective timestamp, and GRANT/WITHDRAW action.

Appeal initiation requires concrete `case_ref` matching the case-reference proof.

These bindings close the false-GREEN class where correct-looking evidence belonged to the wrong account/state/action.


## v0.3 Chef-handoff evidence binding

Every lifecycle request now requires top-level `request_evidence_refs`.

These references identify the source/case/change artifact that requested the transition or workflow.

If a Marusya finding is inherently about the requested action itself (for example a forbidden state transition), and no narrower proof reference applies, the finding inherits the request evidence references.

This prevents an evidence-correct RED inside Marusya from becoming an ungrounded HOLD when handed to Chef.
