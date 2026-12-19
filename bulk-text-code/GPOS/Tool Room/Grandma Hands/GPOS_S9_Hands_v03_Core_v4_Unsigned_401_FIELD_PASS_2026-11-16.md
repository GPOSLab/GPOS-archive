# GPOS / Grandma Hands v0.3 — Core v4 unsigned rejection field receipt

**Date:** 2026-11-16 America/Toronto (Owner's S9 screenshot at ~01:11 EST). **Existing home:** `/GPOS/Tool Room/Grandma Hands/`.

## Verified real device result
Owner provided physical Samsung S9 Termux screenshot `Screenshot_20261116-011105_Termux.jpg` showing the unsigned GET to `https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-core/hands-s9/v03/bundle` with curl `-o /dev/null` and output `UNSIGNED_HTTP=401`. This is a real device/HTTP fail-closed access rejection; not a signed success or package installation. No response body saved, no polling, no worker.

## Independent cloud read-only verification
Existing `gpos-core` active v4, path `/hands-s9/v03/bundle` present behind signed auth, deployed bundle SHA-256 `62f80820db0f96522d48ce05467c07a9051332d512b21c8a94814380dfd11caf`; S9 `gpos_core_jobs` count remains one completed `done` job and no queued/claimed jobs at readback. No cloud mutations made for this verification.

## Current gates
- GREEN Stage 6 subgate: unsigned HTTP access refused 401, field PASS.
- YELLOW next read-only subgate: real signed S9 GET of bundle, streamed SHA check to pinned hash without writing to disk, not yet run.
- PURPLE remains: local Hands v0.3 install/activation, browser-cookie pairing, any background worker/polling, TOOL006 automatic ingress/dispatch, protected signing or file operations. No new Owner permission inferred.
- Overall Heartbeat 5/6 (83%) remains, pending full Stage 6 acceptance.

**WHOSE TURN:** Owner may choose to run one explicitly presented signed read-only hash check on S9; GPOS then compares and independently checks the Core contact. No file courier, installation or job enqueue.

**Jerry:** report heartbeat plus next action together; do not falsely promote browser or autonomous operation. **Marusya:** additive field checkpoint, preserves v4 and earlier receipts. **Bone Watch:** signed/unsigned endpoint checks must be classified separately; no Bone/XP awarded.
