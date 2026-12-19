# Universal Finger v0.3.3 trigger repair — CURRENT

**Status:** 🟡 PHONE BUILD + SIGN + INSTALL HANDOFF GREEN / OWNER UPDATE TAP PENDING

## Purpose
Replace v0.3.2 caller-supplied remote extras with two fixed deep-link self-test routes only:
- `gposuf://selftest/lab`
- `gposuf://selftest/file-ingress`

File ingress is hard-bound to `GPOS_FILE_INGRESS_TEST.txt` and SHA-256 `aecaaef65b85ac07e8b9fd827b97b8b994dae9263a39d78f39e88f51f5a1e506`. No caller-supplied filename, SHA, coordinate, package, URL, credential, or arbitrary action. INTERNET permission remains absent.

## Qualification
- Static Dirty Thirteen: **13/13 PASS**.
- Existing v0.3.2 six-step lab regression: `LAB_GREEN`, `steps=6`.

## Phone-native repair/build proof — 2026-10-04
Exact v0.3.3 source was staged under `~/GPOS/Projects/UniversalFingerV033Factory`. All original manifest files were hash-verified before compatibility repair.

Old phone D8 failed on generated inner classes. APK Builder core was not modified. Minimal source compatibility repair:
- `MainActivity.java`: anonymous listeners/runnables converted to lambdas; phone SHA-256 `7c5724d19bf094c96f8b3f647883f360c107b4108dfee2edac015232a61631f1`.
- `UniversalFingerService.java`: delayed Runnables converted to lambdas and screenshot callback moved out of inner class; phone SHA-256 `b2fbf00793d598caa6dc696939caed35d6a9f0407f36a6772853573ce61dba1f`.
- New top-level `ScreenshotProofCallback.java`: phone SHA-256 `a26d378c7f3f36afb7c5709208727204ee2773b42e3c35822d8c2803adc35b21`.

Final phone-native APK Builder result: **BUILD SUCCESSFUL**.
- Package: `com.gpos.universalfinger`
- APK: `~/GPOS/APKs/UniversalFingerV033Factory/GPOS-Universal-Finger-v0.3.3-debug.apk`
- Bytes: **29,389**
- SHA-256: `992c7c8c38dc12e74e4d22f75ffa790cb609695bed452436ce7e78b0fba87a4a`
- Signing: `REUSE_DEBUG_KEY_OK`; APK Signature Scheme v2=true, v3=true; one signer.
- Independent post-build `GPOS_HASH` matched the same APK SHA-256.

## Install handoff
Grandma Supervisor accepted the exact APK:
`INSTALL_HANDOFF_OK rel=APKs/UniversalFingerV033Factory/GPOS-Universal-Finger-v0.3.3-debug.apk stage=/data/data/com.termux/files/home/storage/shared/GPOS/Downloads/GPOS-GPOS-Universal-Finger-v0.3.3-debug.apk`

Android update confirmation is now the only current human gate. Do not claim installed/runtime GREEN until Owner taps Update/Install and runtime receipts pass.

## Exact resume
Owner taps Android Update/Install → verify installed v0.3.3 → run lab regression → run fixed file-ingress deep-link → verify `FILE_COURIER_GREEN` plus actual 8790 artifact receipt/hash → promote only on GREEN.
