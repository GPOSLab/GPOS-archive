# GPOS — Calculator v1.3 WTFK Commission / 10:50 S9 source-path handoff failure

**Date:** 2026-11-20, Toronto. **Existing Library home:** `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`. **Status:** 🟠 unsigned input unavailable at assumed shared path; recovery candidate source-ready, phone run not yet executed.

## Owner meaning
Owner expressly wants a disposable, working calculator for 2 × 2 = 4; no permanent signing key, upgrade plan, second build, new folders, or repeated tool inventories. Visible S9 folder authority: `Internal storage/GPOS/` contains exactly `_ASSISTANT`, `AI`, `APKs`, `Downloads`, and `Test` in Owner's real screenshot. Owner chose the existing root `GPOS/APKs/` to hold APK files; do not invent subfolders.

## Evidence
1. Native v1.3 unsigned S9 bake previously passed (`GPOS_CALCULATOR_V1_3_UNSIGNED_BAKE_PASS`); APK SHA-256 `918a2a87659d46148f5a93a71c240223b8eb698b0373528bb363670db7d46fb6`. Its original private Lil Baker artifact path in previous real S9 receipt: `$HOME/GPOS/LilBaker/Calculator_v1_3_TEST_v6FYM7Xj/GPOS_Calculator_v1_3_UNSIGNED.apk`.
2. 10:12 Owner screenshot of Termux showed `GPOS_CALCULATOR_APKS_PASS` for copy/readback to shared `GPOS/APKs/GPOS_Calculator_v1_3_UNSIGNED.apk`; 10:13 My Files screenshot showed that file. The installation attempt reported `App not installed`, consistent with known unsigned state but exact Android error not independently inspected.
3. 10:50 Owner screenshot of original one-time signing paste shows `GPOS_CALC_HOLD=INPUT_MISSING`. That condition runs BEFORE signer creation, before signing, before staging and before install. It means `-f`/`! -L` failed for the specific *shared* source path. The exact reason file became unavailable/changed is UNVERIFIED. Do not infer deletion/permissions or missing Android signing tools.
4. S9 RC02C Oven Probe temporary signing actually worked: `S9_TEST_SIGNED_PASS`, V3=true; temporary signer removed; no persistent key needed for Owner's one-off calculator.

## Narrow fix / evidence boundary
The attached prepared `GPOS_calc_sign_fixed_onepaste.sh` checks shared source if present, otherwise falls back to the exact previously verified private Lil Baker unsigned APK, and demands the same pinned SHA. It uses only existing `$HOME/GPOS/LilBaker` and visible `GPOS/APKs` directories; creates a **temporary key file**, **temporary signed-APK file** in Lil Baker, and only the eventual signed TEST APK in existing GPOS/APKs; no directory creations. It fails closed for existing destination collisions, wrong manifest, wrong hash, missing files, failed signature verification or cleanup. Temporary signing key and intermediate are removed before PASS, leaving original unsigned APK untouched. This is a **candidate** validated by local `bash -n` only; NO real S9 field execution claimed, signing/key removal/installation not yet proved.

## Handoff
Keep frozen v1.3 source and unsigned native-pass evidence. Latest real: 10:50 signing launcher STOPPED before signing. Next Owner step: paste the bounded corrected signer once; only `GPOS_CALCULATOR_SIGNED_APK_PASS` and verified signed APK makes installation candidate. Then manually install `GPOS_Calculator_v1_3_TEST_SIGNED.apk`, test `2 × 2 = 4` on S9. No permanent signer or further software planning until Owner asks.

**Jerry:** input path was needlessly treated as unique; preserve fallback to earlier *hash-pinned* original. **Marusya:** no false install/signing PASS. **Bone candidate:** correct release artifacts should not assume a delivery-only shared copy is sole surviving source; preserve source hash and original scratch path. No Bone/XP minted.
