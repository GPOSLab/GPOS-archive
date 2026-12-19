# MARUSYA — GPOS Calculator v1.3 CDU Light / minimal copy

**2026-11-19, America/Toronto**  
**Project:** Existing GPOS Calculator native Android candidate; one Production Department / Lil Baker.  
**Owner direction:** Approved light, compact, elegant aircraft-CDU-inspired calculator appearance as far as visible in in-chat preview; asked to remove unnecessary UI text including `LOCAL / OFFLINE`, `GPOS CALCULATION ONLY`, `CDU EDITION`, `GPOS CDU CALCULATOR .01`. Avoid repeating questions/reminders. No Image Creator.

## Current source and actual action
- **NEW:** isolated v1.3 native SOURCE candidate `/mnt/data/GPOS_Calculator_v1_3_CDU_Light_Minimal_Native_SOURCE.zip`, SHA-256 `2524f69a4e14d7b951a4c908fa798e3df99c5f37fe7bc49256eb1c78fb4f2a6b`.
- **KEEP:** v1.2 original, v1.1 and v1 original; unchanged `CalculatorMath.java`, `press(String key)`, operator and equals state machine; no modification to phone, protected binaries, signing secrets, cloud, or installation.
- **VISUAL:** native Java source now reflects the *light* satin metal and sage LCD from live in-chat preview (v1.2 native source remained dark). Persistent UI wording reduced to a small `GPOS` nameplate and unobtrusive working `UPDATES` action (GPOS existing standard). Numeric display and history appear when useful. All C/backspace/sign/decimal/arithmetic buttons retain their functions, double-width zero and compact layout.
- **PACKAGING:** same existing self-contained S9 native unsigned oven method, S9 identity and pinned SDK safety. Package `com.gpos.calculator` preserved; versionCode 4/versionName 1.3 in isolated source. No network/KeyGen dependency, no extra flight computer controls.

## Checks run in this environment
- Java source syntax compiled against **local Android stubs** using `javac --release 8`, bounded PASS; **not** native Android SDK compilation.
- `CalculatorMathTest`: actual local 8/8 PASS.
- `bash -n`: PASS, Manifest parse: PASS, expected app ID/version/zero permissions/no-cleartext: PASS, five keypad rows: PASS, SHA inventory and ZIP integrity: PASS.
- No target S9 SDK, AAPT2/D8/zipalign or APK compilation executed; no handset field test, signing or install. **Do not promote source PASS to APK GREEN.**

## CURRENT / HOLD / NEXT
- 🟢 Design copy simplification and light Java source candidate prepared, with exact preexisting logic retained.
- 🟡 In-chat live preview authored; Owner device-side rendering/touch QA not independently observable.
- 🟣 Build/install/release separate. Existing source qualifies only for the next **single controlled unsigned S9 Lil Baker bake** when authenticated oven execution is available; expected marker `GPOS_CALCULATOR_V1_3_UNSIGNED_BAKE_PASS` is NOT an actual receipt.
- No need to re-run S8 preliminary qualification, no separate cloud delivery, no KeyGen product.

**Jerry:** prevent redundant screen captions and wrong-medium preview delivery; do not claim actual phone appearance from HTML-only styling.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: after visual approval, remove metadata/engineering proof text from the customer-facing interface rather than mistaking the UI for a test receipt; maintain proper technical evidence separately. Also candidate: live preview and native source colour/label mismatch should be caught at source QA before a native bake. Not appraised; no Bone/XP.
