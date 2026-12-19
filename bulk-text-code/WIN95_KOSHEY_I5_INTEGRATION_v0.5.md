# WIN95 Koshey v0.5 — I5 Integration Gate

**Baseline integrated chain:** GREEN
**Result: 5/5 PASS**

I5 chain: **Provider → Ledger → Pints/Balance → Payout → Reconciliation**

| Gate | Boundary | Result | Observed |
|---|---|---|---|
| I5-1 | Provider -> Ledger exact binding | **PASS** | RED |
| I5-2 | Ledger -> Pints reward binding | **PASS** | RED |
| I5-3 | Pints/balance -> Payout debit binding | **PASS** | RED |
| I5-4 | Payout -> Atomic transaction proof | **PASS** | HOLD |
| I5-5 | Ledger -> Reconciliation conservation | **PASS** | RED |