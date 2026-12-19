# Beerlicity — Provider Callback Intake Contract (Draft)

**Status:** Design/preflight only. No live database or GitHub changes made.
**Purpose:** Prepare the next backend sheep safely while Supabase connectivity is unavailable.

## Key design decision

Before Beerlicity accepts a provider callback, Beerlicity should already have created a **server-side provider session / expected transaction**.

That session binds:
- Beerlicity reward account
- provider code
- Beerlicity-generated transaction ID
- provider placement / partner configuration
- opaque external user reference
- creation time and expiry
- test/debug flag
- current provider-session state

The browser may request to start an offer, but it must never choose the authoritative reward account, reward amount, provider status, or transaction ownership.

## Why this comes before the callback writer

A callback should prove:
> “Provider X is reporting status Y for transaction Z that Beerlicity already knows belongs to patron A.”

It should **not** mean:
> “Someone sent transaction Z and said it belongs to patron A, so create money.”

This reduces wrong-user credit, forged transaction ownership, callback tampering, and replay risk.

## Recommended flow

1. Authenticated patron asks to start provider offer.
2. Server resolves the patron's Reward Account.
3. Server creates an immutable Provider Session with a new random transaction ID.
4. Server builds the provider entry URL from server-side configuration.
5. Server signs/hashes the provider entry URL if that provider requires it.
6. Browser receives only the finished provider entry URL.
7. Patron leaves Beerlicity for the provider.
8. Provider later sends a callback/event.
9. Beerlicity verifies the provider-specific signature/hash/IP rules.
10. Beerlicity looks up the **pre-existing** Provider Session by provider + transaction ID.
11. Beerlicity appends an immutable provider-status event.
12. The callback does **not automatically mint Pints** unless a later controlled reward-policy layer says that status is a configured payable qualifying event.
13. Replays return the already-recorded event/transaction result instead of creating duplicate Pints.

## Provider-neutral normalized callback envelope

The future adapter should normalize provider-specific inputs into:
- provider_code
- provider_transaction_id
- provider_event_id / idempotency key when supplied
- normalized_status
- provider_status_raw
- provider_reason_code / short reason
- provider_reward_integer if supplied
- provider_currency_value if supplied
- provider_event_time if supplied
- received_at
- verification_method
- verification_result
- debug_or_test
- placement / partner reference
- raw-payload hash or minimal audit fingerprint if useful

**Do not store provider secrets.**
**Do not store full raw payloads by default.**
**Do not trust caller-supplied Reward Account IDs.**

## Normalized status vocabulary

Suggested internal provider states:
- received
- tracking
- under_review
- approved
- disqualified
- screenout
- overquota
- security_term
- reversed
- rejected
- provider_error
- manual_review

No provider state by itself equals fraud guilt.

## Reward decision boundary

Provider history and Reward Ledger remain separate.

Examples:
- provider = `approved` + configured qualifying event -> controlled `earn_pending`
- provider = `disqualified` -> no reward
- provider = `reversed` while Pending -> controlled `reverse_pending`
- provider = `reversed` after Available -> controlled `reverse_available`
- ambiguous / malformed / conflicting event -> `manual_review`

The provider callback writer should record facts.
The Ledger writer should move Pints.

## TheoremReach-specific notes checked on 2026-09-06

Current TheoremReach publisher documentation shows:
- Beerlicity supplies a unique `transaction_id` on the provider entry URL.
- `external_id` is an additional user-matching layer.
- the entry URL is protected with an HMAC hash.
- callbacks include transaction ID, currency, reward, partner ID, and hash.
- callbacks with `debug=true` are tests and must not credit users.
- reversals are not delivered through the normal Reward Callback; TheoremReach says publishers should use its Event Webhook / reconciliation mechanisms for reversals.
- TheoremReach may offset invalid/fraudulent transactions from money owed to the publisher.

**Architecture consequence:** Beerlicity must support more than one provider event channel per provider and cannot assume one reward callback contains the whole transaction lifecycle.

## TimeWall-specific note checked on 2026-09-06

TimeWall's public publisher site confirms real-time analytics, failed-postback tracking, and postback refiring. A complete current public technical callback schema was not available on the pages checked.

**Architecture consequence:** do not hard-code a historical TimeWall callback format. Use a provider adapter interface and verify the current publisher docs once Beerlicity has provider access.

## First implementation sheep recommended

**Provider Session / Expected Transaction Foundation**

No callback endpoint yet.
No Pints.
No payout.

Minimum invariants:
1. one immutable session ID
2. one Beerlicity-generated provider transaction ID
3. provider + transaction ID unique
4. Reward Account resolved server-side
5. provider code constrained/configured
6. placement/partner reference bounded
7. opaque external user reference
8. test/debug flag explicit
9. created_at server-generated
10. expires_at server-generated/configurable
11. patron/browser roles cannot write it directly
12. UPDATE/DELETE blocked or tightly controlled by append-only state history
13. session cannot itself modify the Reward Ledger

## Review bench

- Jenny — architecture / transaction ownership
- Tom — access control and secret boundary
- Scammer — forged user, replay, tampered transaction, expired session
- Patron #4 — provider semantics
- Patron #6 — no financial authority in session creation
- Koshey — reconciliation identifiers
- C4 — cellar regression

## Deferred until after that sheep

1. Provider-specific callback verification adapter
2. Controlled provider-event recording writer
3. Qualifying-event -> Pending-Pints policy bridge
4. Reversal/event-webhook bridge
5. Missing Pints correlation to provider evidence
6. Provider reconciliation reports
7. The Till / payout machinery
