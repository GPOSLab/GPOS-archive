# BEERLICITY — BASEMENT CHECKPOINT

Date: 2026-09-06
Status: Front Door / Account Foundation FROZEN

## Live verified state
- Auth users: 2
- Confirmed users: 2
- Profiles: 2
- Policy acceptances: 2
- Users without profile: 0
- Users without policy acceptance: 0
- public.profiles: RLS ON
- public.policy_acceptances: RLS ON
- Private backend helpers:
  - beerlicity_private.create_profile_for_new_user
  - beerlicity_private.record_signup_policy_acceptance

## Applied migrations
1. 20260905005321 — lock_down_rls_auto_enable
2. 20260905010119 — tighten_profiles_table_privileges
3. 20260905010410 — create_profile_on_auth_signup
4. 20260905225812 — add_policy_acceptance_audit
5. 20260906063534 — tighten_policy_acceptances_table_privileges
6. 20260906070259 — harden_future_public_table_defaults
7. 20260906070516 — optimize_policy_acceptances_rls_uid
8. 20260906070636 — move_policy_acceptance_helper_private
9. 20260906070844 — enforce_signup_policy_acceptance

## Frozen QA language
### Frontend / general
- C1 — Dirty Thirteen: fast broad sanity check
- C2 — 13×13: deep general/product/frontend matrix
- C3 — Angry Jury: patron/staff/human-perspective testing

### Backend / Power Basement
- C4 — Cellar Thirteen: focused database/backend integrity inspection
- C5 — Deep Basement Cleaning: 13 backend systems × 13 attack/proof methods = 169 backend checks

### Cross-check layer
- XC5 — correlate C1–C5 for gaps, overlap, contradictions, dependencies and false GREENs

## Locked backend rules carried forward
- Server is authority for Pints and financial state.
- Browser must never directly control balances or Ledger writes.
- Pending → Available → payout lifecycle.
- Provider transactions must be idempotent.
- Payouts must be atomic and replay-safe.
- Fraud signals are evidence, not automatic guilt.
- Missing Pints corrections are append-only Ledger events, never balance overwrites.
- Least privilege and RLS by default.
- Future public tables receive no anon/authenticated privileges automatically.
- Jerry the Mouse must NEVER modify the Ledger.

## Next starting point
Reward Ledger foundation.

Do not start from a mutable profile balance or pointsBalance field.
Begin with the immutable/server-authoritative Ledger design, then apply C4 before freeze and C5 when enough financial machinery exists to justify the full 169-check backend matrix.

## Week-end note
The current account/front-door foundation passed final C1 → C2 → C3 and is frozen. The next session should begin from this checkpoint rather than redoing the already-verified account work.
