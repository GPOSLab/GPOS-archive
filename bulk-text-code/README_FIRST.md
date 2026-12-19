# 😈 GPOS Original Personal Media Player — install-readiness checkpoint

**Date:** October 22, 2026 (Toronto). **Product:** actual original personal `com.gpos.mediaplayer`, 1.0 / code 16, **NOT** commercial Retro Grand Console. **Goal:** installable recovered Android player on Owner's Galaxy S8 (Android 9), while preserving all existing installed packages and source.

## My English — why the last mission stopped and what changed now

The previous laboratory-first run successfully proved a *disposable L5 candidate* and safe use of existing Reanimator v3/Plastic Surgeon v3 on artificially damaged copies, but it stopped on a 46-file source subset. It did not transfer six essential historic Java files, recover libVLC 3.7.6 binary dependency, or build a new APK. This was the unfinished engineering stage, not a reason to create v4 tools.

**This continuation performed:**

1. Recovered the exact prior 46-file original code-16 disposable ZIP and separately verified its immutable archived manifest SHA-256, package, minSdk 23, targetSdk 35, version code 16, and original Java fingerprints. All **10 present Java files match** latest historic successful WRITE digests retrieved read-only from the Grandma Relay source records; six still missing locally. No older v0.1 Java was substituted.
2. Inspected live historical Grandma Relay `GPOS_WRITE` metadata for **all 16** original code-16 Java classes: verified the six missing classes have successful receipts, sizes and SHA-256. `MainActivity`, `MediaControlService`, `SpectrumEngine`, `UiForgeActivity`, and two Widget Providers. The six actual file payloads are **NOT copied into this ZIP yet**.
3. Ran the existing earlier isolated Donkey L5 practical repro again: PASS (previous **56/56** disposable checks; **30/30** independent; original-player integrity **13/13**). That reproduces earlier work; it is **not** a new canonical L5 upgrade, running audio, or a new v3 tool version.
4. Built a separate, fail-closed **code-16 source/dependency admission checker**, plus an allowlisted SHA-gated six-file importer. Actual new disposable QA and deliberate negative attacks: **18/18 PASS** (invalid source, wrong-generation/hash substitution, changed minSdk, false signer/SDK/libVLC evidence, path traversal, and fake source import rejected). First negative-oracle draft falsely failed on an innocuous docstring; corrected the test and reran all checks. No original source was changed.
5. Confirmed 3.7.6 libVLC artifact is publicly listed on Maven, but downloading it into this offline container did not succeed; its original **historical SHA** from saved GPOS source records remains an exact identity gate. No different library is silently substituted.
6. Checked this execution host for Android SDK (`android.jar`, `aapt2`, `apksigner`) and original 3.7.6 AAR: none present. Read-only exact-name Dropbox filename searches returned no original `GPOSMediaPlayer` or libVLC artifact. No protected backups, old phone, Grandpa, GitHub Actions, or private keys were accessed.

## Results — separate true gates

| Gate | Outcome |
|---|---|
| Old L5 disposable trial independently reproduced | 🟢 PASS, **only disposable** |
| Reanimator v3 / Plastic Surgeon v3 old qualified tests | 🟢 Existing qualification, reused as-is |
| Code-16 authentic source subset and identity | 🟢 Original 46 file subset SHA and 10 Java digests match |
| Code-16 full source closure | 🟠 **HOLD: six exact Java source bytes absent locally** |
| libVLC 3.7.6 native AAR closure | 🟠 **HOLD: original binary dependency unavailable here** |
| Android build-tools/SDK | 🟠 **HOLD: not installed on this isolated execution host** |
| New disposable signed APK | 🟣 **NOT BUILT** |
| Real Android9 runtime/audio/spectrum/widgets | 🟣 **NOT TESTED** |
| Safe Owner install/update | 🟣 **OWNER GATE, NOT REQUESTED** |

**Android compatibility:** genuine original `AndroidManifest.xml` has `minSdkVersion=23` (Android 6) and `targetSdkVersion=35`, so Android 9/API28 passes the declared minimum-version rule. This does not prove runtime operation or manufacturer compatibility. libVLC v3.7.6 needs ARM64 assets, so a relevant Samsung ARM64 phone is plausible subject to checks.

## Next exact technical path to installable

**Work still needed before a genuine APK can be offered:**

1. Recover the six exact Java source payloads from the existing historical `public.grandma_commands` completed source-write records using the SELECT-only query in `EXPORT_SIX_ORIGINAL_JAVA_READONLY.sql`, and pass them through `import_verified_six.py`. It refuses altered/mismatched/nonoriginal code, overwrites, unexpected paths and fake names. Preserve the original source ZIP. A read-only plugin cannot automatically turn its query output into an offline source archive in this environment; **do not claim mere server SHA receipts are transferred files**.
2. Obtain the byte-exact `libvlc-all-3.7.6.aar` (historic SHA256 `6b438ab75eb3b307d9699f4594c043f46b0a9a697521bd03729c02c0a400eb8a`) and compatible Android SDK API35/build-tools/Java/D8 and isolated debug signing identity. Verify AAR classes/assets and actual `arm64-v8a` libraries. Never access or replace the Owner's old debug signing key without separate approval.
3. Independently compile and package only the disposable build, inspect APK package/version/minSdk, signatures, libVLC native libraries, original-resource preservation and permission behaviour, then execute Android 9 emulator UI + playback/spectrum/widget/foreground-service regression. Any false GREEN fails admission. Need human auditory check after the build.
4. Only once an APK actually passes offer a **separate signed lab build** and request explicit Owner permission for a safe supervised device test. Do **not** overwrite or uninstall an existing `com.gpos.mediaplayer` without signer/version and backup custody acceptance. Prefer isolated distinct lab application identity for safe parallel install.

**Current true stop:** This execution environment has no Android build environment and cannot obtain original libVLC AAR; six authentic source payloads remain only within historical database records. The package here contains **no APK**. The next boundary is a qualified machine/build lane and full source export; remote/metered CI or Owner-device usage requires explicit separate authorization. No background work promised.

## Files and repeatability

- `ORIGINAL_CODE16_AUTHENTIC_PARTIAL_READONLY.zip`: byte-identical 46-file previous verified source subset, not a compiled app.
- `build_admission.py` → `CURRENT_ADMISSION.json` and `FINAL_ADMISSION_RECEIPT.json`, exit code 2 while unmet.
- `test_build_admission.py`, `test_import_verified_six.py`, `LAB_TEST_OUTPUT.log`: **18/18** locally executed positive+negative tests.
- `EXPORT_SIX_ORIGINAL_JAVA_READONLY.sql` and `import_verified_six.py`: passive reconstruction ticket and strict original-byte importer; NOT an external production change.
- `EXISTING_L5_FRESH_REPLAY.log`: old five-level lab harness real rerun, unchanged code; **not a new lab upgrade**.
- `SHA256SUMS.txt`: reproducible fingerprints.

**Replay**: `python -m unittest discover -s . -p 'test_*.py' -v`, then `python build_admission.py --json` (nonzero exit/HOLD is EXPECTED until genuine dependencies present).

## Opinions and bone mining

**GPOS 🟠:** We proved precise install-readiness blockers and put a tested pass/fail guard in front of rebuilding. The original Android player remains recoverable in principle but **NOT installable now**.

**Independent DM 🟠:** I agree with the technical evidence, but this is not mission completion. The earlier L5 success tested controlled fault cases; it did not include a real Android APK build. Further work needs actual bytes and toolchain, not another report or more version numbering.

**Jerry:** `Android9 compatible by minSdk` is not `Android9 runtime proven`. `Historical source-write receipt` is not `file recovered into candidate`. `BUILD ADMISSION HOLD` is not `APK ready`.

**Marusya:** Preserved exact project identity, output hashes, known missing six classes, source/AAR gates and Owner install protection. No canonical or production writes.

**🦴 BONE WATCH / MINING FINDINGS:** A build admission must require **byte-exact dependencies and executable toolchain evidence**, not just historic APK reports and matching API declaration; trap introduced as independent negative tests. Reuses existing GPOS provenance/gate QA; zero new permanent Bone, perks, or XP.

**👑 Owner right now:** No device action. Owner permission required only when a genuine build/CI lane or physical install/keys become the unavoidable next step.
