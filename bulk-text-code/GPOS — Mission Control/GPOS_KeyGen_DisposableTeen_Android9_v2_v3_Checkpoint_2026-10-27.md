# GPOS KeyGen — Disposable Teen official Android 9 APK-signing checkpoint

**Date:** 2026-10-27 Toronto (GitHub UTC completion 2026-10-28 01:43). **Authority:** Owner Go — verify official Android v2/v3 signing in disposable CI. Existing LAB06 and all real signers protected.

## Practical result

**GREEN — Signing test step passed.** The actual protected `KeyCreator.java` generated an ephemeral encrypted PKCS12 RSA-3072 key. Android SDK Build Tools 35.0.0 signed two separate manifest-only APKs for API28: one v3 and one v2-only. `apksigner verify --min-sdk-version 28 --max-sdk-version 28 --verbose --print-certs` accepted both; both certificate SHA-256 digests matched KeyCreator and matched each other. Post-sign tampering was rejected for BOTH. An independent valid signer was correctly identified as a mismatching pinned certificate. This is a legitimate disposable cryptographic/signed-APK test, not install proof.

**ORANGE — GitHub artifact delivery failed.** The run-level status is **FAILURE** because upload-artifact reported `Artifact storage quota has been hit` after the testing step succeeded. No installer or private key was uploaded, and no tests were rerun solely for storage. No downloadable CI JSON receipt exists; this report is a source/log-reconciled checkpoint, not the original runner JSON.

## Actual verification

- **PASS:** Protected original KeyCreator.java source SHA pinned.
- **PASS (different bytes from archived Debian packaging; noted):** Upstream Maven BouncyCastle 1.80 checksum sidecars verified.
- **PASS:** Authentic KeyCreator temporary RSA-3072 PKCS12 generated.
- **PASS:** Compiled Android 9 manifest checked with AAPT2/AAPT.
- **PASS:** ZIP alignment.
- **PASS:** Android 9 APK Signature v3 with original KeyCreator signer.
- **PASS:** Android 9 APK Signature v2-only with same KeyCreator signer.
- **PASS:** Both signing-certificate SHA-256 hashes match KeyCreator pin.
- **PASS:** Tampered v2 APK refused.
- **PASS:** Tampered v3 APK refused.
- **PASS:** Other valid signing identity rejected by expected certificate pin.

### Signer evidence

- **Signer SHA-256:** `26f0396eb0413a02e6d0bbd4268937e92428772c80e963e0ef3337cb94809e83` — this is the public certificate fingerprint of a disposed temporary identity, not a private key or production identity.
- **v3 variant:** `v3=true`, `v2=false`, `v1=false`, one signer.
- **v2 variant:** `v2=true`, `v3=false`, `v1=false`, one signer.
- Both tested against exact Android API 28. The v3 selection when both v2/v3 were requested on an Android9-only package is not a v2 incompatibility; the separately signed v2-only package passed.

## Original source and environment

- Existing `GPOSLab/GPOS-Reminder-Dispatch` isolated branch `gpos-keygen-disposable-android-sig-v23-20261027`; commit `60256bee011915a11c4bfb52fef76e22d691684a`.
- Original `KeyCreator.java` SHA-256 `e763e660f562ae743141722281ba257bc960f61341f56b96259aeb0149580b7d` pinned and verified by CI.
- Runner: Ubuntu 24.04, Java 17, Android SDK Build Tools 35.0.0 (`aapt2`, `aapt`, `zipalign`, `apksigner`). BouncyCastle 1.80 upstream Maven checksum-verified; **not** byte-identical to the original archive’s Debian-packaged JARs.
- Test package is `com.gpos.disposableteen.signingprobe`, `minSdk28`, `targetSdk28`, `hasCode=false`, no activities; **not deployed**.
- Runner cleanup path controlled by `trap rm -rf`; no private secrets uploaded; long-lived physical cleanup cannot be independently inspected once runner is discarded.

## Audit trail and false-positive prevention

- **Run 40616151881:** deliberately failed on archived Debian JAR vs upstream Maven JAR byte hash mismatch; cryptographic test not reached.
- **Run 40616381116:** original source, SDK, key generation and v3 verified; failed overly strict demand for simultaneous v2=true in v3-preferring Android9 APK.
- **Run 40616670847:** the corrected test step completed **SUCCESS**, all pass markers observed; artifact-upload step completed **FAILURE** due **GitHub Actions artifact storage quota**. **Overall workflow marked FAILURE**, not GREEN.
- Actual [GitHub run and logs](https://github.com/GPOSLab/GPOS-Reminder-Dispatch/actions/runs/40616670847). Test job ID `122580662309`. Upload quota means no separate GitHub artifact JSON exists.

## Gate disposition and turns

**GPOS OPINION — GREEN on API28 disposable Android APK signing; YELLOW overall KeyGen workability.** Strong cryptographic evidence; physical Android application manager and updates still untested.

**DM OPINION — GREEN on cryptography; ORANGE on GitHub delivery reliability.** Do not rerun successful signing merely to work around storage. Preserve logs and restore artifact quota independently.

**MARUSYA:** Existing LAB06 Owner field 6/6 UI and temporary key generation/save/reopen/wrong password results preserved. No KeyGen APK modified, no signer production promotion, no phone or emulator installation. PURPLE HOLD permanent signer/Owner backups/releases.

**NEXT — OWNER AUTHORIZATION REQUIRED:** For the subsequent *isolated Android 9 emulator installation/update continuity test* (same-signer upgrade accepted, wrong-signer upgrade refused), obtain a separate Owner Go. Do not silently install anything on Grandma.

**BONE WATCH / MINING FINDINGS:** Candidate reusable seam: `apksigner verify` selects the signature effective for a specific platform version; `v3=true`/`v2=false` on API28 can be correct. Test v2 and v3 in separate configurations, and always distinguish CI test result from artifact-delivery result. No Bone/XP awarded.
