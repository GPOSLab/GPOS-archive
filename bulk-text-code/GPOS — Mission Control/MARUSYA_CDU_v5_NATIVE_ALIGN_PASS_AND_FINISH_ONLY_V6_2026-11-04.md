# Marusya — CDU v5 native ZIP alignment field PASS; v6 finish-only staging route

**Date:** 2026-11-04 America/Toronto. **Workstream:** EXISTING GPOS CDU Android Media Player protected code16-derived parallel TEST, APK Builder v1 / GPOS Lil Baker / authenticated S8 CDU source shelf. **Owner direction:** Continue bun. Previous scoped GO covers bounded TEST baking and separate TEST signer, not installation/release.

## What actual Grandma screenshot proved

At 15:14, Owner's Galaxy S8 Termux screenshot `Screenshot_20261104-151445_Termux.jpg` shows `CDU_V5_UNSIGNED_CANDIDATES=1`, `CDU_UNSIGNED_SIZE=24480767`, SHA-256 `2998876745c4fbd9a839d99d5fbd1e559e46fb5d1d5b947ab2f83ccee912debd` for the existing original v5 scratch `.../GPOS/LilBaker/CDU_TEST_ONE_BUN_cax1lTl8/apk/with-dex.apk`, followed by **`CDU_NATIVE_ZIPALIGN=PASS`**. This verifies native `zipalign` against actual v5 unsigned APK. This is NOT signing, APK installation, playback QA, or proof of design fidelity.

## Bounded finish work completed here

- Recovered existing 2026-11-04 v5 full bake recipe `bake_cdu_one_bun_termux_RC09.sh`; original line 345 native ZIP align attempt had failed using the compatibility fallback, subsequent lines 346–404 already specify TEST signer, official `apksigner`, package/launcher/payload checks, copies to `APKs/TEST/CDUMediaPlayer` and `GPOS/Downloads`, no installation. Do NOT call full bake again to test this stage.
- Prepared finish-only `finish_cdu_v5_native_termux.sh` (5,305 bytes, SHA-256 `f0ee0b8e636ea2c2c18bd3a356f99f8d7c6ef57d1cc058609308af8b898614e8`). It insists on exactly one v5 artifact with frozen size and SHA. Uses actual `$PREFIX/bin/zipalign` and runs both alignment and verification, checks `aapt2` package identity and launcher before signing, uses exclusively `~/GPOS/LilBaker/CDU_Test_Signer/cdu-test-only.jks` separate from all original/KeyGen keys, verifies Android API28 signature and required entries, stages two hash-verified copies with exclusive O_EXCL and rollback on partial failure; no reinstall or runtime launch.
- Local Bash syntax PASS; negative disposable cases 6/6 PASS (missing native command, missing v5, wrong size, ambiguous v5, no signer created on holds, no TEST shelf created on holds); real phone finish and signed TEST artifact NOT RUN.
- Added **one new authenticated `/finish-v5.sh` route** to the EXISTING `gpos-s8-cdu-test-bake-v1` function, keeping existing client, bake script, 74-entry carrier, auth handling and every original source byte unchanged (verified by exact removal diff). New route verifies SHA on delivery; public key hash is independently checked by client before execution.
- Supabase Edge **v6 ACTIVE**, exact deployed source readback matches saved 127,955-character source. `ezbr_sha256=11b9cb0d717ec6b7db2b34217adc85444e85aa1c4a2a2514461c265c5b0c47e5`. Other functions unchanged: media-source v4, hands v5, KeyGen Lil Baker v16, Micrathene Lil Baker v3.

## Gates and known limits

🟢 Real native ZIP alignment field PASS; scoped finish source/shelf deploy and readback PASS. 🟡 Live authenticated new finish route HTTP request and actual signed APK require one Owner-run action. 🟣 No install, no production signer, no original player changes, no general release. No remote desktop or background command. Historical originally missing Forge bitmap is represented by TEST-only dormant alias; GUI fidelity requires actual separate QA.

### Routed responsibilities

- Jenny / TOOL002: finished resource, native packaging, admission and signer checks; no full rebuild.
- Ned: prevented another compile/download; next Owner touch is one finish-only command.
- Smithers: exact original work-card, screenshot SHA, one next action, destination and receipts forwarded to existing Bakery.
- Jerry: original/TEST and local/physical PASS distinctions; `WRONG DOOR MATE`, `HOLD YOUR HORSES`, `PAWS OFF` applied.
- Hermes/Shaun: recurrence of small-helper passing synthetic but failing real Android ZIP headers; old R-014F remains open, learning automatic routing unproven.
- Dobby/Gertruda/Bone Smuggler: capture reusable test case before appraisal; NO invented Bone/XP.

## Next

Owner one pinned HTTPS fetch of the authenticated finish-only script on Galaxy S8, then hash-check and execute it ONCE; send final Termux output. If `CDU_TEST_NATIVE_APK=PASS`, do NOT install without separate Owner gate and real APK/manifest/signing review. If HOLD, preserve scratch and inspect specific first error; do not rerun heavy bake. Existing original Media Player untouched.
