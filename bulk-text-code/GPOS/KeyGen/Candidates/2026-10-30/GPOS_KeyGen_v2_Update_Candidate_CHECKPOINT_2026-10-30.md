# GPOS — KeyGen v2 update candidate / Owner's first permanent key checkpoint

**Date:** 2026-10-30 America/Toronto. **Home:** existing GPOS KeyGen workstream. **Mode:** Prepare source upgrade, not remote execution/release.
**Authoritative order:** Owner -> GPOS -> Project; no new factory, no alternate packaging app.

## My English — what happened
Owner's real Galaxy S8 Android 9 screenshot (09:52 local) shows the installed **GPOS KEY MAKER / GPOS Key Generator Permanent v1**, application name **Keygen**, Permanent selected, with app message **"ENCRYPTED COPY SAVED AND REOPENED • gpos-keygen"** and public SHA-256 certificate/document fingerprints. This confirms reported on-device permanent signer creation plus successful encrypted document save and immediate reopen. It does **NOT** demonstrate a second independent backup, independent offline restore, or use of this new certificate to sign another application.

Public certificate SHA-256: `73b94ee960bf5890c2324899be063a73dd7f428b9a5f8d8d25cb189dd9b16c7b`
Public encrypted document SHA-256: `0b2e61f37eb282d4c506a3caa27d8323aa3e7ce967bc05b6d0d9cca9d45a6cb9`
The screenshot explicitly states: **"Still requires independent second backup and Owner acceptance."** Passwords and any private-key bytes were not viewed, requested, written into files or transmitted.

The newly created **Keygen** application signing key is NOT the same thing as the existing **GPOSKEY1 APK signing certificate** used to sign installed KeyGen v1. Android v2 in-place updating must retain package ID `com.gpos.keymakerlab.permanent`, increment versionCode 1 to 2, and be signed by the **same original installed v1 APK certificate**. Never switch APK signers silently; don't uninstall v1 or overwrite existing originals/data.

## Owner design corrections — delivered source candidate
- Visible header must read **GPOS KEY GENERATOR** instead of **GPOS KEY MAKER**; collapsed Settings heading and accessibility label follow.
- Subtitle simplified to `Permanent v2 • Offline`, tertiary line `LOCAL KEY WORKSHOP • OFFLINE`, avoiding duplicate brand text.
- Slimmer 18sp primary title for Galaxy S8, reduced card/panel padding, page whitespace, section gaps and button padding. **Preserve minimum 44dp touch targets** and original protected icon, gold/green color system, native Temporary/Permanent shared form, Android 9 compatibility.
- Button `GENERATE TWO SECURE PASSWORDS` shown only in Permanent mode uses `java.security.SecureRandom`, creates two distinct random 24-character alphanumeric passwords, fills signing+confirm and independent-backup+confirm fields, while manual entry remains possible. No secret logging, clipboard copy, cloud export or implicit key creation.
- Recovery section corrected to `RECOVER SAVED KEY` (remove misleading `TEST` wording).
- No changes to permanent cryptography, SAF encrypted-backup creation, recovery, offline Android update policy, original icon, package ID, or release authority.

## Prepared and tested exact source artifacts
1. `GPOS_KeyGen_v2_1_AutoPasswords_SlimRename_SourcePatch.py`
   SHA-256: `252535db516a5d31cbce364a724593d3ae95a991e57fd4d916904d434693628b`
   Applies exactly once *after* original v1 LAB04 + compact + LAB06 + felt + Owner-approved permanent flags/copy changes, to isolated staged MainActivity.java. Strict anchor refusal; protected signer methods must remain present.
2. `GPOS_KeyGen_PERMANENT_v2_Prepared_OneShot.py`
   SHA-256: `300960ce0ca20a4de0d817a450573d4c88a19c9c34582f9e1cf8bf1f0c8eda18`
   Derived from protected original `GPOS_KeyGen_PERMANENT_OneShot_FIX02_2026-10-30.py`, previous SHA-256 `072b0cd0812cc93e241ad159b39ef51ef2dd476f7d3271358634ff1c30f65879`. Preserves original 22 immutable source pins and bundled crypto/updater. Exactly 14 hash-pinned staged components (the original 13 + new surgical UI patch). No remote signing secrets, no automatic signing or installation.
3. `test_v2_candidate.py`: isolated source and Java generator contract regression checks. **33/33 PASS**; Java 21 generator compiles and 1,000 produced passwords each pass 24-character charset/uniqueness. `--selftest` on prepared one-shot **PASS**.

**Qualification limit:** These are source-fixture, bundled-recipe integrity and standalone generator checks. Full 22-file assembled MainActivity native Android Java compilation, APK signing, APK manifest/certificate comparison, device upgrade, key recovery and retained-data validation are **NOT RUN**. No Android toolchain installed in this ChatGPT container. **No actual v2 APK exists from this turn.** Do not claim updater ready to tap.

## Correct next sequence; no repetitive temporary tests
1. On installed v1, verify first permanent key recovery via existing `4 RECOVER SAVED TEST KEY` and compare public fingerprint above; do not reveal passwords. Preserve a truly independent second encrypted backup and recovery proof before production use.
2. Use current verified existing S8 Lil Baker route only, to build ONE **v2 unsigned candidate** from the prepared one-shot. Do NOT overwrite original builder/v1 or download random ZIPs.
3. Sign the candidate **only with existing local GPOSKEY1_RELEASE_v1.p12 KeyGen APK signer**, verify installed v1 certificate fingerprint equals v2 signer; `versionCode=2`, package `com.gpos.keymakerlab.permanent`, Android API28 supported.
4. Stage verified signed v2 under the **existing** `Internal storage/GPOS/APKs/TEST/KeyGen/`, preserve v1 signed APK. Owner uses installed Settings offline updater; confirm retains app data and first permanent key encrypted backup.
5. Test compact UI, header rename, two distinct generated passwords, manual override, crypto backup/restore, valid and invalid update signer. Keep RELEASED behind Owner/Spike gate.

**Current traffic:** 🟢 v1 installed, permanent key encrypted-save/reopen on device (screenshot); 🟢 v2 source recipe candidate + local tests; 🟠 second backup / independent recovery unproven; 🟡 v2 Android native build and in-place upgrade unproven; 🟣 release HOLD.

**GPOS opinion:** reuse original core and bakery; Owner's source changes are ready for first scoped native build, no manual TEMP repeat.
**DM opinion:** agree; do not conflate public permanent key cert fingerprint with installed APK update certificate. Do not use newly created permanent cert to sign the upgrade without signature comparison and Android migration plan.
**Jerry:** fixes Key Maker/Generator terminology, misleading `TEST KEY` restore label, redundant header and whitespace. **Marge:** visually tighten without sub-44dp touch controls. **Marusya:** public fingerprint + status + source provenance, no signer/secret leakage. **Bone mining:** ergonomic checks for critical credential UX and evidence-labeled backup proof are reusable candidates only; no Bone ID/XP minted.
