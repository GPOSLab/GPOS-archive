# GPOS Material Factory — Android API 36 RC1 phone recovery checkpoint

Date: October 14, 2026
Project: ONE Material Factory application, integrated Gecko v0.2 + Chameleon v0.1 modules.
Status: Android debug APK compilation and structural/signing checks GREEN; Android actual device installation/function and Google Play commercial release NOT YET QUALIFIED.

## Exact current build
- GPOS private repo: GPOSLab/GPOS-Reminder-Dispatch
- Isolated, protected-from-unrelated-commits lab branch: gpos-mf-api36-lab
- Build commit: c72cd86418e79a89b93e1f49adb4df83cb41ec9f
- Successful GitHub Actions job: https://github.com/GPOSLab/GPOS-Reminder-Dispatch/actions/runs/38644806926
- PPF v0.1 runner, Java 17, AGP 8.10.1, Gradle 8.11.1, Android compile/target API 36 and minSdk 26.
- Source ZIP: MaterialFactory_ANDROID_API36_PPF_SOURCE_ONLY.zip
- Source ZIP SHA256: fbe05ab28db50ff154bcf0422616d5bf4f6a5a0f45609dada5f63f6fb07d5172
- Built APK: GPOS_MaterialFactory_Gecko02_Chameleon01_API36_RC1_debug.apk
- APK SHA256: 6f7636367a92c1c9588ea100c66c7671ad23d47ad80c30a7d830949652ecffe3
- APK bytes: 457809
- Package: com.gpos.materialworkshop
- Version: 0.3.0-rc1 / versionCode 3
- APK Signature Scheme v2: VERIFIED
- APK debug signer SHA256 certificate digest: f7a3589f7a104dcaaac014a797f048918c41cd078c63b4419b7f8e69d8ec38da
- GitHub artifact proof ZIP: GPOS_MaterialFactory_API36_Debug_BuildProof.zip
- Artifact ZIP SHA256: 91385f1a67061c41e511f620b092e4433578cea21283d9697630b48c1fc4b776

## First proof / verification
- Source SHA256 intact; Zip test PASS.
- PPF inspect PASS: 42 source manifest entries, protected content unchanged except approved build files.
- PPF test PASS: 29/29 Android source static checks, 26/26 Java ExportPolicy checks.
- Native Android assembleDebug PASS; Gradle 32 tasks; debug APK verified with apksigner; package identity and target API 36 checked by aapt; independently rehashed after GitHub artifact download.
- Device install, launch, export actions, permission prompts, and Android 16 edge-to-edge screens: NOT YET TESTED.

## Recovery and safety instructions
1. On replacement phone, use ChatGPT website or a trusted private GPOS storage location to download the exact APK; compare SHA256 if possible.
2. This debug APK can be installed only after the device's ordinary Android confirmation for installation from that download source. Never grant broad storage privileges just to download it.
3. Open Material Factory, switch Gecko and Chameleon, generate/switch finishes, export a small PNG and recipe, close and reopen; photograph any exception/permission prompt; record the test result.
4. If an older app with the same package ID is installed but signed by a different key, Android may reject an in-place update. Do NOT uninstall first without checking whether there is application data to preserve. Debug signing key is not archived and must never become a commercial upgrade key.
5. For future commercial release, set up a durable production signing identity and owner-controlled backup, create an AAB, then qualify Google's policies and real-device behavior. Do not call this build Play-ready.
6. Keep phone/Android recovery independent from Windows/EXE recovery. Weekly scheduled backup and tested restore are NEXT work, not proven or activated here.
7. Grandma's former phone and its relay are retired. This recovery lane requires neither old phone nor RDC/Grandpa.

## Dual-line assurance separation
Android build: PASS for local source and native APK compile; DEVICE HOLD; Google Play release HOLD.
Windows build: NOT INVOKED; previous Windows source and candidate preserved separately.
Independent release approval: HOLD until actual Android runtime test and subsequent release build.

BONE WATCH: No new Bone. Candidates: offline-source-PFF-transport by SHA-pinned private ZIP; private hosted APK proof and recovery manifest. Need at least a restored device installation before promotion.
