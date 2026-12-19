# GPOS — Key Generator v2 CURRENT candidate (v2.2 source correction)

**2026-10-30 — CURRENT source-only, no APK built/deployed.** Supersedes earlier v2.1 source candidate and source-recovery packet created earlier today. Does not supersede installed KeyGen v1, its encrypted permanent-key backup, original signing identity or protected sources.

## Owner's real Android 9 result
- On-screen **ENCRYPTED COPY SAVED AND REOPENED • gpos-keygen** with certificate SHA-256 `73b94ee960bf5890c2324899be063a73dd7f428b9a5f8d8d25cb189dd9b16c7b` and encrypted document SHA-256 `0b2e61f37eb282d4c506a3caa27d8323aa3e7ce967bc05b6d0d9cca9d45a6cb9`.
- This proves one local saved/reopened encrypted permanent backup, **not** independent reimport validation or an independently protected second backup. Do not reuse as production signer until the latter tests are observed.
- **Use existing Section 7 `RECOVER PINNED PERMANENT SIGNER` for the actual permanent-key restore test.** Section 4 is temporary-key recovery only. On verified restore the app enables **SAVE VERIFIED SECOND ENCRYPTED COPY**, which needs a truly independent protected storage location. Never disclose passwords or key material to chat/cloud.
- Newly created `gpos-keygen` certificate is NOT the same as the **existing GPOSKEY1 Android APK signer** used by installed KeyGen v1. In-place v2 update requires the same installed APK signer, not the new KeyGen-created certificate.

## New v2 source candidate
- Visible product branding **GPOS KEY GENERATOR**, subtitle **Permanent v2 • Offline**, secondary header **LOCAL KEY WORKSHOP • OFFLINE**.
- Compact 18sp title, page/card/section margin reductions, 44dp minimum interactive targets, slim buttons, original felt-green/gold icon and colors intact. No new activity or permission.
- One button **GENERATE TWO SECURE PASSWORDS** fills two distinct 24-character `SecureRandom` passwords into signing and backup fields and confirmations, with manual entry retained. No passwords exported/printed/stored automatically.
- Jerry recovery terminology correction: Section 4 now **RECOVER SAVED TEMPORARY KEY** / **REOPEN TEMPORARY KEY**. Section 7 **RECOVER PERMANENT KEY** / **VERIFY PERMANENT KEY** / **SAVE SECOND ENCRYPTED COPY**. Actual recovery/backup functions unchanged.
- Protected KeyCreator cryptography, SAF file save and restore, LAB04 verified offline updater, Android 9 minimum, package ID `com.gpos.keymakerlab.permanent`, approved icon and original source pins remain unmodified. Manifest versionCode planned `2` after v1 code `1`.

## Exact evidence
- `GPOS_KeyGen_PERMANENT_v2_2_Prepared_OneShot.py` SHA-256 `5f08c50f3d2f2f982436fbf647da1513003b314dd366fd54e55647106e25139b` (58,991 bytes). Source-only recipe for existing Lil Baker. Bundled 14 separately hash-pinned members; original 22 immutable source pins preserved.
- `GPOS_KeyGen_v2_2_AutoPasswords_SlimRename_SourcePatch.py` SHA-256 `93add68aa5316178dcd06d3d13be26308f48b5f4e0232ff2a553fc7569bcfefb`.
- `test_v2_2_candidate.py` local fixture/protected-flow tests **35/35 PASS**, plus Java 21 compiler and 1,000 independent 24-character generator results, and prepared one-shot `--selftest` **PASS**.
- No Android native toolchain in ChatGPT container (`aapt2`, `d8`, `zipalign`, `apksigner` absent); **native Android APK compile NOT RUN, signer verification NOT RUN, device update NOT RUN**. No remote relay, Grandma directory, signer identity or installed KeyGen changed by this assistant work.
- The older v2.1 candidate and corresponding recovery packet are historical superseded source states. Use this v2.2 packet for next integration, not both.

## Owner next sequence / gate
1. Owner can directly test real first key **in installed v1** using Section 7, then create and independently validate second encrypted backup before approving production use.
2. Build **one** native unsigned v2 using existing Lil Baker and this fully pinned source candidate, without touching v1 and without another disposable bun.
3. Sign only with existing original `~/GPOS/KeyGen_Signer_Custody/GPOSKEY1_RELEASE_v1.p12` and its own local password; compare new cert to **installed v1 APK certificate**, require higher versionCode, verify via apksigner API28. Do not confuse with newly generated `gpos-keygen` signer fingerprint above.
4. Stage only under canonical `Internal storage/GPOS/APKs/TEST/KeyGen`, then run installed v1 Settings offline updater after Owner approval. Verify real installed state, app data, generator, restore and rejection cases. **RELEASED / self-update qualification remains PURPLE HOLD.**

GPOS 🟢 source candidate/first key save; 🟡 actual Android build/update; 🟠 independent second backup; 🟣 release. DM agrees. Jerry corrected recovery-label ambiguity. Marusya preserves current version and supersessions. Bone watch candidate: distinguish temporary/permanent recovery routing; no Bone/XP.
