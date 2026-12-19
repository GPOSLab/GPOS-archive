# BEERLICITY FAST RE-ENTRY — CURRENT
## Qualified from GPOS FAST RE-ENTRY Pattern / M-002
**Date:** 2026-09-10
**Status:** 🟢 ACTIVE WORKING RE-ENTRY CARD / NOT AUTHORITY
**Keeper:** 📚 Bookworm Jim
**Freshness rule:** This card must state what was checked live vs what came from older checkpoints. If a governing source is newer, the newer governing source wins.

---

## 1. CURRENT OBJECTIVE
Beerlicity backend work is paused while GPOS gamification is being tested.

When Beerlicity backend work resumes, do **not** restart frozen work from memory. First rebaseline the real current workbench against:
- GitHub `Jopa66613/Beerlicity` default branch `main`;
- live Supabase project `Beerlicity pub`;
- latest controlled Beerlicity checkpoint/evidence.

Then choose **one bounded next backend job**.

---

## 2. CURRENT VERIFIED SOURCE STATE
### 🟢 Live Supabase — checked 2026-09-10
Project: `Beerlicity pub`
Status: ACTIVE_HEALTHY

Applied migrations: **23**

Current migration tail:
- `20260908053949_create_provider_expected_sessions_v1`
- `20260908054650_fix_provider_session_expiry_clock_v1`
- `20260908124636_create_provider_callback_intake_v1`
- `20260910150227_add_pub_xp_foundation`
- `20260910152947_create_character_xp_bank_v1`

Current key tables visible live:
- `public.profiles`
- `public.policy_acceptances`
- `beerlicity_private.reward_accounts`
- `beerlicity_private.reward_ledger_entries`
- `beerlicity_private.provider_transactions`
- `beerlicity_private.provider_transaction_events`
- `beerlicity_private.provider_expected_sessions`
- `beerlicity_private.character_xp_accounts`
- `beerlicity_private.character_xp_events`

### 🟢 GitHub main — checked 2026-09-10
`supabase/migrations/` on `main` contains the same 23 migration files through:
`20260910152947_create_character_xp_bank_v1.sql`

The three provider migrations that were once source-drift concerns are present on `main`.

---

## 3. STALE BREAD / SUPERSEDED STATE
Older Beerlicity checkpoint material from 2026-09-07 correctly recorded **18 migrations** at that time.

That count is now **STALE BREAD**, not wrong history.

Do not erase it.
Do not use 18 or 21 as today's migration count.
Current live/source count checked in M-002: **23**.

---

## 4. CURRENT GREEN / YELLOW / RED / PURPLE
### 🟢 GREEN
- Front-door/account foundation was previously frozen; do not casually redo it.
- Server authority for Pints/financial state remains the governing design.
- Reward Account + append-only Reward Ledger foundation exists.
- Pending → Available and reversal primitives exist.
- Provider transaction/event audit foundation exists.
- Provider expected-session foundation exists.
- Provider callback intake foundation exists.
- GitHub `main` migration source and live Supabase both presently show 23 migrations.
- Patron XP foundation exists as non-monetary progression, separate from Pints.
- Character XP Bank v1 exists as Beerlicity-private prototype/history.

### 🟡 YELLOW
- Character XP is conceptually GPOS-wide; Beerlicity-private Character XP is not automatically the canonical universal store.
- Production readiness still requires real provider/payment/payout/legal/configuration work beyond foundations.
- A fresh laptop/workbench rebaseline is required before the next Beerlicity build.
- Older checkpoint facts must be freshness-checked before reuse.

### 🔴 RED
- Browser/client authority over Pints or Ledger writes.
- Automatic Pint minting merely from an untrusted provider status.
- Treating Character XP as money or financial authority.
- Treating this re-entry card as governing technical authority.
- Creating duplicate migrations to “repair” history without evidence of real drift.

### 🟣 PURPLE / PARKED
- Future Beerlicity rooms/features not required for the next bounded backend job.
- GPOS bonus/Easter-egg gamification until core gamification is completed and rechecked.

---

## 5. CURRENT HARD BOUNDARIES
- Server is authority for Pints and sensitive reward state.
- Financial/account authority must not live in localStorage/browser state.
- Reward Ledger is append-only.
- Provider facts remain separate from Ledger movements.
- Provider callbacks are untrusted until verified server-side.
- Replays/idempotency must not create duplicate rewards.
- Jerry may inspect but must never modify the Reward Ledger.
- XP grants no financial, legal, security, technical, or real-world authority.

---

## 6. SOURCE / EVIDENCE POINTERS
Deep context only when needed:
- Live Supabase `Beerlicity pub` — current applied migrations/schema.
- GitHub `Jopa66613/Beerlicity` / `main` — migration source.
- `BEERLICITY_BACKEND_CHECKPOINT_2026-09-07_WIN95_REENTRY.md` — historical 18-migration checkpoint; useful history, now stale for migration count.
- GPOS/CGW95 Monumental Master Map — Beerlicity rebaseline rule.
- GPOS gamification records — XP/Character-XP architecture boundaries.

This card routes. Governing sources govern.

---

## 7. EXACT NEXT ACTION
When Beerlicity development resumes:

**REBASELINE BEFORE BUILD**
1. inspect the current laptop/workbench/repository state;
2. compare local migration source to GitHub `main`;
3. compare source history to live Supabase;
4. classify proven/current vs stale/unknown/parked;
5. choose ONE bounded next backend job with acceptance criteria;
6. only then build.

Do not reopen already-proven Front Door or Ledger foundations unless new evidence requires it.

---

## 8. RE-ENTRY VOCABULARY
Use:
**Stale Bread · Already in the Cellar · Wrong Door · Ministry of WTFK · HOLD · Taste the Batch · Seal the Barrel · LAST CALL · Stop of Madness**

---

## 9. LAST CALL
This card must stay a short recovery map.

If keeping it current becomes harder than checking the real sources:
**🔴 STOP OF MADNESS — simplify or replace it.**
