# GPOS Universal APK Builder 1.0 — RC5 disposable-build host preflight (SOURCE/TEST ONLY)

**Date:** 2026-10-21 America/Toronto. **Current decision:** `HOLD_BUILD_APPROVAL_REQUIRED`. This milestone extends the existing v1-intake in `GPOSLab/GPOS-Reminder-Dispatch`, branch `gpos-universal-apk-builder-v1-intake-lab`; no new project/factory/compiler/CI job. **NO APK BUILT**.

## Actual implementation

- Added bounded `rc5_host_preflight.py` (Python standard library) using existing `manual_build_ticket.review()` to independently reverify fresh staged R&R source identity through **original** GPOS Source Ferry, pinned 6-file archive and existing static intake, before inspecting host.
- Passive inspector reads only local file/directory metadata for external JDK 17+ (release metadata + `java`/`javac`), exact Gradle 8.9 candidate installation (`gradle` launcher and `gradle-launcher-8.9.jar`), Android SDK platform 34 (`android.jar`, source.properties), and SDK Build Tools 34.0.0 (`aapt2`, `d8`, `apksigner`, source.properties). No command, Gradle, Java, Android SDK, shell, network, downloads, PPF build, signing, CI or device operations were executed by the inspector.
- Untrusted fake binaries can satisfy file metadata checks: `host_metadata_complete_not_executable_proof` is explicitly **not proof of binary provenance/health**; `toolchain_binary_integrity_proven` and `toolchain_runtime_proven` always `false`. `decision=HOLD_BUILD_APPROVAL_REQUIRED` always, even when all metadata appears present. No `build_authorized` can be issued by this module.
- No manufacturer executable is recovered: Grandma's original APK Builder v0.99 remains protected historical LKG, not current runtime. UFO/TOOL002 remain existing upstream/post-build external gates, not duplicated here.

## Independent Donkey/PPF proof

- Actual original Source Ferry source: SHA-256 `9acf5ebcceb55c34ff5fc944fdaeca7d886e392b2a07d6b46f8a66baf989ecf8`, from original Tool Room source ZIP.
- Real RC3 R&R evidence ZIP: SHA-256 `731882c795fdf529d2ffc1bf207a0c445b56fe1004e96e546c58bbe05af94fa5`.
- Fresh original Ferry snapshot/6-file staged project: ZIP SHA-256 `d4a02616daec1365ed86bfe347e21f7a3d13a7158ecda3053c0a1dff630899ec`, source fingerprint `9f415b765f312752cfb685ad9ba419e9004891024b511b69d2ebda9b359454e3`.
- New RC5 suite: **20/20 PASS** with mocks that never execute fake tools. **Original PPF** full suite: **131/131 PASS**, exit 0 (previous RC4 111 + 20 new cases). Existing suite **test** action only, no PPF build/package action on APK Builder candidate.
- Fresh real six-file R&R host preflight: pinned source and original manual ticket reverified, passive host metadata showed required SDK/Gradle/JDK homes unavailable in this disposable environment, emitted `HOLD_BUILD_APPROVAL_REQUIRED`, `build_authorized:false`, `build_executed:false`, `apk_generated:false`.
- Adversarial cases: fake all-present metadata remains HOLD, missing/wrong Gradle launcher, old JDK, absent AAPT2, wrong SDK/API and build-tools version, mismatched SDK roots, symlinked launcher, missing javac, extra hidden signing file, altered source, stale stage path, output inside stage, duplicate receipt and no source mutation.

## External compatibility sources (documentation, **not** runtime execution)

- Google AGP 8.7 release notes: https://developer.android.com/build/releases/agp-8-7-0-release-notes — Gradle 8.9; JDK 17; Android SDK Build Tools 34.0.0.
- Android Gradle compatibility: https://developer.android.com/build/releases/about-agp — Gradle 8.9 minimum for AGP 8.7.
- R&R project `compileSdk 34` is from actual pinned source `app/build.gradle`, not assumed from AGP.

## Evidence ladder / authorization

**🟢** RC4 source/test baseline still verified; source specimen and RC5 safety/test preflight complete.
**🟡** Toolchain *physical* existence, trust, version and operation on a selected build host **not qualified**; authentic binaries, dependency cache, safe network/offline route, authorized no-surprise quota and isolated location unverified.
**🟣** Owner still must authorize precise host, maximum CPU/disk/traffic/CI cost, disposable debug-signing policy, and one bounded `gradle :app:assembleDebug --no-daemon` through the existing R&R PPF only. No key creation, CI, compilation, APK installation or release now.
**🟠** Package/toolchain/device/function proofs remain absent. Original TOOL002 and Donkey device tests only after valid APK, separate gates. R&R scanner remains an intentionally nonfunctional skeleton and must not be declared production-ready.

## Crew contributions / Jerry / Marusya / Bone Watch

- **Dobby/Source Fairy/Ray/Jim:** checked pinned Source Ferry and R&R archive against original SHA; full RC4 ticket review used rather than trusting stale stage receipt; standard-library inspection no invented compiler.
- **Test Fairy/Donkey/Farnsworth:** original PPF 131/131; 20 negative-focused additional tests; mock all-present host still gets HOLD.
- **Spike/Shaun:** no unauthorized build/CI/key/install; output is metadata receipt only, not execution authority.
- **Jerry:** separates mock installed-version metadata, actual toolchain binary trust, permission to run, APK output and functional product; avoids calling all checks GREEN.
- **Marusya:** additive RC5 checkpoint with RC4/RC3 source/evidence unchanged; keep CURRENT in the existing Production Department and preserve evidence ZIP/source ZIP independently.
- **Gertruda/Dobby/Bone Smuggler:** candidates for dedupe/appraisal: original validation dependency binding in every host review; fake metadata cannot promote build authority; CLI output must refuse staged-source writing. No invented Bone IDs, XP or promotion.
