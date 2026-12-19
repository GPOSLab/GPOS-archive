# GPOS — Key Generator | Real Bakery specimen M02 / Seven Lessons
**Date:** 2026-10-26 (America/Toronto)  
**Classification:** additive, read-only Donkey Laboratory/Marusya continuity receipt. **No APK build, installation, production key, signer, source/repository/cloud write or authorization change.** Existing KeyGen records and Micrathene M01 remain authoritative for their original scope.

## In My English
KeyGen genuinely produced a disposable LAB04 Android APK on Grandma on October 25, but the Bakery also reported HOLD from defective acceptance checks. The APK is NOT proven installed or functional, is debug-only and does NOT constitute a permanent production key generator. We retrieved **three actual historical KeyGen Bakery ZIPs** and checked their original byte-level manifests, icon continuity and source guards in throwaway copies. A newly observed manifest problem in one archived packet was confirmed and diagnosed. No new APK was baked in M02.

## Preserved, later field truth — do not regress to earlier v7 statuses
- Owner's Galaxy S8 / Android 9 screenshots document an existing actual LAB04 compiled debug APK at `/data/data/com.termux/files/home/GPOS/LilBaker_KeyGen/runs/LAB04_20261025_214136/GPOS_KeyGen_LAB04_Permanent_DEBUG_NOT_FOR_INSTALL.apk`, reported SHA256 `9a4452edaa538f74cabd1b46a6df2b4c6480c5afc9ab413266516e13623c6515`. This is screenshot/source-record evidence, not independent APK-byte custody in this audit.
- Reported package: `com.gpos.keymakerlab.permtrial`, versionCode=4, minSdkVersion=28, targetSdkVersion=35. Owner-reported `apksigner verify --min-sdk-version 28 --max-sdk-version 28` PASS, Signature Scheme v3=true, v2=false, one signer. No real device launch or permanent-key feature acceptance.
- Builder's `WRONG_MIN_SDK_REJECTED` and v2-only signature acceptance were **false-negative build-receipt guards**, not proof that compilation failed. Do not alter the signed APK or rewrite its existing machine receipt based on this supplemental evidence.
- Historical actual blockers: repeated `APPROVED_ICON_CHANGED` from two conflicting overlay/icon checks, then `COMMAND_FAIL_69` zipalign CLI requiring `-f -p 4` versus builder's `-f 4`. Bounded local corrective recipes were separately prepared and documented. These episodes preceded the compiled APK.
- **Live function readback 2026-10-26:** `gpos-s8-keygen-lilbaker-v1` ACTIVE **v7**, function SHA256 `59aa3dac37d44baece4fec82947a08d42e191e97e0eb148c612172e06b9e0219`; four original source-part functions remain ACTIVE v1. Later local patches are NOT a live cloud v8/v9 deployment.

## M02 direct archive evidence — actual Library bytes
Source archives read by immutable Library file identity, materialized into isolated local workspace. Audit JSON: `M02_archive_checks.json` (supplement, no signing secrets).

| Actual original archive | SHA256 | CRC/safety | Original verification on temporary fresh extraction | Icon situation |
|---|---|---|---|---|
| `GPOS_KeyGen_LAB04_SourceHandoff_v03_2026-10-24.zip` | `afca3fdce581d99d22c7f6b62ad245c6c5098c13abaf4787a454a43df33a0ecf` | PASS; 30 members | 29/29 PASS | Overlay icon differs from protected original; historical alternative |
| `GPOS_KeyGen_LAB04_Original_UI_Permanent_Update_Bakery_2026-10-25.zip` | `f90e5b4c8b980925e48040b1104fcb22e0f1d2a1ed8a9e42e81026645d29a01c` | PASS; 37 members | 36/36 PASS | Overlay matches protected original byte-for-byte |
| `GPOS_KeyGen_LAB04_Existing_Bakery_OwnerPatch_2026-10-25.zip` | `b95e159d6e34d310aa446a4d3422837ee92a8605912f456291056f73abdd044e` | PASS; 34 members | FAIL, exit 69 | Overlay matches protected original, but archive manifest references missing files |

**Newly verified M02 failure — orphan checksum manifest entries.** The OwnerPatch archive has 35 manifest rows but lacks two listed artifacts: `__pycache__/build_keygen_lab04.cpython-313.pyc` and `__pycache__/lab04_patch.cpython-313.pyc`. These entries are missing rather than hashed and corrupted. The archive's *own unmodified verifier* returns `PACKET_HOLD: checksum mismatch __pycache__/build_keygen_lab04.cpython-313.pyc`. In one disposable copy only, dropping those two missing bytecode-cache references allows the original verifier to pass **33/33**. Original archive unchanged. This is a **packaging/manifest hygiene defect in that archived packet**, not evidence of corrupted approved Java/Android source, and does not imply this exact packet was the live phone recipe.

**Protection/negative proof.** All three archives passed CRC, unique member names, no traversal/symlink checks. The original verifier rejected a deliberately tampered README in every fresh extracted disposable copy. No protected source edits.

**Archived validator contracts.** Each preserved builder file still contains a brittle `sdkVersion:'28'` string check and a v2-only signing-output acceptance check, and old `zipalign -f 4` arguments. This proves the defect exists in these *historical source packets*. It does NOT prove a locally patched later phone builder still contains them. Field screenshots separately establish that the specific Android 9 APK had valid `minSdkVersion=28` and v3 signing.

## Application of seven earlier pending candidate lessons
1. **Slime routing — 🟡:** bounded, known-good local helper/route rather than unlimited retry. Historical zipalign error demonstrates why an exact interface contract is useful. No measured adaptive-route benefit.
2. **Self healing — 🟢 source discipline; 🟡 runtime:** preserve exact APK and original icon, repair copied builder/manifest only. No real crash-recovery or permanent-key rollback test here.
3. **Glass memory — 🟢 actual finding:** one real archived packet fails its own manifest, despite CRC PASS; another later packet passes 36/36. Restore completeness and source-truth differ.
4. **Plant signals — 🟡:** distinguish TRUE `COMMAND_FAIL_69`/missing manifest from false SDK/signature guard alerts. Telemetry detector not installed or benchmarked.
5. **Bacterial contracts — 🟢 actual finding:** `zipalign` CLI flags, protected/overlay icon checks, SDK-parser output and signed-APK witness are distinct contracts; 1 component's PASS does not establish assembly/product PASS.
6. **Pigeon cues — 🟢 actual finding:** multiple historical valid CRC archives are NOT interchangeable or equally current; old icon overlay and own false guards illustrate stale/incorrect authority.
7. **Gel resource budgeting — 🟡:** do not repeat RSA crypto/JVM tests already passed merely because an APK parser mislabels output; targeted acceptance correction and one real Android smoke test suffice, subject to gates. No measured CPU/battery savings.

All seven remain **PENDING** original Learning Runtime v0.5 candidates; M02 does not constitute approved lesson integration into live Lil Baker or prospective independent holdout/evaluator trial.

## Present verdict and exact next proof
- **🟢 GREEN:** Actual reusable source/identity and archive problem evidence; actual Android9 LAB debug APK previously built and structurally validated by Owner screenshots.
- **🟠 ORANGE:** One archived OwnerPatch packet has orphan manifest entries; the device-side builder's SDK/signature receipt guard was overly strict. An archived packet is not synonymous with current phone builder.
- **🟡 YELLOW:** Reusable seven-lesson advisory mapping to live Bakery. No installed hook or demonstrated automation improvement.
- **🟣 PURPLE HOLD:** `DEBUG_NOT_FOR_INSTALL` status, test installation, real permanent PKCS12 key custody/backups, genuine self-update/same-signer lineage, Owner release and production signer.

**Next smallest action:** do NOT rebuild merely to reproduce structural PASS. Preserve existing APK and screenshots. Reconcile NOT_FOR_INSTALL and Owner test-install policy, separately repair/qualify Bakery acceptance parsers *in a disposable source copy* against authentic `aapt2`/`apksigner` output; only then, if Owner authorizes, conduct an isolated LAB install/smoke test without replacing installed BETA. Fix future packet manifests by excluding transient `__pycache__` or regenerating manifests from final included files; never hotpatch protected original archives or security gates blindly.

## Specialist effects, provenance and continuity
- **Ray/Gertruda/Dobby:** exact preserved originals and SHA, distinguished historical packet from phone build and cloud function.
- **Donkey:** actual original archive verifiers run in fresh temporary extractions, tamper refusals tested, two orphan manifest entries diagnosed, repair in temporary copy only.
- **Farnsworth:** explicit distinction between signed-build evidence and false-positive/false-negative receipt checks.
- **Jerry:** `built` ≠ `installed` ≠ `permanent key`; historical v7 HOLD ≠ later Oct25 successful debug APK; CRC ≠ complete restore.
- **Marusya:** this additive source-linked M02 record; no canonical project CURRENT silently superseded.
- **Dobby + Gertruda + Bone Smuggler / BONE WATCH:** candidate **“Transient compiled bytecode-cache names must not survive in a final source manifest when bytes aren't included”**. Existing evidence-grade/contract lessons reinforced. No Bone ID, Owner approval, new XP or autonomous character action invented.
