# BEERLICITY — BACKEND START FREEZE v1

**Source baseline:** beerlicity-v11.12-SUPPORT-COMPLAINTS-PASS(1).zip  
**Purpose:** Canonical handoff from frozen frontend architecture to backend implementation.  
**Frontend status:** Do not redesign. Root v11.12 files remain the protected frontend baseline.

## 1. Canonical production flow
Patron → Auth Account → Profile / Eligibility / Consent → Offer Session → Authenticated Provider Callback → Provider Transaction → Reward Ledger Event → Pending → Available → Payout Reservation → Payout Event → Paid / Failed / Manual Review.

Support cases, Missing Pints claims, security reviews, notifications and audit events reference these records. They do not create alternate balances.

## 2. Server-authoritative Pints
- The browser may display Pints but never owns or proves a balance.
- No user-editable `pointsBalance` or equivalent may be authoritative.
- Balances are computed from server-controlled, append-only ledger events.
- localStorage remains demo/UI-preference storage only and must never authorize earning, payout, eligibility or account-review decisions.
- Analytics never becomes the Ledger.

## 3. Reward lifecycle
Primary patron lifecycle: **Pending → Available → payout**.

Internal supporting states may include Tracking, Payout Requested/Reserved, Paid, Reversed, Rejected and Manual Review, but patron-facing vocabulary must remain canonical across Pints, Ledger, Till, notifications and support.

Every financial state transition records source/actor, timestamp, prior state, resulting state, amount and reason/reference.

## 4. Provider transaction integrity
- Provider callbacks are untrusted until authenticated/verified server-side.
- Every provider transaction uses a provider-scoped unique idempotency key.
- Duplicate/replayed callbacks resolve to the existing transaction/event and cannot mint duplicate Pints.
- A browser click, redirect or locally asserted completion never substitutes for the provider's configured payable qualifying event.
- Provider-specific rules may be stricter than Beerlicity defaults.
- Provider secrets never enter HTML, client JavaScript, localStorage or public config.

## 5. Payout integrity
- Creating a payout request and reserving the matching Available Pints is one atomic database transaction.
- Concurrent payout requests cannot spend the same Pints.
- Every payout has an immutable Beerlicity payout ID; external processor reference is stored separately.
- Reserved Pints are no longer spendable while the payout is active.
- Processor/network failures restore value safely or move the case to Manual Review; value may not silently disappear.
- Creation, submission, retry, processor callback and state transition are idempotent.
- Post-payout provider reversals preserve history and trigger proportional review rather than automatic guilt/debt/ban.

## 6. Fraud and account review
- Fraud signals create review context; they do not mutate the Ledger directly.
- Shared IP, household, device family, workplace, school, hotel or carrier network is not by itself grounds for permanent ban or forfeiture.
- VPN/network/device signals may contribute to risk assessment but should be corroborated where practical.
- Restrictions should be scoped, reversible where appropriate, reasoned and reviewable.
- Sensitive payout/security changes may require re-authentication or additional review.
- Support/admin Pint corrections are append-only manual ledger events; balances are never overwritten.

## 7. Missing Pints and support
- Every active case has an owner/next responsible party and visible patron-facing status.
- Beerlicity remains the primary user-facing owner for Beerlicity reward/account issues wherever reasonably possible.
- Cases preserve an auditable timeline of submission, evidence requests, responses, escalation, decision, adjustments, appeal/reopen and closure.
- Material decisions include an understandable reason category and next steps where appropriate.
- Appeals must support meaningful fresh review where new evidence/error is possible.
- Support staff have least-privilege access and may not access passwords, payout credentials, provider secrets or unrelated personal data.
- Financial support resolutions use controlled Ledger adjustments linked to the case.

## 8. Privacy and data minimization
- Collect only data needed for account operation, eligibility, rewards, payouts, support, security, provider compliance, legal/accounting obligations or explicitly enabled optional features.
- Each production data category requires retention/deletion/anonymization rules before launch.
- Account deletion distinguishes removable profile information from records legitimately retained for finance/disputes/fraud/accounting/legal obligations.
- Logs redact credentials, tokens, callback secrets and signing material.
- Raw provider payload retention is minimized.
- Fraud/risk telemetry is separate from financial Ledger authority.

## 9. Roles and authorization
Initial conceptual roles: Patron, Owner/Admin, Support, Reviewer.

Authorization is enforced server-side on every sensitive request. Support access does not imply payout execution; Reviewer access does not imply unrestricted financial mutation. Public frontend and Back Room remain separate authorization boundaries.

## 10. Configuration over hard-coding
Final launch values remain configurable until verified: supported countries, age/eligibility, payout methods, payout minimums, fees, provider mappings, retention periods, review thresholds, feature flags and contact/legal information.

No placeholder becomes production truth merely because it appears in a demo or historical planning document.

## 11. Frontend/backend contract
The existing Beerlicity frontend identity is frozen: old British pub, carved dark wood, warm amber lantern light, brass, aged parchment, visible barrels/kegs, serif typography and existing responsive interaction patterns.

Backend integration must replace demo data/actions without redesigning the frontend. Every backend-dependent action exposes working, success and failure states; duplicate UI submission prevention supplements rather than replaces backend idempotency.

## 12. Smallest safe first backend implementation
**First live piece: authentication connection plus a minimal profile record with no Pints balance.**

Goal: prove Front Door → Supabase Auth → protected profile lookup works safely before financial data exists.

Initial profile fields should be minimal, for example:
- `user_id` (references auth user; primary/unique identity)
- `display_name` or patron-facing name if actually needed
- `created_at`
- `updated_at`
- optional nonfinancial preference fields only when needed

Do **not** add an authoritative Pint balance to the profile table.

Pass criteria before Step 2:
1. A test user can register/sign in through the chosen auth flow.
2. That user can read only their own patron profile through Row Level Security / equivalent authorization.
3. Another test identity cannot read or modify the first user's profile.
4. No browser action can create or alter Pints.
5. Sign-out removes access to protected profile data.
6. Error/loading/retry states do not expose secrets or imply financial success.

Only after this passes do we design and implement the append-only reward Ledger.

## 13. Dirty Thirteen backend-start audit
1. **Authority:** PASS — browser never authoritative for Pints/payouts.
2. **Ledger integrity:** PASS — append-only financial events; no direct balance overwrite.
3. **Reward lifecycle:** PASS — Pending → Available → payout preserved.
4. **Provider replay safety:** PASS — provider-scoped idempotency required.
5. **Payout concurrency:** PASS — atomic reservation required.
6. **Failure recovery:** PASS — failed payouts restore/reserve safely; history preserved.
7. **Fraud fairness:** PASS — no single-signal automatic household/IP/device guilt.
8. **Appeals/support:** PASS — ownership, reasons, timeline and meaningful review preserved.
9. **Privacy:** PASS — minimization, retention rules, log redaction and telemetry separation preserved.
10. **Least privilege:** PASS — Patron/Admin/Support/Reviewer boundaries preserved.
11. **Provider readiness:** PASS WITH LAUNCH GATE — real operator/contact/eligibility/payout configuration still required before applications/live claims.
12. **Frontend freeze:** PASS — backend integration contract explicitly forbids redesign.
13. **First-step blast radius:** PASS — first implementation contains no financial mutation and is independently testable.

## Freeze decision
**READY FOR BACKEND STEP 1.**

The safest implementation order begins with Auth + minimal protected Profile only. No provider callback, Ledger, payout, Missing Pints financial adjustment, fraud automation or live provider application should be activated before that piece is connected and tested.

### Character boundary note
Jenny: backend architecture/QA collaborator.  
Jerry the Mouse: observation/usability inspection only; **no Ledger modification authority**.
