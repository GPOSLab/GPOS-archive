# GPOS Key Generator v2.3 — real phone bake handoff | 2026-10-30

**Owner order:** Bake one test update on Grandma using existing Lil Baker. Preserve KeyGen v1, the Owner-generated permanent in-app identity and the existing local APK signer.

## Evidenced completed
- Isolated source recipe `GPOS_KeyGen_PERMANENT_v2_3_Prepared_OneShot.py`: SHA256 `9099c1b740f7eeb4360c4e46927db82735d991b7b8bb81d00f6793d831bb1dd3`, local one-shot integrity selftest PASS and 45/45 existing source/Java checks PASS (rerun 2026-10-30).
- Device wrapper `GPOS_KeyGen_v2_3_One_Bun_Grandma_ShelfRoute_FIX01.sh`: SHA256 `c679c1b68d5d87dd152e968b8e0c7ed6463e5a275a987563c2851c11c6b43a11`, Bash syntax PASS; it includes existing Lil Baker bin in PATH, checks package identity and version 1 -> 2, validates existing signer certificate equality, never creates signing identity or installs app, preserves TEST destination on content collisions.
- Existing live `gpos-s8-keygen-lilbaker-v1` remained **ACTIVE version 16** with source hash `64cadef39bec73cfc1d158d9a6ee674d3ebcef6bd3caf30f10a2073c9a9a4341` — no changes.
- A narrowly scoped authenticated **source delivery shelf** (not a new production factory) added to same Supabase GPOS Grandma Relay project: `gpos-keygen-v2-source-shelf`, ACTIVE v2 source hash `7d4cfee7c95022bb850e05c1d395ae294d7799a71c44e6f8faedd09e0580084d`. It serves the two byte-pinned scripts at `/v2-source` and `/v2-bake`; uses existing S8 Hands credential verifier (`gpos_s8_hands_v1_devices`); no private signing material stored in cloud. Previous attempt to append to existing v16 failed parser admission and was NOT deployed. Old v1 bakery unchanged.

## Truth boundary
- No live S8 job remotely dispatched: S8 Hands last seen October 27. Manual owner action to run short verified one-bun launcher still necessary.
- Native v2 build, local signer verification, APK staged in `Internal storage/GPOS/APKs/TEST/KeyGen`, v1 Settings -> Update installation, data preservation, functional QA NOT YET PROVEN.
- No v2 installation or release authorized by this checkpoint; Owner controls Android install confirmation. No change to encrypted key backup, passwords, or v1 signed APK.
- Public unauthenticated reachability of new endpoint not independently verified due container DNS restriction; server source readback confirms payload routes enforce existing S8 device secret.

## Next exact action
Owner pastes pinned one-bun launcher in Grandma Termux, keeps screenshot of `GPOS_V2_TEST_BUN=SIGNED_AND_STAGED` or exact HOLD. Only after successful stage, use installed v1 Settings → Update to select the signed candidate from `GPOS/APKs/TEST/KeyGen` and evaluate Android in-place update. Stop at any signer/manifest/hash mismatch. No `go` v16 (it builds old v1).

## GPOS/DM; crew and bones
GPOS: 🟢 source shelf and source check, 🟡 actual Android bake. DM: agrees on controlled TEST but 🟣 release remains HOLD. Jerry preserved one existing app, no ZIP/download and no `go` replay. Marusya records current remote source shelf and exact test gate; no Fairy or Jury runtime/device work claimed. Candidate Bone: use credential-protected byte-pinned source shelf when existing one-word launcher points to wrong immutable recipe; do not overwrite last-known-good bakery. No XP minted.
