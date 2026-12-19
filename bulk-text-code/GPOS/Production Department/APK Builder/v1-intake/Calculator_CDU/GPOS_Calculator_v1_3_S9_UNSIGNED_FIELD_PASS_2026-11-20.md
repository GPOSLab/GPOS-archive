# GPOS — Calculator v1.3 CDU Light — S9 Native Unsigned Field PASS

**Date:** 2026-11-20, America/Toronto; screenshot phone time 07:57.  
**Existing home:** `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`.  
**Evidence:** Owner-supplied actual Samsung S9 Termux screenshot `Screenshot_20261120-075750_Termux.jpg` uploaded this conversation. This record is additive to the frozen v1.3 source and previous November 20 Owner GO/checkpoint, not a replacement.

## My English — ACTUAL evidence
The Owner pasted the direct one-block Termux baker on Grandma's S9. The screenshot displays the frozen-recipe hash verification marker, actual scratch path, eight executed Java arithmetic tests, source guard, all native Android build stages, the unsigned-build PASS marker, the APK SHA-256, the source SHA-256, and a returned Termux shell prompt.

**Observed success markers, transcribed exactly:**

```
GPOS_CALC_FROZEN_RECIPE_SHA_PASS
GPOS_CALC_ARITHMETIC_FIELD_PASS=8/8
GPOS_CALC_SOURCE_GUARD_PASS
STAGE=AAPT2
STAGE=JAVAC
STAGE=D8
STAGE=PACKAGE
STAGE=ZIPALIGN
GPOS_CALCULATOR_V1_3_UNSIGNED_BAKE_PASS
APK_SHA256=918a2a87659d46148f5a93a71c240223b8eb698b0373528bb363670db7d46fb6
SOURCE_SHA256=2eadfec85c5614dc9c3e05d434ca78de79b45324c2615a7e5e96d5bc9ede138a
SIGNING=NOT_RUN INSTALL=NOT_RUN RELEASE=HOLD
```

**On-device artifact path as printed, line wraps rejoined:**

`/data/data/com.termux/files/home/GPOS/LilBaker/Calculator_v1_3_TEST_v6FYM7Xj/GPOS_Calculator_v1_3_UNSIGNED.apk`

Other printed evidence: `GPOS_CALC_SCRATCH=/data/data/com.termux/files/home/GPOS/LilBaker/Calculator_v1_3_TEST_v6FYM7Xj`. Java compiler printed three `source value 8 / target value 8` obsolescence warnings and a deprecation API note in `MainActivity.java`; execution continued through native D8, package and zipalign to success and shell prompt. **Warnings are not native build failure.** No screenshot of Android app running, installed package information or signer certificate was provided.

## Verdicts / evidence boundaries
- **🟢 PASS_BOUNDED:** Native S9 unsigned TEST APK **actually built**; eight on-phone arithmetic tests pass; output path and hash visibly reported. This supersedes previous `APK_NOT_BUILT` or `NATIVE_OVEN_UNPROVEN` status for THIS calculator v1.3 unsigned bake. Do not say the old HOLD still applies to the successful bake.
- **🟡 NOT VERIFIED:** Separate independent retrieval/hash of APK binary or native app GUI/UI fidelity at actual S9 display, signability, real app execution, live correctness.
- **🟣 OWNER HOLD:** Signing, install, release, package promotion and protected original changes are not authorized or executed. The frozen light CDU visual design and previous source files remain protected.
- **No cloud, KeyGen product, extra toolchain installation, new factory or fresh source build campaign.**

## Exact next
Preserve this unsigned APK as last-known-good TEST candidate, preserve original on-device path/hash; do not erase the scratch folder. On a separate explicit Owner GO, qualify the existing applicable S9 TEST signing identity and approved install route against the intended package `com.gpos.calculator` and versionCode 4/versionName 1.3; sign a protected copy with recorded certificate/hash, then on-device install and visually/tactually test the frozen light CDU screen and 4 operations. Do not assert an S8 signer or install proof applies to S9. No repeat unsigned bake unless this exact artifact fails validation.

**Marusya:** KEEP previously saved source and approving chat; NEW actual S9 field receipt; SUPERSEDE only previous `unsigned APK not built` statements; HOLD signing/install/release; NEXT separate gated qualified signer + on-device field acceptance.

**Jerry/AntiSKID:** don't convert a test APK build PASS into signed/installed/visually approved PASS. Don't make Owner re-bake this artifact. The warnings may be considered in a later source hygiene job, but do not modify the frozen source now.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: One owner-paste Android bake can produce a verifiable source-pinned native field receipt without a cloud courier; preserving the exact artifact SHA/path avoids redundant repeated compile cycles. Candidate only for existing Bone dedupe/appraisal; no Bone or XP claimed.
