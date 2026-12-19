# GPOS Media Player — Froggy Green v0.2 TEST candidate

Date: 2026-11-04 • existing GPOS Production Department / APK Builder • source-only

## My English
Preserves the current Grandma Froggy Media Player. The Android app package stays `com.gpos.mediaplayer.cdu`. Existing versionCode 1 upgrades to versionCode 2 ONLY when the resulting APK is built with the **same existing TEST signer**; the current installed version is not changed by this source package. This candidate enables Settings > UPDATE FROM APK and makes the 10-band equalizer panel visible when the main player opens. All original Froggy colours, button artwork, playlist, libVLC backend and spectrum artwork remain byte-for-byte unchanged.

## Source
- Starting point: 74-file `CDU_Media_Player_CODE16_Parallel_TEST_SOURCE_CARRIER.zip` from prior RC09, byte-preserved.
- Changed: AndroidManifest.xml, res/layout/activity_main.xml, MainActivity.java, EqualizerPanelController.java.
- Added: `FroggyOfflineUpdater.java`, `FroggyUpdatePolicy.java`, `FroggyInstallReceiver.java`, private receiver in manifest, and explicit TEST-only alias `res/values/froggy_test_missing_drawable_alias.xml` to satisfy dormant legacy UiForgeActivity missing art reference. Original artwork NOT recovered.
- KeyGen provenance: bounded adaptation of previously validated `Lab04OfflineUpdater.java` policy and owner-confirmation flow, with Froggy-specific package, version and signer checks, no remote download and no key generation.
- `FROGGY_V02_PATCH.diff`, `FROGGY_V02_SOURCE_RECEIPT.json` and `FROGGY_V02_LOCAL_QA.json` explain changes and evidence. Historical v0.1 receipts included under explicit `HISTORICAL_V01_` filenames.

## Exact change requested
1. Same Froggy skin. Title still `CDU MEDIA PLAYER` in THIS TEST candidate; no rename or CRT redesign yet.
2. Compact `SETTINGS` key in title bar opens Froggy Settings: `UPDATE FROM APK` > Android Storage Access Framework picker > app-private SHA256 copy > same package, exactly one matching signer, strictly higher versionCode > explicit Owner review > PackageInstaller prompt. No silent install, no network or cloud updater.
3. Original EQ panel now initially visible and expanded. Click `EQ OFF` to enable actual libVLC equalizer, then `PRESET`, `FLAT`, sliders. Status reports `EQ LIVE` only if libVLC returns success; if it returns failure, status says `EQ APPLY FAILED`. We have **NOT** yet tested audio processing on a physical device.
4. v0.2 serves as the landing spot for a future in-place v0.3 CDU skin trial, signed with the same installed Froggy TEST signer.

## Signing identity — critical
- The already installed Froggy TEST v0.1 package is `com.gpos.mediaplayer.cdu`, versionCode 1, source APK SHA-256 `7ec5c0bf238bb4fffdf89eb3bba9cf07b1ad94d4384c98e30333150cd2b92a04`.
- The original TEST signing identity is under Grandma private `~/GPOS/LilBaker/CDU_Test_Signer/cdu-test-only.jks`. Do NOT ship or reveal its bytes or password. No key changes in this project.
- Never sign this v0.2 update with a newly generated KeyGen signing key: Android requires signature compatibility for an in-place upgrade. KeyGen permanent-key proof is a separate Owner-gated signing-lineage experiment.
- Do not modify protected installed original `com.gpos.mediaplayer` or its signer.

## What is actually proven
- 151/151 isolated local QA checks passed: exact protected-source hashes, Android XML structural checks, UI/updater wiring checks, original assets unchanged, JDK Java syntax parser accepts all Java source files, pure KeyGen-derived policy compiles and passes 10 real positive/negative Java cases.
- THIS IS NOT A NATIVE APK, live Settings button test, on-device audio/EQ PASS, in-place update PASS, deployment or release.
- Android native SDK/aapt2/d8/apksigner/libVLC toolchain and private sign key are not available in the present ChatGPT container. Do not invent a compiled APK.

## Next authorized build/test gate
- Restore source/builder contract through existing Lil Baker + TOOL002 on Grandma using the already-qualified V8 native route without overwriting or rerunning v0.1; pin this exact source receipt and version code 2. Never deploy a new cloud function or rewrite existing protected sources as a workaround.
- Build v0.2 as a separate candidate APK, sign with existing `cdu-test-only.jks`, verify package/version and signer against installed v0.1; no auto phone install.
- Obtain Owner approval for a controlled in-place Android v0.1→v0.2 update. Check playlist persistence and ordinary playback, plus EQ ON/FLAT/BASS comparisons, reopen Settings and inspect an intentionally invalid/downgrade/wrong signer APK (reject), then—only after that—propose a new CDU skin versionCode 3 to update via the v0.2 Settings button.

## Crew receipts and unresolved gates
- Gertruda/Ray: exact v0.1 source matched current protected input; KeyGen offline updater source reused.
- Marge/Jenny: preserve original theme and platform, scope to two user-reported gaps.
- Jerry: EQ hidden/disabled out of sight; visible default with honest activation; Settings discoverable.
- Mario: same-package/signer/version and picker→verification→Owner→Android installer contracts.
- Maya/Donkey/Farnsworth: source-level checks only; real audible equalizer, Android9 SAF and PackageInstaller acceptance outstanding.
- Marusya: pending source-only handoff; installed Froggy v0.1 remains last-known-good. No external production-current write claimed by this file.
- Bone Watch: reusable KeyGen update-policy cross-product handoff + hidden-EQ usability detection; candidate only, no awarded Bones or XP.
