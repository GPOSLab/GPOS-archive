# GPOS ORIGINAL PRIVATE MEDIA PLAYER — VERIFIED CODE-16 SOURCE RECOVERY

**October 22, 2026 (Toronto).** Target: **`com.gpos.mediaplayer` version 1.0 / code 16**, min Android SDK 23 / target SDK 35. **SOURCE-ONLY PACKAGE. NOT AN APK.** Original phone/app, commercial RGC, KeyGen, original archives and cloud data were not modified.

## What genuinely changed

The prior install-readiness ZIP had 46 original source files, including 10 of 16 Java classes. In this new recovery, ALL SIX missing original Java classes were pulled from successful historical Grandma Relay GPOS_WRITE records through read-only SELECT, treated strictly as source bytes, not runnable commands, and independently matched to the recorded SHA256. There are now **52 original source-path files, including 16/16 authentic original Java classes**.

We also found the complete later ORIGINAL GPOS_READ copy of the player screen layout and independently SHA256-confirmed it against the read-only historical database. It has **16 `retro_button_slim` references**. The earlier WRITE layout has zero. Crucially, the later READ version defines **`activity_view` and `forge_entry`**, two IDs required by the recovered authentic `MainActivity`; the earlier WRITE layout did not. The separate `ASSEMBLY_LATER_ORIGINAL_READ_52` is an isolated candidate: only `res/layout/activity_main.xml` is swapped to that later authentic original copy. Neither layout has been declared the exact on-phone installed visual appearance through runtime proof; no redrawing occurred.

## Files in package

- `ORIGINAL_WRITE_52/`: 52 original latest-successful-WRITE files (read-only baseline, unmodified).
- `ASSEMBLY_LATER_ORIGINAL_READ_52/`: separate assembly with exactly ONE byte-provenance change: later authentic original READ `res/layout/activity_main.xml`; all 16 Java are unchanged.
- `QA_RECEIPTS/`: original/fresh tests, SHA manifests, evidence status, original UI lineage and build blockers.
- `REVERIFY_PACKAGE.py`: self-contained hash/identity verifier; run only on this unpacked copy using Python 3; does NOT build or install.
- `SHA256SUMS.txt`: manifest for individual archived files, usable with `sha256sum -c SHA256SUMS.txt` after extracting the package.

## Independently executed checks, NOT a pretend APK test

- 16/16 original Java historical SHA256 fingerprints PASS; 46/46 prior original bytes preserved; 52/52 current source-file inventory.
- Fresh passive source checks: **12/12** PASS (31 resource XML plus manifest parsed; crossreferences from XML only; historical metadata and UI pair checked).
- Previous source-admission and negative-import suite rerun: **18/18** PASS.
- New seven deliberately corrupted disposable candidates rejected; original remained unchanged: **7/7** PASS plus baseline unmodified PASS.
- Pure JDK parsing of all 16 original Java compilation units: **zero syntax errors**, NOT an Android compile.
- Isolated real original FolderScanner JVM harness: **13/13 PASS**, NOT an emulator/device/audio test.
- Later original UI assembly: all 93 `R.id` references resolved and 16 slim refs retained; `UiForgeActivity` still requires absent original WebP.

## Why no safe APK build has yet been attempted

Missing original visual asset `res/drawable/ui_forge_player_ref.webp` (historic WRITE payload base64 malformed), absent exact `libvlc-all-3.7.6.aar` (historical SHA256 `6b438ab75eb3b307d9699f4594c043f46b0a9a697521bd03729c02c0a400eb8a`), and no working Android SDK `android.jar`, `aapt2`, `d8`, `zipalign`, `apksigner` or historical APKBuilder on this execution host. Public Maven DNS resolution failed. No replacement asset/libVLC version was invented. Original build script uses Termux `$HOME/GPOS` and `rm -rf` plus an existing signing key; NEVER run it directly on actual original source, device, or protected locations.

**Gate**: ✅ authentic Java complete, ✅ separate slim original layout assembled, 🟠 missing original WebP and AAR/SDK, 🔴 no compiled/signed APK, 🟣 device/install/release remain Owner-only. Android 9 declared minSdk-compatible, but device/runtime NOT verified. No release-signing or in-place update. KeyGen priority untouched.

## Next reproducible authorized steps in a qualified disposable environment

1. Retrieve exact original WebP through an authorized source/backup, independently verify original bytes and licensing; avoid mock substitute being presented as original.
2. Obtain `org.videolan.android:libvlc-all:3.7.6` AAR from legitimate Maven and compare to historical SHA256 before use. Check presence of `classes.jar` and `jni/arm64-v8a` library files, plus license notices. If mismatch, hold for reconciliation.
3. Set up a fresh isolated Android toolchain/SDK with Android 9 test target. Clone ONLY `ASSEMBLY_LATER_ORIGINAL_READ_52` to a second temporary build directory. NEVER invoke the existing historical build script unchanged. Use isolated sign identity and output paths, explicit version/ABI validation.
4. Compile, repair ordinary disposable errors without editing original evidence, run APK checks, Android9 emulator and independent QA. Real device install/release, protected signing keys, metered CI and original overwrite require separate Owner decision.

**Marusya continuity:** source gate progressed from 10/16 to 16/16; layout provenance still treated as two separate authentic generations; artwork binary and libVLC/toolchain remain HOLD. **Jerry:** "source fully recovered" means Java only; not complete binary artwork, an APK, runtime proof, or phone-safe update. **Bone watch:** read-only Grandma Relay receipts can yield real reproducible source bytes without replaying commands; layout dependency mismatches identify generation drift. Candidate finding only; no invented XP or permanent qualification.
