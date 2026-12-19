# Universal APK Builder RC3 — ORIGINAL Source Ferry RECEIVER into GPOS PPF

**Date:** 2026-10-21 America/Toronto. **Scope:** isolated source-only upgrade candidate; no production change or paid build.

## Actual work and observed results

1. **Reuse, don't remake:** original v0.99 historic engine remains missing/untouched; original Source Ferry v0.1 RC1 source (SHA256 `9acf5ebcceb55c34ff5fc944fdaeca7d886e392b2a07d6b46f8a66baf989ecf8`) is dynamically loaded ONLY after exact SHA check and its own `verify()` owns archive-member/integrity policy. `source_ferry_stage.py` is a thin receiving/restaging adapter, NOT another APK compiler, exporter, uploader or Android installer.
2. **Real transport round trip:** selected Source Ferry snapshot of R&R File Rescuers from prior RC2 (SHA256 `d4a02616daec1365ed86bfe347e21f7a3d13a7158ecda3053c0a1dff630899ec`), original six files, 5061 source bytes. Original archive verified before/after restore, then exact six restored bytes passed the existing `apk_intake.inspect` source/Gradle capabilities. This reassembly was performed physically in a new mode-0700 disposable workspace; no original file overwrite.
3. **Live GitHub tree comparison:** independent current `gpos-mf-api36-lab` tree contained **six** R&R project blobs, not truncated; all six staged Git blob SHA1 values matched the branch's exact blobs **6/6**. Saved as `qa/RC3_RR_FULL_GITHUB_TREE_PARITY.json`. This is complete **for that specific historical source branch tree**, not proof of today's consumer R&R features or app usefulness.
4. **Existing PPF build work order checked as data:** `:app:assembleDebug` with `--no-daemon`, expected `app/build/outputs/apk/debug/app-debug.apk`, timeout 900 s. No subprocess executed in this receiving step. Current lab environment has no installed Gradle or Android SDK; do not imply an APK was produced or that the recipe would succeed.
5. **Actual positive regressions:** ORIGINAL GPOS PPF v0.1 named `test` action invoked versioned original-Ferry-gated Python suite, **78/78 PASS**, exit 0, original PPF JSON receipt saved at `qa/PPF_RC3_FINAL_78of78_RECEIPT.json`. There are 51 prior tests + 27 RC3 source-staging tests (including explicit debug-release APK path mismatch). All 27 RC3 cases have runtime PASS, not skipped.
6. **Actual negative attack:** On a disposable copy of the REAL complete R&R snapshot, changed Java source bytes but kept original manifest; Source Ferry verifier rejected archive (`ARCHIVE_HOLD`), process exit 2, no negative receipt or stage left. Original valid archive remained unchanged.
7. **Actual authority negative:** Original PPF invoked against this APK Builder candidate with action `build`, manifest has only `inspect` and `test`, returned `PPF_ERROR ACTION_NOT_CONFIGURED`, exit 2, **no build or receipt**. Safety holds were not relaxed.

## Product level and remaining boundaries

Original Grandma Builder v0.99 **HISTORICALLY PROVEN / CURRENT SOURCE MISSING**. Universal Builder v1.0 candidate now **RC3 VERIFIED SOURCE REASSEMBLY**, not 1.0 release, not APK/build. Android tools/Gradle absent locally; restoring source + recognizing a recipe is NOT evidence that a compiler can compile, a debug APK exists, installed Android passes, signing keys exist, or production release is authorized.

No CI job, no Android phone, no private signing keys, no owner backup/Dropbox, no updater, no Grandpa remote session, and no original v0.99 modification. KeyGen remains a separate protected product branch (6/10 milestones, API28 SAF runtime hold).

## Character and original tool methods actually used

- **Ray / Gertruda / Source Fairy:** original-versus-candidate identities verified, branch pinned and before/after checks.
- **Dobby / Source Ferry:** original export archive + original verifier used; full six-member restage plus Git SHA exactness.
- **Jenny / Mario:** existing PPF build work-order admitted only as readable data.
- **Donkey / Test Fairy:** 78 actual local checks via original PPF + receipt.
- **Jerry / Farnsworth-style negative:** corrupted REAL archive and release-path masquerading as debug blocked.
- **Tom / Spike / Praporshchik:** no build, signer, automation, paid CI, device, or release authority obtained or exercised.
- **Marusya / Bone Watch:** preserve source ZIP, real receipt, negative artifacts, SOURCE ≠ BUILD ≠ APK ≠ INSTALL ≠ DEVICE; no duplicate factory.

## Next authorized engineering target

With separate Owner approval and CI quota check, existing GPOS PPF may attempt one **disposable R&R DEBUG APK build** from the verified six-file snapshot; then **TOOL002** must independently establish APK bytes, signature, manifest and permissions. Alternatively, safely recover exact Grandma v0.99 engine for feature comparison. Neither compiler nor recovered engine has yet passed current v1.0 admission. No automatic CI launch.
