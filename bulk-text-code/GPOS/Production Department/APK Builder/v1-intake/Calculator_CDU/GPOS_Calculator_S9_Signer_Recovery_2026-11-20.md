# GPOS — Calculator v1.3 / S9 Oven Probe signer recovery checkpoint

**Date:** 2026-11-20 (America/Toronto). **Existing home:** `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`. Additive evidence note, not new governing policy, new folder or signing authorization.

## Real Owner device evidence
- Samsung Galaxy S9 / Android 10, screenshot `Screenshot_20261120-103519_Termux.jpg` of existing `~/GPOS/LilBaker/S9_SIGN_RC02C_RECEIPT.txt` terminal readback, around 10:35 Toronto.
- Existing oven-probe signed APK `S9_Oven_Probe_TEST_SIGNED_78ee48526f2e.apk`. Test signing result: `S9_TEST_SIGNED_PASS`; `V2=False`; `V3=True`.
- **Actual APK certificate SHA-256:** `78ee48526f2ea7070d61e9b5e52c11853ce5ac9f0f1ce4294002e60dfb2b4ee7`.
- **Signed APK SHA-256:** `8f1dfd3816b9974a0da47d506badac07e171db2b240c58dcb3edf07067ec95c`.
- Original signed APK stored at private Lil Baker scratch path (per receipt): `~/GPOS/LilBaker/S9_Oven_Probe_AoynvFHQ/S9_Oven_Probe_TEST_SIGNED_78ee48526f2e.apk`.
- Exact receipt end: `ORIGINAL_UNCHANGED` and `TEMP_TEST_KEY_REMOVED; NOT_INSTALLED`. `NOT_INSTALLED` concerns this signing trial; doesn't disprove a later manual install.
- Earlier `Screenshot_20261120-103317_Termux.jpg` confirms read-only recovery saw the existing RC02C receipt and references to Oven Probe in shell history; it did not discover a durable private key. 

## Meaning and current distinction
- **PROVEN:** S9 tools could sign an Android test APK; signature scheme v3 verified. Do not redo oven preflight or claim `apksigner` missing.
- **NOT PROVEN / MATERIAL MISSING:** Retained reusable Oven Probe private signing key. The trial explicitly removed its temporary test key. The continued existence of the installed signed APK does not restore its private key. No verified stable **calculator** signing identity recovered.
- **CALCULATOR:** v1.3 unsigned APK original already built and SHA-verified at `Internal storage/GPOS/APKs/GPOS_Calculator_v1_3_UNSIGNED.apk`. Expected SHA `918a2a87659d46148f5a93a71c240223b8eb698b0373528bb363670db7d46fb6`; `SIGNING=NOT_RUN`, `INSTALL=NOT_RUN` for calculator. Owner explicitly prohibits added phone folders/subfolders, rebuilds or more general tool-inventory repetitions.
- **STATUS:** GREEN S9 native compiler/tool/signing capability for Oven Probe; ORANGE reusable signer custody unknown/temporary test signer removed; PURPLE calculator signing/install remains Owner gate. Do not silently create a replacement signing key, reuse another app's identity without proof and approval, or install an unsigned APK.

## Next smallest legitimate production step
Recover a retained, appropriate, approved stable signing identity if one exists. Otherwise explain that a new **stable calculator-specific** signer must be explicitly authorized and permanently backed up before using it to sign the existing APK. No new phone folder or repeat native build. Verify signed APK certificate and hash; stage non-destructively beside unsigned file under existing `GPOS/APKs`; install only after authorization and actual signature confirmation. Marusya: do not promote temporary test signature as durable signer; Jerry: stop repeated preflights; Bone candidate: ephemeral signing trial is not key custody. No Bone ID or XP.
