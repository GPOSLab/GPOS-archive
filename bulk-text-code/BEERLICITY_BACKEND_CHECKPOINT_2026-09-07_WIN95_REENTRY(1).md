# BEERLICITY — BACKEND RE-ENTRY CHECKPOINT

Date: 2026-09-07
Status: VERIFIED REBASELINE — WIN95 1.0 POST-FREEZE
Source of truth: GitHub main + live Supabase project `Beerlicity pub`

## 1. Team briefing / operating model

- WIN95 1.0 is frozen and immutable.
- Professor Farnsworth = Technical Head.
- Chef = Operations Head.
- Existing specialists keep their current domains and boundaries.
- BUILD CHECKPOINT is used after a meaningful build chunk, not as ceremony.
- Day/Night shifts verify and correlate; they do not replace construction.
- No new staff, scheduler, audit layer, or speculative WIN95 infrastructure.

## 2. GitHub / migration state

GitHub repository: `Jopa66613/Beerlicity`
Default branch: `main`

A recovery commit on 2026-09-07 restored the 18 live Supabase migration versions to source control and corrected the drifted migration timestamp without applying a new database migration.

Live Supabase currently reports 18 applied migrations, through:

1. 20260905005321 — lock_down_rls_auto_enable
2. 20260905010119 — tighten_profiles_table_privileges
3. 20260905010410 — create_profile_on_auth_signup
4. 20260905225812 — add_policy_acceptance_audit
5. 20260906063534 — tighten_policy_acceptances_table_privileges
6. 20260906070259 — harden_future_public_table_defaults
7. 20260906070516 — optimize_policy_acceptances_rls_uid
8. 20260906070636 — move_policy_acceptance_helper_private
9. 20260906070844 — enforce_signup_policy_acceptance
10. 20260906125121 — create_private_reward_accounts
11. 20260906125455 — create_reward_account_on_auth_signup
12. 20260906125900 — create_private_reward_ledger_foundation
13. 20260906134434 — create_append_earn_pending_v1
14. 20260906160049 — create_release_available_v1
15. 20260906161543 — create_reverse_pending_and_guard_release_balance
16. 20260906163132 — create_reverse_available_v1
17. 20260906182100 — create_provider_transaction_audit_foundation
18. 20260906182206 — harden_provider_transaction_identity_whitespace

## 3. Current live database foundation

### Public / patron-facing protected tables

- `public.profiles` — RLS ON
- `public.policy_acceptances` — RLS ON

Current public policies remain own-row SELECT policies for authenticated patrons.

### Private financial/provider tables

- `beerlicity_private.reward_accounts`
- `beerlicity_private.reward_ledger_entries`
- `beerlicity_private.provider_transactions`
- `beerlicity_private.provider_transaction_events`

Private tables are intentionally outside the exposed public schema.

## 4. Current private functions

- `append_earn_pending_v1`
- `append_release_available_v1`
- `append_reverse_pending_v1`
- `append_reverse_available_v1`
- `create_profile_for_new_user`
- `record_signup_policy_acceptance`
- `prevent_reward_ledger_mutation`
- `prevent_provider_audit_mutation`

All inspected private functions are `SECURITY DEFINER`, use an empty `search_path`, and currently expose EXECUTE only to `postgres` in their ACL.

The signup profile function also creates the matching private reward account.

## 5. Ledger / provider invariants verified live

Live counts at checkpoint:

- Reward accounts: 2
- Reward Ledger entries: 0
- Provider transactions: 0
- Provider transaction events: 0

Verified structural checks:

- orphan Ledger entries: 0
- orphan provider transactions: 0
- orphan provider events: 0
- accounts with negative Pending aggregate: 0
- accounts with negative Available aggregate: 0
- duplicate `(provider_key, provider_transaction_id)` identities: 0
- duplicate provider-event idempotency keys: 0

The Ledger table has append-only UPDATE/DELETE blocking.
Provider transactions/events have append-only UPDATE/DELETE blocking.

Provider transaction identity is unique within provider namespace.
Provider event idempotency key is globally unique in the current audit table.
Whitespace hardening is applied to provider transaction IDs and provider event idempotency keys.

## 6. Current provider architecture state

The current provider audit foundation is real, but it is not yet the full provider-session / expected-transaction layer described in the provider callback contract.

Current `provider_transactions` fields:

- `id`
- `provider_key`
- `provider_transaction_id`
- `reward_account_id`
- `created_at`

The provider callback contract says the callback should refer to a pre-existing server-side expected transaction/session and must not choose the authoritative reward account itself.

The contract also anticipates server-owned session metadata such as placement/partner reference, opaque external-user reference, test/debug flag, expiry, and session state where genuinely needed.

Therefore the next implementation should **complete/harden the existing `provider_transactions` foundation**, not create a second overlapping provider-session table unless evidence proves a separate entity is necessary.

## 7. Current advisor findings

### Security

YELLOW:
- Supabase leaked-password protection is disabled.

This is an Auth-security configuration warning. It should be addressed before production readiness but does not invalidate the private Ledger/provider foundation.

### Performance

INFO:
- `provider_transactions_reward_account_idx` is currently unused.

There are zero provider transactions, so this is not evidence that the index is unnecessary. Do not remove it merely because it has not yet been exercised.

## 8. Supabase-current practice note

Current Supabase guidance continues to require both grants and RLS for exposed tables. New public-schema Data API exposure behavior is changing during 2026, reinforcing Beerlicity's existing strategy of keeping financial/provider tables private and explicitly controlling public grants.

## 9. RYG checkpoint verdict

GREEN:
- GitHub/live migration history aligned at 18 migrations.
- Reward-account and append-only Ledger foundation exists.
- Pending -> Available and reversal primitives exist.
- Provider transaction/event audit foundation exists.
- Private financial/provider tables remain out of public schema.
- Structural orphan/duplicate/negative aggregate checks are clean.
- Append-only protections are present.

YELLOW:
- Leaked-password protection disabled.
- Provider expected-transaction/session foundation is only partial.
- No real provider transactions/events have exercised the provider layer yet.
- Real live Auth/browser journey remains a separate deferred physical/live gate where applicable.

RED:
- None proven by this rebaseline.

## 10. Next construction step

**Complete the existing Provider Expected Transaction / Session Foundation v1.**

Rules:

1. Reuse `beerlicity_private.provider_transactions`; do not invent a duplicate session table by default.
2. Reward Account must be resolved server-side.
3. Browser/patron roles cannot write provider ownership or reward authority.
4. Provider + transaction ID remains unique.
5. Add only session metadata that has a concrete provider/security purpose.
6. Keep provider facts separate from Ledger movements.
7. No callback endpoint yet unless expected-transaction lookup/ownership proof is complete.
8. No automatic Pint minting from a provider status.
9. No provider secrets or full raw payloads stored by default.
10. Preserve append-only provider history.
11. Keep test/debug traffic explicitly non-paying.
12. Replays remain idempotent.
13. Run BUILD CHECKPOINT after this meaningful chunk is implemented and verified.

## Freeze instruction

Do not redo the already-frozen account/front-door work.
Do not restart the Ledger from scratch.
Continue from this exact checkpoint.
