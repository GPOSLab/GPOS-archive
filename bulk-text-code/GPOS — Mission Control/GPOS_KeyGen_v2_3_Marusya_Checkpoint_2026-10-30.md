# GPOS Key Generator v2.3 — Mission Control current checkpoint
**Date:** 2026-10-30 (Toronto). **Authority:** Owner request to prepare UI/backup corrections and prove the EXISTING offline update button on Grandma. **Scope completed:** source preparation and local tests only. **Status:** 🟢 source candidate ready; 🟡 actual Android-native build/sign/install unverified; 🟣 RELEASED/production reliance HOLD. Supersedes earlier v2.2 source-only candidate but does not supersede the installed v1 or real backup.

## My English / Owner intent
Retain the real installed working GPOS Key Maker Permanent v1 and existing signing identity; update that exact app in place to sleek **GPOS KEY GENERATOR**. No more temporary-key reruns, new disposable applications, ZIP-download pipeline, or Grandma folder creation panel. One application, two main user tasks (CREATE and RECOVER), compact cards/buttons with Android 9 touch targets, one-tap auto-generation of two DIFFERENT 24-character passwords, and manual entry permitted. Keep original public certificate and encrypted permanent backup from the user's October 30 creation/recovery evidence. The Owner reports the second-copy UI button nonfunctional and instead intends to manually copy the SAME encrypted backup to a USB stick and independently to Dropbox, retaining the original on Grandma. USB/Dropbox copies and independent restores remain unverified; do not automatically upload secret backup files.

## Real evidence to preserve
- On Grandma S8 Android 9, v1 installed, opens and saved/reopened one encrypted permanent backup, later **PINNED SIGNER VERIFIED** with matching certificate SHA-256: `73b94ee960bf5890c2324899be063a73dd7f428b9a5f8d8d25cb189dd9b16c7b`; encrypted document SHA-256 `0b2e61f37eb282d4c506a3caa27d8323aa3e7ce967bc05b6d0d9cca9d45a6cb9`. These are public fingerprints, not credentials. Both passwords must remain out of chat.
- V1 **APK signer** is a different identity, created locally on Grandma in `~/GPOS/KeyGen_Signer_Custody/GPOSKEY1_RELEASE_v1.p12`, with a separate protected local password file. DO NOT sign an update using the newly generated *in-app* permanent signing key. Same package ID (`com.gpos.keymakerlab.permanent`) + **same v1 APK certificate** + higher versionCode (`2`) required.
- Intended canonical test APK home: `Internal storage/GPOS/APKs/TEST/KeyGen/`; original v1 APK and encrypted backups unchanged. RELEASED only after real gates.

## Actual source changes (v2.3)
- Recovered original v2.2 immutable-source bundle, corrected a found **native builder import filename mismatch** that older source-only tests did not catch. New native builder `--help` truly imports new patch successfully.
- Retained original source 22 pins and 14-member bundled recipe with changes only to native builder import, surgical UI source patch and two display strings in existing offline updater (Key Maker -> Key Generator). No updater validation, crypto, SAF save/restore or package IDs changed.
- Visible GPOS KEY GENERATOR branding, Permanent v2, compact original green/gold palette and icon.
- Two 44dp task tabs: **CREATE KEY / RECOVER KEY**. CREATE shows Application, Key Type, Protect Key and Create action; RECOVER reveals temporary/permanent recovery sections, no need to scroll through creation controls.
- Sequential section headings 1,2,3,4 (temporary recovery),5 (permanent recovery); former 6 was merged; Grandma folder tools gone from KeyGen UI only, not physically deleted from phone or library.
- `GENERATE TWO SECURE PASSWORDS`: Java SecureRandom generates two distinct 24-character passwords and fills signing+confirm and backup+confirm (manual remains). No secret export/logging.
- Reported nonworking SAVE SECOND ENCRYPTED COPY button **no longer mounted into the UI**. The preexisting object/handler is left protected and unused, avoiding incidental regression; workflow guidance instead says copy SAME encrypted file to independent USB/Dropbox and verify recovery. No claim of successful USB/Dropbox replication.
- Original Android-9 updater `Lab04OfflineUpdater.chooseApk()` and same-package, same-signer, increasing-version gate retained; the two Key Maker user-facing prompts corrected to Key Generator.

## Local tests actually executed in current turn
- One-shot hash-pinned source staging `GPOS_PERMANENT_SELFTEST=PASS` (14/14 source members; original commit/source pins unchanged). No Android native build in ChatGPT container.
- Python source/Java checks **45/45 PASS** including patched UI anchors, no repeat patch, protected core, original signer/update policy, actual builder import (`--help` executed), real Java `Lab04UpdatePolicy` compiled and 8 passed admission/rejection cases, plus real Java SecureRandom generator compiled and produced 1,000 unique 24-character outputs.
- Source patch SHA256 `aa405bffa2de5c28c2d7f5da6a8c74fd8c87edd33256017f51daeae2b880017b`.
- Single ready-to-bake source recipe SHA256 `9099c1b740f7eeb4360c4e46927db82735d991b7b8bb81d00f6793d831bb1dd3`.
- `test_v2_3.py` is the locally executed test runner; script and bundle preserved in Library under `/GPOS/KeyGen/Candidates/2026-10-30/`.

## Gates / incomplete work
- No v2.3 APK exists here. Native aapt2/d8/zipalign/apksigner and signer credentials are on Grandma, not in this sandbox. The S8 Hands service last seen `2026-10-27 01:19:42.758 UTC`, so no current qualified live remote execution road to Grandma. No cloud function/repository/remote job changed.
- Native compile, signing with exactly v1's existing APK certificate, signature/version check, in-place install, preserved data, actual status of Settings update button, rollback behavior, mobile visual QA, Donkey device regression, full Dirty Thirteen, Angry Jury, Spike release approval all **NOT RUN**. Do not claim update button PASS on source-policy tests alone.
- The previous candidate v2.2 selftest falsely passed while builder imported a nonexistent v2.1 filename. New candidate explicitly tests builder startup imports. Candidate finding for Bone Mining, no XP/Bone assigned.

## Next exact approved path when Grandma can execute existing authenticated bakery
1. **ONE** native compile of v2.3 recipe via existing Lil Baker on S8; preserve v1, original signer and encrypted backup, no production release.
2. Locally align/sign v2.3 candidate with already existing GPOSKEY1 APK signing identity (not the in-app generated permanent key). Verify installer v1 and v2 signatures match, same package ID, versionCode v2 > v1, API 28; save signed APK in canonical TEST/KeyGen without overwrite.
3. From **installed v1**, Settings -> **INSTALL UPDATE FROM APK**, choose TEST candidate. Verify first-button selection/verification outcome, Android confirmation, installed v2 opens with retained data and settings; then test generated password UI, manual override, backup recovery and invalid signer/downgrade refusal separately. No silent auto-install or bypass of Android confirmation.
4. Only Owner/Spike release approval may promote TEST to RELEASED. Second USB/Dropbox custody/recovery remains a separate production reliance gate, not a blocker for controlled TEST.

**GPOS OPINION:** 🟢 source correction ready / 🟡 device update unproven. **DM OPINION:** agrees; do not confuse updater policy unit tests with live update-button proof. **Jerry:** terminological + scroll + folder/button friction fixed in source. **Marge/UI Forge:** source-spacing candidates only; no mobile visual check claimed. **Marusya:** current candidate supersedes v2.2. **Bone mining:** reusable build preflight must actually import real builder; no Bone/XP.
