# GPOS Universal APK Builder 1.0 — First Reusable Source-Intake Component

**Date:** 2026-10-20 Toronto; verified 2026-10-21 UTC  
**Owner authorization:** GO on GPOS *universal* APK Builder, reusable across GPOS Android applications; do not reduce it to KeyGen.  
**Result:** **SOURCE-ONLY CANDIDATE / EXISTING GPOS PPF 31/31 UNIT PASS / THREE REAL PROJECTS ADMITTED AS STATIC ONLY / LEGACY ENGINE HOLD.** No actual v1.0 APK build.  
**Owner-HOLD:** Production signer, KeyGen permanent keys, releases, real phone, installers, update road and CI executions remain off.

## 1. Cellar FIRST / currentness and original inventory

- Original **GPOS APK Builder Core v0.99** already assembled real APKs on previous Grandma's Termux (Sept 29 historical Media Player build and inspection). Preserve its provenance; its exact source/launcher and portable toolchain are **not yet recovered** from surviving accessible Library/GitHub/Dropbox paths.
- Original `Material_Workshop_v0.1.0_GRANDMA_APK_BUILDER_HANDOFF_NOT_APK.zip`: SHA256 `74b91748f052bdd9ec4057e88bb1c3e8dbfb7c9c8fa9a107a51bc6c15c6a5d3a`; 106 entries, ZIP CRC PASS. It has a legitimate source project and build handoff, **not an APK Builder implementation**.
- **UFO v0.2** physical port connection 13/13 historically proven; exact original port names retained: `cha.artwork@1`, `blue-dragon.icon-pack@1`, `ui-forge.ui-package@1`; this new component **only verifies existing materialized input hashes**. It does not replace UFO copying or change its protocol.
- **PPF v0.1** is reused unchanged for named test execution, rather than manufacturing a new builder runner. This candidate's `.ppf.json` exposes `test` only; no build, package, install or signing action.
- **TOOL002 Android Readiness Inspector** already owns static/build/APK/install/device evidence separation; new component only handles declarative project admission and passes work to existing TOOL002 / Donkey, rather than duplicating their entire checker.

## 2. Actual new source (bounded repair to *existing* APK Builder lineage)

Files in a dedicated isolated candidate socket within existing GPOS production repo:
- `gpos-apk-builder/v1-intake/apk_intake.py` — pure Python 3 stdlib, read-only source intake.
- `gpos-apk-builder/v1-intake/tests/test_apk_intake.py` — regression, adversarial and false-green suite.
- `gpos-apk-builder/v1-intake/.ppf.json` — original PPF `test` action.
- `gpos-apk-builder/v1-intake/WORK_ORDER_SCHEMA_EXAMPLE.json` and `README.md` — protocol, documented integration boundaries.
- `gpos-apk-builder/v1-intake/qa/SOURCE_INTAKE_QA_SUMMARY.json` — machine-readable proof receipt.

The JSON `gpos.apkbuilder.intake/1` work order accepts relative source roots, pinned source file SHA256, requested non-authorized road, expected API/Java/AGP/dependency/variant declarations, optional already-materialized UFO asset hashes. It **does not execute Gradle, PPF build, Android SDK, apksigner, adb, installer, update, network or a remote job**. It never reads passwords, signs keys or exposes production signing. It only emits `STATIC_ADMISSION_PASS_ONLY`, clear `HOLD`, or `REJECT` with a verified source fingerprint.

## 3. Real test evidence and independent challenge

**A. Original PPF (not a replacement):** named `test` action executed Python unittest suite **31/31 PASS**, PPF `exit_code=0`; verified via bounded PPF JSON receipt. Source SHA256: `apk_intake.py` **`46cfdbfa76997c219aa0b5bbc68916f82da2dd93dfe2023fdd2724482d295058`**; `test_apk_intake.py` **`f4acfd202837bf4669cb3024fa6fb43347e25bf94495addfd955b9fb900d80ed`**. Original named PPF engine stayed unchanged.

**B. Actual GitHub-project Gradle source identity:** these are from real existing private GPOS branches, and the three files for each project had **Git blob SHA1 verified against GitHub contents** before source admission:
- **Universal KeyGen** (`key-maker-android`, branch `gpos-keymaker-mf-signer-inspection-donkey-v01`) app blob `da8e8c7e451a924d6ca37ac7e75673f590bdd9bc`, root build blob `5b7ccba7c566afb5057eaea1b10b99b083851fe4`, settings blob `2f26616dacb370002eb856a6ff3461be1c73e7c4`; Java17/API35/min28, lab03Debug variant and explicit AndroidX/BC; **STATIC PASS**, not compiled.
- **R&R File Rescuers** (`rr-file-rescuers`, branch `gpos-mf-api36-lab`) app blob `07a52f11ca49e81d7a1ee604255bd6658431541a`, root build blob `48d2fa10af0d11f9ed6d2e3309b4c6c59395ff34`, settings blob `3c0856989b8ed3fd8950ec649b3d5c3d4b41b370`; Java17/API34/min26 Debug; **STATIC PASS**, not compiled.
- **Material Workshop** (actual October 10 original 106-member handoff ZIP), extracted *only* three Gradle files into isolated temp; Java17/API35/min26, no external dependencies; **STATIC PASS**, not compiled.

**C. Replayed fail-closed original-builder call:** requested **legacy-v099** on exact Material Workshop pinned sources; returned `HOLD_ORIGINAL_V099_SOURCE`, exit 3. This is correct: the historic builder is real but cannot be claimed reachable/compatible yet.

**D. 31 regression cases** include source hash changes; missing source; symlinked source/parent; path traversal/absolute source path; malformed schema/SHA; missing Gradle declarations, SDK/target/Java/AGP/dependency/variant mismatches; unauthorized build/release; invalid/duplicate UFO ports and asset SHA mismatch; deterministic order-independent fingerprint; no-write workspace; no-overwrite external receipt. The tests exercise Python parser and orchestration boundaries, **not native Android build/installation**.

## 4. Release and architecture decisions

- This is **not** final Universal APK Builder 1.0, and the original v0.99 code was not replaced or reimplemented.
- Use **PPF/Gradle SDK** only after explicit build authorization and actual dependency proof; never describe existing PPF as a native APK compiler. The original v0.99 source/adapter is a **first-class** recovery lane with independent admission testing after recovery.
- When actual UFO v0.2 port bytes become available to this candidate, test the three source port hashes against actual real artifacts. Synthetic in-module unit tests do not qualify physical UFO invocation.
- Signing, release and install are **separate Owner-gated stages**, never enabled by a static intake success.
- Today's work created no duplicate GPOS tool, separate department, paid runner, public release, key, engine, phone APK or device action.

## 5. Crew / Fairy methods that genuinely affected the job

- **Ray/Jim + Gertruda:** recovered v0.99 historical state and UFO v0.2 CURRENT; did not falsely declare the missing original source recovered.
- **Jenny/Mario:** kept project adapter separated from PPF build road; one set of obligations for multiple Android projects.
- **Source Fairy + Dobby:** original Material Workshop ZIP CRC and SHA check, KeyGen/R&R Git source blob parity, project source SHA256 checks.
- **Jerry:** caught false-positive intake traps (build variant, missing Android app plugin, target SDK), and a prior receipt-overwrite crash; the fixes were included before new tests.
- **Donkey + original PPF + Test Fairy:** 31/31 Python regression suite; three real project static passes and one deliberate original-v0.99 HOLD.
- **Tom/Spike:** any true build, signing or release authorization refused; no CI run, phone action, keys or old v0.99 script execution.
- **Farnsworth-style checker challenge:** negative tests deliberately mutate source identity, authority, assets, build declarations and output receipts; detections proven by 31 tests. Not independent professional audit.
- **Marusya:** this checkpoint plus machine-readable QA receipts and README.
- **Bone Smuggler/Chef:** no new compiler or fake v0.99 recreation; reuse UFO/PPF/TOOL002 as distinct existing machines.

## 6. Exact next safe work

1. Recover **authentic unmodified** v0.99 script/engine from protected Grandpa Sept 30 rollback or Oct 13 critical-core backup via an Owner-approved, read-only, secret-safe path; pin original toolchain, signing isolation, local JAR/AAR and Android SDK limits. Do not guess from old handoff.
2. Build an adapter only after identifying the original v0.99 interface, and test on disposable simple, AndroidX/BC and multimedia specimens. No production certificate.
3. Enhance existing PPF packaging and UFO physical handoff proofs using real cross-project assemblies; then require TOOL002 and Donkey compile/APK/install/device layer separation.
4. Mark version **1.0 released** only after real APK bytes, signing/manifest evidence and representative Android9/modern device acceptance. Until then status is **SOURCE-ONLY CANDIDATE**.

### 🦴 BONE WATCH
A universal builder must accept multiple actual applications **without turning STATIC admission into false BUILD success**. An original historic engine can remain a protected component even while its executable is unrecovered. Connect existing proven GPOS machines rather than recreating their jobs.
