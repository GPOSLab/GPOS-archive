# Marusya — GPOS CDU Tools v2.1 S9 SDK lookup field HOLD

Date: 2026-11-20 America/Toronto. Existing Calculator_CDU workstream. No new factory, device folder, release or signing identity.

## Field evidence
Owner S9 Termux screenshot `Screenshot_20261120-194629_Termux.jpg` (19:46 local):
- `GPOS_CDU_V21_FROZEN_ENVELOPE_SHA_PASS`
- `GPOS_CDU_V21_SOURCE_MEMBERS_SHA_PASS`
- `STAGE=EXISTING_S9_LILBAKER`
- `GPOS_CDU_V21_HOLD=PINNED_ANDROID_JAR_MISSING`
- `GPOS_CDU_V21_HOLD=NATIVE_OVEN_EXIT_69`
- Prompt returned. No APK build, signing, install or release shown. Do NOT call this a paste corruption, a missing SDK installation, or successful bake.

## Root-cause comparison
v2.1 embedded builder hardcodes default `$HOME/GPOS/LilBaker/sdk/platforms/android-35/android.jar`. The proven earlier v2.0 direct-Termux wrapper performed hash-verified `android.jar` discovery across existing `$HOME/GPOS` and exported `GPOS_ANDROID_JAR` into the builder subprocess. The v2.1 wrapper accidentally omitted the discovery step. Source integrity passed; tool-location handoff failed. Existence of pinned jar on phone now is not independently re-proven by current screenshot.

## Surgical remediation
Restore the v2.0 hash-verified Android 35 JAR discovery, with fixed SHA256 `4566663c3876e022b4fa4ced8c8697c4ab1688267f090114fd92d027b32e619b`, and export `GPOS_ANDROID_JAR` to builder subprocess before invoking. Do not download an SDK, create new phone folders or rebake old builds. Preserve encoded source bytes/digest, distinct package `com.gpos.cdutools.polish` and test-only output.

LOCAL: corrected wrapper `/mnt/data/GPOS_CDU_Tools_v2_1_S9_ONE_PASTE_TEST_BAKE_SDK_DISCOVERY_FIX01.txt`; sha256 `5950e0cc3f1c7d6d6f056c724c7f0192f20f7aa3775eae772ac4b6f3a8f91f0d`, only appended SDK lookup section, original embedded source unchanged, Python syntax compilation passed. Not executed on S9.

## Status
🟢 Original paste/source hashes actual S9 PASS. 🟠 SDK lookup failure / zero APK. 🟡 existing SDK location must be recovered by prior method, then actual S9 native stages tested. 🟣 no installation or release authorization. The user requested an in-chat copyable box and one-paste route; no downloads or external couriers. Existing installed v1.3 and v2 remain protected.

Jerry: restore demonstrated lookup, avoid blame or repeated tool setup. Marusya: additive field HOLD and corrected source only, not build claim. Dobby/Gertruda/Bone Smuggler: candidate reusable lesson: verify runtime resource discovery is carried over when porting a native one-paste wrapper; no Bone/XP awarded.
