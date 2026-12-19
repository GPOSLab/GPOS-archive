# GPOS Key Generator v2.3 — Grandma signed TEST APK receipt

**Date/time:** 2026-10-30, approximately 19:05 America/Toronto.  
**Workstream:** Existing GPOS KeyGen / Lil Baker.  
**Evidence:** Owner real Samsung Galaxy S8 Android 9 Termux screenshot `Screenshot_20261030-190518_Termux.jpg`.  
**Status:** 🟢 SIGNED TEST APK STAGED; 🟣 INSTALL / RELEASE HOLD. This receipt advances and supersedes *the incomplete device-signing status* of the earlier October 30 source-only, signer-HOLD and finish-v5 checkpoints. It does not replace protected files, existing GPOS doctrine, signer custody, or original KeyGen v1.

## My English — what happened
The existing Key Generator v2.3 unsigned Android candidate was reused; we did not rebuild the app or generate a new signing identity. After v5 of the authenticated finish shelf repaired brittle certificate-text parsing and duplicate unsigned-APK admission, Grandma aligned, signed, verified and staged a v2.3 TEST APK. The script returned success. The original KeyGen v1 remains the last-known-good installed app; Android in-place update and data preservation have **not** been tested or authorized.

## Literal real-device result
```
GPOS_ZIP_ALIGN_DEBUG_PASS
GPOS_V2_TEST_BUN=SIGNED_AND_STAGED
APK=GPOS_Key_Generator_v2.3_TEST_SIGNED.apk
V1_V2_APK_CERT_SHA256=348479c5ba76cf3da522433c157fc4a02317b7461a57ccd5d73888185183ecc7
RELEASED=UNTOUCHED
INSTALL=NOT_STARTED
APK_SHA256=6173a5c1efd6234ca0e9457a42f525131dd90ff6a20a2ef9b001e121c2a8e5c9
GPOS_V2_FINISH_EXIT=0
```
**TEST location reported by finish script:** `Internal storage/GPOS/APKs/TEST/KeyGen/GPOS_Key_Generator_v2.3_TEST_SIGNED.apk`. Real local APK SHA-256 is printed by the on-device script; source does not hold or download private signing keys.

## Recovered production contracts
- Authenticated source shelf: existing `gpos-keygen-v2-source-shelf` in existing GPOS Grandma Relay Supabase project, revision **5 ACTIVE**; revision-5 source bundle SHA-256 `a29e790c9df884870bd5b68e6fc6f1efa06f1f753330ce61671242cc47e34ea9`.
- Version-5 `/v2-finish` script SHA-256 `f8a687e860ca2f2bcfa0ca8a12fb34d56eb93368c7ee5f387a3e1c71ed90efe9`; live source readback and matching digest verified at repair time; matching authorized script hash enforced by the Owner's command.
- Protected original Lil Baker function `gpos-s8-keygen-lilbaker-v1` version **16**, source SHA-256 `64cadef39bec73cfc1d158d9a6ee674d3ebcef6bd3caf30f10a2073c9a9a4341` remained unchanged at repair readback.
- Local APK signer is existing `GPOSKEY1_RELEASE_v1.p12` with its protected local password-file custody; **not** the in-app created permanent key `gpos-keygen` (separate certificate SHA-256 `73b94ee9...`). Do not display or export credentials.
- Original three unsigned v2 candidates found on Grandma (`PERMANENT_2ghw90qy`, `PERMANENT_3bggiywp`, `PERMANENT_7t5u8a8l`) had identical sorted named ZIP-entry content fingerprint `734da2c6fe802d616a3fb72c54d3d2b9522b0e17ebb0eb71063e4044c7d53514`. Whole-file SHA-256 values differed despite identical named ZIP-entry contents; ZIP metadata is a plausible explanation but not separately inspected. Source provenance of each remains subject to relevant receipts. v5 finisher explicitly admitted only those three, rechecked fingerprint and selected `PERMANENT_3bggiywp` as predesignated candidate.
- Archived v1 signed APK certificate previously verified on-device using unfiltered `apksigner` output; existing GPOSKEY1 public certificate matched. Device finisher reports signed v2 certificate matches archived v1 certificate.

## Boundaries / next action
- **NOT PROVEN:** actual installed v1 package APK signer fingerprint, actual Android in-place v1->v2 install, retaining app data and encrypted permanent-backup usability, updater button on Grandma, full device QA, release approval. No deployment or installation occurred in this screenshot.
- **NEXT:** read-only verify the installed v1 package path / certificate against the archived v1 certificate fingerprint, if Android permissions permit; stop safely on denied access or mismatch. Then require Owner approval for the controlled TEST update from the existing v1 Settings → INSTALL UPDATE FROM APK; preserve protected backups and v1, observe Android confirmation and post-update recovery. No automatic install, uninstall, replacement signer, source regeneration, or TEST-to-RELEASED promotion.
- **GPOS OPINION:** 🟢 Native TEST signing/staging PASS; 🟣 install/release Owner HOLD.
- **DM OPINION:** Agrees; validates success boundary and recommends installed-v1 signer/public identity before controlled install, then device/regression QA.
- **Jerry:** distinguish signing/staging from install; no more old parser/no need to retype passwords; small-screen one-command discipline.
- **Marusya:** This is the newer observed device-signed TEST state; keep older receipts as provenance, not as current signing status.
- **Dobby / Gertruda / Bone Smuggler:** candidate reusable finding — when byte-identical named APK contents differ only in whole-file metadata, preserve and compare rather than rebuild; parse signer fingerprints across tool-label variants with strict validation. Appraisal only; no Bone ID/XP invented.
