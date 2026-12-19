# GPOS Calculator v1.1 — Marusya SOURCE checkpoint
**Date:** 2026-11-19, Toronto · **Parent:** Existing GPOS Mission Control → Production Department → Calculator native Android / S9 unsigned TEST pilot. No new factory.

## OWNER INTENT — CURRENT
Simple and elegant Android calculator. Modest non-oversized keypad, "GPOS vibe": graphite/steel and warm brass. Numbers, four operations, decimals, clear, backspace, sign, equals. Offline only; no account, cloud or KeyGen function. Target Samsung Galaxy S9/Android 10. GO for candidate source/design and bounded test bake; not signer/install/release.

## CURRENT result
- **NEW:** GPOS Calculator v1.1 native Java candidate source bundle `GPOS_Calculator_v1_1_GPOS_Elegant_Native_SOURCE.zip` with existing-phone-oven local unsigned recipe.
- **KEEP:** protected original source `GPOS_Calculator_v1_S9_UNSIGNED_TestBake.sh`, SHA-256 `3e79b40863e6f219923010784104b56b12aa76b9519e419ed479f49238b7e65b` unchanged.
- **DESIGN DELTA:** graphite palette, restrained brass, outlined/pressed native keys, 342dp high keypad with non-stretched rows, double-width zero, compact header/status; user-visible v1.1, versionCode 2. No icons/imagery/generator.
- **NO CALCULATION DELTA:** exact CalculatorMath and `press(String key)` unchanged by source comparison.
- **MODULES:** `CalculatorMath` pure product arithmetic; `MainActivity` native Android adapter/UI. No new shared framework or internet dependency.
- **OVEN FIX:** removed product-specific KeyGen SDK-folder default; local SDK can be pointed to verified existing `GPOS_ANDROID_JAR`, default `~/GPOS/LilBaker/sdk/platforms/android-35/android.jar`. Exact S9 path unverified. SHA pin unchanged; no source install.

## Actual evidence
- 11 source/manifest/regression guards PASS (after fixing false positives caused by natural schema URL and check comments).
- `bash -n` PASS.
- Android-source Java syntax compiled locally against minimal *stubs*, not real Android SDK: PASS.
- Java pure arithmetic 8/8 PASS on local Java runtime. Not a device run.
- Bundle ZIP integrity PASS.
- **NO APK**: host lacks real Android aapt2/D8/zipalign/android.jar. **No S9 phone action**: no authenticated automatic S9 execution tool currently qualified. No signer, installation, native visual QA or release performed.

## HOLD / next
**HOLD:** verify actual existing S9 local SDK/oven and transport to the already-known phone oven, then one bounded unsigned native test bake and real APK hash. Do not ask Owner to repeat past S8 checks, do not change road to cloud or GitHub, do not touch KeyGen signer. Native build proof marker in source: `GPOS_CALCULATOR_V1_1_UNSIGNED_BAKE_PASS`. If any protected action (install/sign/release) is contemplated, retain separate Owner gate.

**DURABILITY:** local candidate and handoff created in this chat and linked; no write/readback to canonical GPOS Library/work card performed, status `NOT_WRITTEN_TO_CANONICAL_HOME`.

**Jerry:** corrected the misleading KeyGen path and oversized keypad; no false APK claim. **Marge/Jenny/Kolobok:** product direction/geometry/technical source methods applied in chat, not independent program executions. **AntiSKID:** local source checks cannot mean S9 success. **Dobby/Gertruda/Bone Smuggler:** candidate finding about cross-app SDK folder coupling and Owner friction; no Bone or XP awarded.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: simple reusable native app should reference the qualified existing build environment rather than another app's private folder; keep source/field/release proof tiers separate. Pending appraisal, not awarded.
