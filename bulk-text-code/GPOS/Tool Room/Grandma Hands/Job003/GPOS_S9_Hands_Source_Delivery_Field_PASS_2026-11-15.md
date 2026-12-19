# GPOS / Grandma Hands / Job003 — S9 signed source delivery FIELD PASS

**Date:** November 15, 2026, Toronto; screenshot 23:39 local / cloud timestamp 2026-11-16 04:39:14.004+00.
**Current home:** /GPOS/Tool Room/Grandma Hands/Job003/ . Additive Marusya checkpoint; preserves v3 deployment checkpoint and S8 sources.

## Verified actual phone evidence
- User screenshot of real Samsung S9 Termux confirmed unsigned `GET /functions/v1/gpos-core/hands-s9/source` rejected with HTTP **401**.
- Signed GET with the approved S9 RSA private key returned bytes SHA-256 **003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799**, matching exact 7,464-byte approved source-only S9 Core client candidate.
- Read-only independent Supabase database check: `core-d881358430718cbea4afcb19` enabled `true`, full registered SPKI SHA **d881358430718cbea4afcb19d4c182854f5062d96d07677a85116999df01aa8e**, `last_seen=2026-11-16 04:39:14.004+00`.
- Core `gpos-core` Edge Function readback ACTIVE **v3**, existing endpoint `/hands-s9/source` present. Exact original Core code was preserved by reversible additive diff in prior deployment receipt.
- S9 `gpos_core_jobs`: **0 total, 0 queued, 0 claimed** at latest read-only query. No job was enqueued, claimed or received.

## Narrow interpretation
**GREEN:** Real signed S9 source read works, bytes verified end-to-end, unsigned route refused; independent cloud last_seen advanced.
**YELLOW:** Signed wrong-device rejection is shown by exact S9-only code guard, not independently exercised on another device; do not claim complete live negative matrix.
**ORANGE:** No S9 Hands client installed; no receiver process, job handling, auto polling, ChatGPT-native OS action, local Hands v0.3 panel or phone automation proved.
**PURPLE:** Any phone-side file creation, worker launch, boot hook, job enqueue or expansion of permissions remains Owner-gated.

## Whose turn / next
**Owner:** one optional explicitly authorized Termux command to stage exact pinned S9 source in existing private `~/GPOS/Hands`, no phone-side download UI, no script execution or worker. Original private key never leaves S9; no-overwrite and SHA check mandatory. The candidate command was locally checked with `bash -n`, not S9-executed.
**GPOS after screenshot:** confirm source has been staged, independently review cloud/contact state, then prepare an explicitly gated first `--offline-status` phone inspection. Never run `--poll-once` just as a connectivity check: Core claims jobs before client evaluates allowlist.
**Jerry:** avoid repeated ChatGPT-link downloads and huge setup pastes; this one-time S9 staging is a local bootstrap, not automatic chat-to-device execution.
**Marusya:** keep true current state and receipts in existing Job003 home; do not supersede S8 LKG or local Hands v0.3 source.

## BONE WATCH / MINING FINDINGS
Delivery proof pattern: unsigned 401 + signed exact-content SHA + independent authorized-device last_seen. Not yet full production channel; no Bone ID/XP awarded.
