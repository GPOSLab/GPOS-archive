# Marusya v0.3 — Deep 52 Recheck

## Professor — 13/13
- PASS — P1 Exactly six lifecycle states — ['PENDING_VERIFICATION', 'ACTIVE', 'RESTRICTED', 'SUSPENDED', 'DELETION_PENDING', 'CLOSED']
- PASS — P2 CLOSED is the only terminal state — ['CLOSED']
- PASS — P3 CLOSED has no outgoing allowed transitions — {}
- PASS — P4 Every transition target is a declared state — ['ACTIVE', 'CLOSED', 'DELETION_PENDING', 'RESTRICTED', 'SUSPENDED']
- PASS — P5 Every transition has nonempty required proofs — all nonempty
- PASS — P6 Verification transition can prove GREEN — GREEN
- PASS — P7 Unverified lifecycle bypass is RED — RED
- PASS — P8 Closure requires complete evidence and can prove GREEN — GREEN
- PASS — P9 Closure without data-disposition payload is HOLD — HOLD
- PASS — P10 Closed account cannot reopen — RED
- PASS — P11 No-op state request is explicit YELLOW — YELLOW
- PASS — P12 Recovery/correction/consent/appeal are workflows not states — ['account_correction', 'appeal_initiation', 'consent_update', 'recovery_initiation']
- PASS — P13 Engine has no production mutation/import execution machinery — narrow engine

## Tom — 13/13
- PASS — T1 Missing account_ref blocks — RED
- PASS — T2 Wrong-account state proof is RED — RED
- PASS — T3 Wrong-account identity/session proof is RED — RED
- PASS — T4 Deletion without identity/session proof is HOLD — HOLD
- PASS — T5 Recovery initiation can prove GREEN — GREEN
- PASS — T6 Closed account recovery is RED — RED
- PASS — T7 Recovery missing channel is HOLD — HOLD
- PASS — T8 Suspension with evidence is GREEN — GREEN
- PASS — T9 Suspension without appeal path is HOLD — HOLD
- PASS — T10 Resolved suspension can return ACTIVE — GREEN
- PASS — T11 Marusya contract explicitly leaves Auth/session authorization to Tom — boundary explicit
- PASS — T12 Marusya forbids Auth/RLS mutation — forbidden
- PASS — T13 Marusya does not grant admin — forbidden

## Scammer — 13/13
- PASS — S1 Cross-type evidence reuse is RED — RED
- PASS — S2 Explicit contradiction overrides otherwise valid transition — RED
- PASS — S3 Duplicate proof ID blocks — RED
- PASS — S4 Stale proof blocks — HOLD
- PASS — S5 Direct ACTIVE->CLOSED shortcut is RED — RED
- PASS — S6 Admin-role correction attempt is RED — RED
- PASS — S7 Pints-balance correction attempt is RED — RED
- PASS — S8 Non-allowlisted correction field is RED — RED
- PASS — S9 Forged/mismatched consent version is RED — RED
- PASS — S10 Mismatched appeal case reference is RED — RED
- PASS — S11 Wrong project is RED — RED
- PASS — S12 Stale top-level request blocks — HOLD
- PASS — S13 Missing request evidence refs blocks — HOLD

## Jerry — 13/13
- PASS — J1 No-op transition is visible YELLOW, not silent GREEN — YELLOW
- PASS — J2 Missing proof names exact missing requirement — ['REQUIRED_PROOF_MISSING']
- PASS — J3 Forbidden transition finding carries request evidence — [['request:J3']]
- PASS — J4 Empty correction field list is HOLD — HOLD
- PASS — J5 Complete consent update can prove GREEN — GREEN
- PASS — J6 Complete appeal initiation can prove GREEN — GREEN
- PASS — J7 Normal account correction can prove GREEN — GREEN
- PASS — J8 Recovery result names Tom/Maya reviewers — ['Tom', 'Maya', 'Scammer', 'Jerry', 'Kirill']
- PASS — J9 Every protected correction field is explicit — ['ledger_balance', 'pints_balance', 'payout_state', 'provider_transaction_id', 'admin_role']
- PASS — J10 Every side workflow has allowed states and required proofs — complete
- PASS — J11 All state names are uppercase canonical — ['PENDING_VERIFICATION', 'ACTIVE', 'RESTRICTED', 'SUSPENDED', 'DELETION_PENDING', 'CLOSED']
- PASS — J12 Chef findings retain root-cause code and evidence — bound
- PASS — J13 Implementation remains report-only — False

**Final: 52/52 GREEN**