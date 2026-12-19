# GPOS Universal APK Builder 1.0 — RC6, ORIGINAL PPF dispatch qualification

Date: 2026-10-21. Existing project and factory ONLY. RC6 is a bounded *disposable executor qualification*, NOT a real Android build and NOT a new compiler/factory.

## What actually ran

- Pinned original `ppf.py`, SHA-256 `e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b`, executed action `test` with original pinned `source_ferry.py`, SHA-256 `9acf5ebcceb55c34ff5fc944fdaeca7d886e392b2a07d6b46f8a66baf989ecf8`.
- RC6 `tests/test_rc6_original_ppf_build_dispatch.py` uses **the actual original PPF** to invoke an isolated, non-Android `build` marker fixture. It verifies a valid receipt, correct `PPF_ACTION`, exact artifact SHA-256, and no `.apk`, `.jks`, or `.keystore`.
- Negative tests refuse missing action, string/shell command, unsafe receipt path, no artifact, failing subprocess, wrong action, modified original PPF and unapproved host metadata.
- A negative test bug was discovered in the first run: it incorrectly re-entered `setUp`, which reset `self.ppf` to the valid original. We repaired the test to validate the maliciously modified file explicitly. **First run 140 PASS / 1 FAIL; after repair original PPF suite 141/141 PASS, exit 0.** Preserve both observations; no inflated counts.
- Original pinned RC3 evidence ZIP SHA-256 `731882c795fdf529d2ffc1bf207a0c445b56fe1004e96e546c58bbe05af94fa5` supplied real six-file R&R snapshot SHA-256 `d4a02616daec1365ed86bfe347e21f7a3d13a7158ecda3053c0a1dff630899ec`. RC3 Source Ferry restaged a new disposable copy; RC4/RC5 reviewer rechecked identity and source immutability, 6/6 verified.
- Real R&R `.ppf.json` still calls the known original Gradle path `gradle :app:assembleDebug --no-daemon`; this action was **not executed on R&R** because Gradle 8.9, Android SDK platform 34 and Build Tools 34.0.0 were absent from the disposable host. The local host has a Java 21 executable; JDK presence does not substitute for the missing Android toolchain.

## HOLD and permissions

- `RC6_REAL_RR_HOST_HOLD.json` decision: `HOLD_HOST_TOOLCHAIN_UNAVAILABLE`.
- Owner previously said `Go` for a **single disposable debug-build attempt**, not blanket CI, signing, release or remote-computer permission. Consent does not conjure a toolchain. No consent re-asked and no execution forged.
- Grandpa is closed. **No Remote Desktop Commander, laptop login, laptop status lookup, remote commands, phone work or other device contact occurred.** No third-party paid CI, SDK download, compiler install, release signing, permanent key, installation or publishing.
- No APK was compiled. No real R&R `build` action was invoked. The fixture marker is NOT an APK.
- Original Grandma APK Builder v0.99 remains protected; do not reconstruct or overwrite without verified source and a separate recovery process.

## Specialist notes (methods, not ceremony)

- **Ray/Jim and Source/Test Fairies:** pinned original Ferry, PPF and exact six-file R&R provenance with reject-on-mismatch.
- **Donkey Laboratory / Spike / Farnsworth:** exercised successful action routing and refusal paths, found false-negative-test coverage bug, reran after repair; retained receipt.
- **Jerry:** enforced distinction between synthetic dispatch marker vs real R&R build; ensured laptop-closed restriction is explicit.
- **Marusya:** CURRENT transition RC5 -> RC6 provisional until committed/hashes verified; retain original v0.99 and separate device/production gates.
- **Dobby / Gertruda / Bone Smuggler:** candidate reusable finding: tests of a tampered fixture must not reset the subject under test in `setUp` during assertion; record failed run before repair. Do not award fictional XP or promote a Bone without appraisal.
- **Shaun / production chain:** retain existing machine, do not introduce duplicate compiler or paid CI just to turn the status green.

## Next bounded step

Qualify a separately authorized, free disposable Android toolchain (Gradle 8.9, compatible AGP 8.7.3, platform android-34, build-tools 34.0.0, appropriate JDK), pin downloaded binaries and cache policies, run one reviewed `:app:assembleDebug` through **original PPF** on a fresh R&R stage, then inspect actual APK SHA-256/structure with TOOL002 and independent QA. Installation, permanent signing, release and CI are all separate gates. Ask the Owner first if the work ever requires Grandpa; do NOT use remote access to check availability.
