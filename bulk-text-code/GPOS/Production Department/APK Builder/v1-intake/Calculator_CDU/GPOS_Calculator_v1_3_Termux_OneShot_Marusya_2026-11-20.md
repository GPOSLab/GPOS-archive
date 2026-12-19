# GPOS CDU Calculator v1.3 — Termux one-file recipe / Marusya checkpoint

**Date:** 2026-11-20 (America/Toronto). **Existing home:** `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`.

## CURRENT / GO
Owner requested a Termux baking recipe for the existing APPROVED / FROZEN light CDU v1.3 calculator (Owner's wording “Thermomix” interpreted in calculator-bake context as Termux). No new design, no new functionality, no cloud provider or second factory.

## Artifact
- New delivery-only wrapper: `GPOS_Calculator_v1_3_S9_Termux_OneShot_Recipe.sh`.
- SHA-256 of wrapper: `eb9d156be3cdc2f5476f3bc82b6fe2a863eaebbaa1a86b01c3e7232e199fc520`.
- Wrapper embeds the EXACT existing frozen native source ZIP, SHA-256 `2524f69a4e14d7b951a4c908fa798e3df99c5f37fe7bc49256eb1c78fb4f2a6b`, and verifies that before running.
- The embedded original `tools/S9_unsigned_bake.sh` SHA-256 is `3441804a24b7efeaf6117f4262b1a68443e96dd38b90396a935f7ccfeed03077`.
- Wrapper checks physical phone identifier `SM-G960W`, Android SDK API 29, existing `$HOME/GPOS/LilBaker` root, existing Python3 and sha256sum; discovers only an EXISTING Android 35 android.jar with exact pinned SHA when available, and passes SDK location as `GPOS_ANDROID_JAR` to the unchanged original build script. No tools installed/moved, no account/network call, no signing/install/release. Isolated temporary source staging cleaned; Lil Baker's native scratch output retained by original script.

## Actual local tests, NOT phone build
- Frozen source and six archive SHA256SUMS entries verified; embedded payload extraction roundtrip hash PASS; `bash -n` of wrapper PASS.
- Simulated S9 with missing local SDK returned `GPOS_CALC_HOLD=S9_OVEN_ANDROID_JAR_NOT_FOUND` and exit 69, after reporting frozen source verified.
- Simulated wrong device returned `GPOS_CALC_HOLD=WRONG_PHONE_NOT_S9` and exit 69.
- No on-device unsigned APK compile, APK hash, KeyGen functionality, installer or signing performed. Original protected ZIP unchanged.

## OWNER ONE TOUCH
1. On the S9, download `GPOS_Calculator_v1_3_S9_Termux_OneShot_Recipe.sh` to Downloads.
2. In Termux paste only: `bash ~/storage/downloads/GPOS_Calculator_v1_3_S9_Termux_OneShot_Recipe.sh`.
3. If the existing oven is qualified, expect `GPOS_CALCULATOR_V1_3_UNSIGNED_BAKE_PASS`, APK sha and APK path. Otherwise return the exact `GPOS_CALC_HOLD=...` code without repeating old S8 campaigns. The command relies on previously granted Termux access to Downloads; no new permission is silently granted.

## AUTHORITY / NEXT
🟢 FROZEN approved v1.3 source preserved. 🟢 New one-file courier + simulated fail-close checks. 🟠 S9 native build not executed, SDK/toolchain on S9 unverified. 🟣 No signing/installation/release. Next real device action is only this one-shot recipe; inspect its resulting exact receipt, don't repeat preliminary testing.

Jerry: the Owner needs one straightforward action, not another cloud relay or a setup questionnaire.
Dobby/Gertruda/Bone Smuggler: candidate lesson to transport a frozen source with embedded digest and invoke only the existing baker in one touch, distinguish wrapper QA from on-device result. No Bone or XP awarded.
