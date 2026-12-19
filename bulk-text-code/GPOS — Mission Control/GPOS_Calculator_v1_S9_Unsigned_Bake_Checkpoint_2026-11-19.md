# GPOS Calculator v1 — S9 unsigned TEST bake checkpoint

**Date:** 2026-11-19 America/Toronto.  
**Parent workstream:** existing GPOS Mission Control → Production Department → Lil Baker (Termux-first native Android).  
**Owner instruction:** "Go" after source recovery for an unsigned calculator TEST bake. No separate signing, installation, production release, protected-source or cloud deployment approval inferred.

## CURRENT / target
- Grandma = Samsung Galaxy S9, model `SM-G960W`, Android 10/API 29; the old S8/Android 9 bakery history is not current S9 proof.
- Existing source retrieved from Library: `GPOS_Calculator_v1_S9_UNSIGNED_TestBake.sh` (dated Nov 19). Exact content recovered to a local `.sh` copy without editing the source.
- Source sha256: `3e79b40863e6f219923010784104b56b12aa76b9519e419ed479f49238b7e65b` (text materialization and .sh copy match).
- Original script guards device model/API, pinned SDK35 `android.jar` SHA, known Lil Baker root and actual executable toolchain. Intended stages: AAPT2 → Java 8 targeted Javac → D8 → JAR packaging → native zipalign → unsigned APK checks and hash. Native build must occur on authorized S9 host, not falsely inferred from S8.

## What actually ran this session
- Recovered original script bytes through Library text materialization; saved script at `/mnt/data/GPOS_Calculator_v1_S9_UNSIGNED_TestBake.sh`.
- `bash -n` parser on recovered source: PASS (syntax only).
- Extracted exact embedded `CalculatorMath.java` and `CalculatorMathTest.java` test files; `javac --release 8` compilation: PASS (host JDK warning about obsolete source target, not a failure).
- Embedded arithmetic tests run locally using host Java: **8/8 PASS**, output `GPOS_CALC_ARITHMETIC_FIELD_PASS=8/8` from test harness (note: this is NOT an Android field pass).
- AndroidManifest parsed, package `com.gpos.calculator`, no uses-permission: PASS in this local source review.
- **NOT RUN:** native Android AAPT2, D8, APK packaging/zipalign on S9; actual `GPOS_CALCULATOR_UNSIGNED_BAKE_PASS` does not exist. This execution container has javac, but no `aapt2`, `d8`, `zipalign` or `apksigner`. No connection from this chat capable of running shell commands on the S9 has been established; Stage14 S9 automatic wake remains separate and unproven.

## Verdict / next exact action
- **GREEN:** recovered source, identity-matched copy, shell syntax, embedded arithmetic module 8/8 source-level check.
- **ORANGE/HOLD:** native S9 unsigned calculator APK not built; actual on-device prerequisites/liveness and script transport unknown. Do not invent APK, hash, signing, installation or release receipts.
- **PURPLE:** signing, installation and release remain separately Owner-gated.
- **NEXT:** On the real S9 via existing authorized Termux/Lil Baker road, make the script available without overwriting existing assets and execute **one** guarded unsigned test bake; preserve terminal output and `APK_SHA256`, not another generic oven campaign. If S9 prerequisites fail, keep the script and stop at exact named `GPOS_CALC_HOLD=...`.

## Continuity / provenance
Existing Library source remains unchanged. This checkpoint is a local conversation deliverable only; no claim it was written into the GPOS canonical Library CURRENT or onto S9. No cloud, device, account or signing action occurred. Keep the same parent workstream; do not launch a second bakery. Candidate Bone: differentiate real S9 native bake receipt from local source-level Java tests; no Bone/XP awarded.
