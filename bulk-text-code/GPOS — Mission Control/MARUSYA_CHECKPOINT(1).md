# GPOS Mission Control — Lil Baker go/v13 integration checkpoint (2026-10-29)

Owner instruction: reuse established `go` command; do not introduce `kg`. Owner authorized upgrading Lil Baker and pursuing permanent KeyGen and visual improvements. This candidate is a **local engineering fixture**, not a deployed v12/v13, and not a phone-tested integration.

## Current evidence
- Live Supabase project GPOS Grandma Relay `jovkiokgorpwfblcmyce`, function `gpos-s8-keygen-lilbaker-v1`, ACTIVE v11, provider SHA256 `bf9432b1f8ff5f84cd099dd29132f51769dec622caf2ce4131c20e4deb5700b5` observed read-only on 2026-10-29.
- October 29 Galaxy S8 native synthetic GPOSKEY1 signing result reported 9 checks, exit 0; prior acceptance preserved, not repeated.
- Original permanent workflow checkpoint: LAB06 permanent-creation guard FALSE; package/signer lineage, independent backup custody, stable update acceptance, and release remain unqualified.
- The existing on-device `go` dispatcher source and current live command mapping have **not** been recovered or inspected. Therefore this candidate is an adapter designed to be called by it, not a replacement.

## Candidate tested here
- `go-keygen-adapter.sh`: `ykg` only; requires separately pinned immutable local runner path+SHA256, refuses mismatches, runs without forwarding arbitrary args, writes 0600 local sanitized receipt with run ID, source SHA, exit and PASS/HOLD; PASS means **runner exit only**, not signing proof.
- `test-adapter.sh`: local Bash syntax, supported route, SHA pin, pass/fail receipts, output non-retention all PASS.
- No remote receipt delivery; no live provider deployment; no Termux installation; no source code, secrets, signer, keys, APK or installed application changed.

## Next actual stages
1. Recover actual existing `go` dispatcher and its routing/ownership; do not overwrite it.
2. Wire `go ykg` to a verified pinned runner via additive, reversible change; device test with Owner permission and capture evidence.
3. Design authenticated minimal receipt route, separately authorize and test device-to-receipt delivery; preserve v11 rollback.
4. Return to permanent KeyGen stable package/cert AUSWEISE, independent backup custody, then native build and release gates. Premium green/gold UI is a separate design-qualified production slice, not evidence of permanent cryptography.

Status: YELLOW candidate local PASS, ORANGE integration pending, PURPLE permanent signing/install/release HOLD. No XP/Bone awarded.
