# WIN95 KOSHEY — TREASURY / LEDGER / PINTS / PAYOUT PROOF LAB CONTRACT v0.2

Status: RELEASE CANDIDATE
Implementation: Koshey v0.5
Shortcut: KOSHEY
Parent: WIN95

## Purpose
Koshey proves that financial state transitions obey current project invariants.
He counts and correlates financial evidence; he never moves money.

## Core proof model
Every proof is scoped to one explicit `account_id`.

Koshey validates:
- integer signed Ledger deltas
- append-only operations
- account isolation
- provider namespaces + transaction IDs
- idempotency keys
- provider <-> Ledger bidirectional bindings
- Pints/reward lifecycle transitions
- payout lifecycle transitions
- payout debit back-links
- payout atomicity evidence
- reversals and double-reversal prevention
- complete reconciliation scope
- opening/intermediate/closing balance safety
- surface-specific mandatory coverage
- current dedicated invariant evidence

A globally balanced total does not excuse a wrong patron/account balance.

## Financial surfaces
- ledger
- pints
- provider
- payout
- reversal
- reconciliation

Declaring multiple financial domains makes every declared surface contribute its own:
- minimum coverage
- required invariant assertions
- dedicated assertion evidence

This prevents integrated checks from hiding behind one primary surface.

## Required invariant proof
Beerlicity currently requires current dedicated evidence for:
- server_financial_authority_preserved
- integer_amounts_preserved
- append_only_ledger_preserved
- complete_reconciliation_scope

Surface-specific proof:
- ledger -> ledger_uniqueness_enforced
- pints -> reward_state_machine_enforced
- provider -> provider_idempotency_enforced
- payout -> atomic_payout_enforced
- reversal -> reversal_uniqueness_enforced
- reconciliation -> complete_reconciliation_scope

A boolean `true` without dedicated current assertion evidence is HOLD, not GREEN.

## Provider rules
A provider transaction requires:
- provider_id
- provider_transaction_id
- account_id
- idempotency_key
- positive integer amount
- exactly one Ledger CREDIT event
- exact amount/account/provider/transaction/idempotency back-link

Transaction IDs are unique within provider namespace.
Idempotency keys are unique in the supplied Beerlicity financial scope.
Provider-bound Ledger events without matching provider records are RED.

## Ledger rules
Allowed operation: APPEND only.

CREDIT:
- integer delta > 0

DEBIT:
- integer delta < 0

REVERSAL:
- exact target event required
- exact opposite amount
- one reversal per original event
- reversal-of-reversal forbidden

ADJUSTMENT:
- currently DISABLED for Beerlicity
- any adjustment event is RED until a separate governed adjustment workflow is implemented

## Pints / reward lifecycle
Valid states are adapter-controlled.

Current Beerlicity states:
TRACKING
PENDING
AVAILABLE
PAYOUT_PENDING
PAID
REVERSED
REJECTED
MANUAL_REVIEW

Transitions are adapter-controlled.
Transitions that create available value require an exact Ledger CREDIT back-linked by reward_id/account.
AVAILABLE -> REVERSED requires an exact Ledger REVERSAL of the original credit.
Reward transition IDs are unique and same-reward sequence/state chains must remain continuous.

## Payout rules
Valid transitions are adapter-controlled.

Current core path:
REQUESTED -> PENDING
PENDING -> PAID
PENDING -> FAILED
PENDING -> REJECTED
PAID -> REVERSED

Committed debit is:
- required for PAID
- forbidden for REQUESTED/PENDING/FAILED/REJECTED

A paid payout debit must:
- be a Ledger DEBIT
- equal negative payout amount
- be in the same account
- back-link to payout_id
- not be reused by another payout

PAID -> REVERSED requires exact compensating REVERSAL.

ATOMIC is not a magic word.
ATOMIC requires dedicated current evidence using an approved behavioral/transaction proof kind.

## Reconciliation
Reconciliation is account-scoped.
It must:
- reference supplied Ledger events exactly once
- omit no Ledger event in the declared proof scope
- conserve opening + ordered event deltas = closing
- never open, pass through, or close below zero while Beerlicity negative balances are disabled
- carry current evidence
- be backed by the complete_reconciliation_scope invariant proof

A zero-activity reconciliation may be GREEN when current evidence proves the scope is complete.

## Unknown domains
HIGH/CRITICAL unknown financial domains -> HOLD.
LOW/MEDIUM unknown domains -> YELLOW.

## Safety
Koshey may:
- read/analyze financial evidence
- emit Chef-compatible findings
- route relevant specialists/checks

Koshey may NOT:
- modify Ledger
- award/remove Pints
- execute payout
- reverse transactions
- create provider credits
- modify production DB
- approve release
- perform automatic financial mutation

## Integration gates
I5:
Provider -> Ledger -> Pints/Balance -> Payout -> Reconciliation

I13:
Final 13-seat cross-integration gate using four blind groups of three unique reviewers plus Senior #13.

I5 and I13 are evidence gates, not ceremonial counts.

## Motto
Count every coin twice; move none.
