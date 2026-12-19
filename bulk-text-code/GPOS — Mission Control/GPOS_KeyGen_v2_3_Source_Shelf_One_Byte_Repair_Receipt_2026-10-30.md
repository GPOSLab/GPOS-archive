# GPOS — KeyGen v2.3 source delivery shelf | One-byte repair receipt

**Date:** 2026-10-30 (Toronto)
**Owner authorization:** Explicit GO to repair the previously identified source-hash mismatch on the KeyGen v2.3 authenticated delivery shelf. Scope strictly limited to delivery payload; no Android build or release authority.
**Classification:** VERIFIED deployed source readback, no Grandma on-device rerun yet.

## What failed on Grandma
Owner's Termux screenshot showed `GPOS_V2_HOLD: Source pin mismatch: not baking` and `GPOS_V2_LAUNCH_EXIT=69`. This is an intentional integrity gate prior to native compilation, not an APK build failure.

## Root cause — exact bytes
- The canonical approved `GPOS_KeyGen_PERMANENT_v2_3_Prepared_OneShot.py` has **60,753 bytes** and SHA-256 `9099c1b740f7eeb4360c4e46927db82735d991b7b8bb81d00f6793d831bb1dd3`. It was recovered from the existing GPOS Library artifact and hashed independently in the inspection workspace.
- The previously deployed delivery-shelf embedded source had **60,752 bytes**; its SHA-256 was `ab4cd43bfe090d336ec5126fe22cb38a0ef10c6f5519671598f1e6e2c06eedbb`, identical to canonical bytes **minus the last terminal newline**. The archived canonical source ends with two newline bytes. The shelf contained only one.
- The approved phone wrapper was correct to demand the 60,753-byte recipe hash. **No hash weakening, pin change or script redesign was necessary.**

## Repair and deployed evidence
- Function: existing authenticated `gpos-keygen-v2-source-shelf` in the existing Supabase GPOS Grandma Relay project.
- Old shelf: ACTIVE provider revision 2, provider SHA-256 `7d4cfee7c95022bb850e05c1d395ae294d7799a71c44e6f8faedd09e0580084d`.
- **Only change:** append the missing final `\n` inside the `GPOS_V2_SOURCE` string literal. This adds two literal JavaScript characters (`\\n`) to the edge-function source and one actual newline byte to the Python response body. No other function source sections changed in the prepared replacement.
- New shelf: **ACTIVE provider revision 3**, provider SHA-256 `94fa81600f78431b165907381d5b0f11092cc20dec587069246fa042bfd50b9f`.
- Post-deploy `get_edge_function` readback: embedded Python source length **60,753 bytes**, SHA-256 **`9099c1b740f7eeb4360c4e46927db82735d991b7b8bb81d00f6793d831bb1dd3`** — exact match to approved original. Authentication guard and existing v2-bake wrapper pin remained present. `verify_jwt=false` was preserved because the existing function implements its own device-secret authorization.
- Protected older bakery `gpos-s8-keygen-lilbaker-v1`: **ACTIVE provider revision 16**, provider SHA-256 `64cadef39bec73cfc1d158d9a6ee674d3ebcef6bd3caf30f10a2073c9a9a4341`, unchanged before and after.
- Cross-check: independent Python `hashlib.sha256` confirmed canonical and missing-newline digests. One custom JS selftest report incorrectly flagged a *mistyped expected SHA-256 test-vector constant* (not a mismatch of the actual recipe), independently resolved by standard Python hash test. Recipe SHA-256 was exact in both methods.

## Limits and next gate
- No authenticated HTTP on-phone re-fetch has been observed post-fix. A deployed-function source readback does not prove the device network actually receives it unchanged.
- No native APK compiled, no signer accessed, no test APK staged, no Android app updated or installed, no signing identity released.
- The original pinned wrapper `GPOS_KeyGen_v2_3_One_Bun_Grandma_ShelfRoute_FIX01.sh` with SHA-256 `c679c1b68d5d87dd152e968b8e0c7ed6463e5a275a987563c2851c11c6b43a11` should now pass its source pin if the remote endpoint returns this verified payload. **The owner's next manually authorized run** is needed to verify the device fetch; at any HOLD stop and preserve receipt. No automatic phone action.
- Owner remains final authority for installer confirmation, signer custody, backups and production release. Keep the original v1 bakery and current KeyGen installed app last-known-good intact.

## Operational verdict
**GPOS:** 🟢 deployed delivery source repaired and read back; 🟡 actual phone path untested; 🟣 signed-install/release Owner HOLD.
**DM:** Agrees; retain hash guard, require one real Termux fetch/bake outcome before claiming APK ready.
**Jerry:** Separate cloud provider revision 16 from unproven Lil Baker *feature v13* and from KeyGen application v2.3.
**Marusya:** Revision 3 supersedes shelf revision 2 for this delivery-only scope; old bakery revision 16 unchanged; no other project status silently promoted.
**BONE WATCH / MINING FINDINGS:** Add byte-exact end-to-end payload verification *before* device instructions, especially trailing newline preservation when embedding source in Edge Function JavaScript literals. Candidate reusable regression check; no new Bone ID or XP.
