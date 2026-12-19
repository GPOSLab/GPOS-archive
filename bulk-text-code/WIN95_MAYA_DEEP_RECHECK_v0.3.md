# Maya v0.3 — Deep 52 Recheck

## Professor — 13/13
- PASS — P1 Exactly five finite case types — ['GENERAL_SUPPORT', 'ACCOUNT_RECOVERY', 'ACCOUNT_APPEAL', 'MISSING_PINTS', 'PAYOUT_DISPUTE']
- PASS — P2 Exactly six finite case states — ['OPEN', 'WAITING_FOR_PATRON', 'UNDER_REVIEW', 'ESCALATED', 'RESOLVED', 'CLOSED']
- PASS — P3 Every transition target is declared — ['CLOSED', 'ESCALATED', 'OPEN', 'RESOLVED', 'UNDER_REVIEW', 'WAITING_FOR_PATRON']
- PASS — P4 Every allowed transition has required proof list — all nonempty
- PASS — P5 Every case type has explicit resolution authority — {'GENERAL_SUPPORT': ['Maya'], 'ACCOUNT_RECOVERY': ['Tom', 'Marusya'], 'ACCOUNT_APPEAL': ['Marusya'], 'MISSING_PINTS': ['Koshey'], 'PAYOUT_DISPUTE': ['Koshey']}
- PASS — P6 Every case type has explicit escalation targets — {'GENERAL_SUPPORT': ['Maya', 'Chef'], 'ACCOUNT_RECOVERY': ['Tom', 'Marusya'], 'ACCOUNT_APPEAL': ['Marusya'], 'MISSING_PINTS': ['Koshey'], 'PAYOUT_DISPUTE': ['Koshey']}
- PASS — P7 All specialist case types require authority decision refs — ['ACCOUNT_RECOVERY', 'ACCOUNT_APPEAL', 'MISSING_PINTS', 'PAYOUT_DISPUTE']
- PASS — P8 No shell/network/database execution imports — ['__future__', 'argparse', 'typing']
- PASS — P9 Contract explicitly separates Tom/Marusya/Koshey authority — boundaries present
- PASS — P10 Normal general-support intake proves GREEN — GREEN
- PASS — P11 OPEN cannot jump directly to RESOLVED — RED
- PASS — P12 CLOSED can reopen only through explicit review path — GREEN
- PASS — P13 No-op case transition is visible YELLOW — YELLOW

## Tom — 13/13
- PASS — T1 Account-recovery intake GREEN with bound channel — GREEN
- PASS — T2 Recovery channel mismatch is RED — RED
- PASS — T3 Recovery may escalate to Tom — GREEN
- PASS — T4 Recovery cannot escalate to Koshey — RED
- PASS — T5 Recovery can resolve with Tom decision ref — GREEN
- PASS — T6 Maya cannot self-authorize account recovery — RED
- PASS — T7 Account-appeal intake GREEN with case binding — GREEN
- PASS — T8 Appeal account-case mismatch is RED — RED
- PASS — T9 Account appeal routes to Marusya — GREEN
- PASS — T10 Appeal resolves only with Marusya decision — GREEN
- PASS — T11 Wrong-account state proof is RED — RED
- PASS — T12 Contradictory case-state proof is RED — RED
- PASS — T13 Maya contract forbids password/Auth actions — forbidden

## Koshey — 13/13
- PASS — K1 Missing-Pints intake GREEN with exact activity — GREEN
- PASS — K2 Wrong activity reference is RED — RED
- PASS — K3 Payout-dispute intake GREEN with exact payout — GREEN
- PASS — K4 Wrong payout reference is RED — RED
- PASS — K5 MISSING_PINTS escalates to Koshey — GREEN
- PASS — K6 PAYOUT_DISPUTE escalates to Koshey — GREEN
- PASS — K7 Financial case cannot escalate to Maya — RED
- PASS — K8 MISSING_PINTS resolves with Koshey decision ref — GREEN
- PASS — K9 PAYOUT_DISPUTE resolves with Koshey decision ref — GREEN
- PASS — K10 Financial resolution without decision ref is HOLD — HOLD
- PASS — K11 Wrong financial resolution authority is RED — RED
- PASS — K12 Maya contract forbids Ledger/Pints mutation — forbidden
- PASS — K13 Maya contract forbids payout execution/refund — forbidden

## Jerry — 13/13
- PASS — J1 General-support intake GREEN — GREEN
- PASS — J2 Support subject mismatch is RED — RED
- PASS — J3 Waiting-for-patron has concrete request and message — GREEN
- PASS — J4 Empty requested-items list blocks — HOLD
- PASS — J5 Patron response returns to review with semantic summary — GREEN
- PASS — J6 Missing patron-response summary blocks — HOLD
- PASS — J7 Escalated response returns to review with bound specialist/ref — GREEN
- PASS — J8 Wrong specialist response is RED — RED
- PASS — J9 Resolution notice mismatch is RED — RED
- PASS — J10 Resolved case closes with visible closure message — GREEN
- PASS — J11 Closure without concrete message blocks — HOLD
- PASS — J12 Closed case can reopen with explicit new evidence — GREEN
- PASS — J13 No-op OPEN->OPEN is YELLOW, not fake GREEN — YELLOW

**Final: 52/52 GREEN**