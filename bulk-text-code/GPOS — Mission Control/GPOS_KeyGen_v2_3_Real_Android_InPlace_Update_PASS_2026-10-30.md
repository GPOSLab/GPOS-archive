# GPOS Key Generator v2.3 — Real Android in-place update milestone

**Date:** 2026-10-30, local Toronto/Markham evening, screenshot 19:36.
**Workstream:** Existing KeyGen / GPOS Lil Baker / existing offline updater.
**Status:** 🟢 Real in-place v1→v2 update observed and improved UI launched; 🟡 post-update functional/security regression incomplete; 🟣 production release and independent backup reliance HOLD.

## Owner-observed real device evidence

1. **Before:** Samsung Galaxy S8 Android 9 displayed original installed `GPOS KEY MAKER`, version 1.0 / Permanent v1, Settings button `INSTALL UPDATE FROM APK`, and `DONKEY DATA CHECK: MISSING`. Screenshot supplied October 30 at 19:18 local.
2. **Pre-installation:** Owner selected prebuilt signed TEST file `Internal storage/GPOS/APKs/TEST/KeyGen/GPOS_Key_Generator_v2.3_TEST_SIGNED.apk`; the actual v1 updater displayed `INSTALL VERIFIED UPDATE` and a confirmation dialog stating versionCode 2 had same package and signing certificate. Screenshot at 19:32 local.
3. **After:** Owner screenshot `Screenshot_20261030-193619.jpg` at 19:36 shows `GPOS KEY GENERATOR`, `Permanent v2 • Offline`, `LOCAL KEY WORKSHOP • OFFLINE`, `CREATE KEY` and `RECOVER KEY` tabs, permanent key selected, password / backup fields and `GENERATE TWO SECURE PASSWORDS`. This is real phone UI evidence of upgraded app launch, not merely source-level QA. In-place update supported by ordered screenshots and earlier updater acceptance; no separate app installation evidenced.
4. Prior phone finish evidence: `GPOS_V2_TEST_BUN=SIGNED_AND_STAGED`, `GPOS_V2_FINISH_EXIT=0`, `V1_V2_APK_CERT_SHA256=348479c5ba76cf3da522433c157fc4a02317b7461a57ccd5d73888185183ecc7`, signed TEST APK SHA256 `6173a5c1efd6234ca0e9457a42f525131dd90ff6a20a2ef9b001e121c2a8e5c9`. Original KeyGen v1 / signer custody were protected during build and staging.

## Truth boundary — not yet proved

- Visual presence of `GENERATE TWO SECURE PASSWORDS` does **not** demonstrate its action actually generates two distinct 24-character passwords.
- Presence of `RECOVER KEY` does **not** demonstrate that the Owner's originally created permanent key can be restored after update. Must test using existing encrypted backup without sharing secrets.
- The in-place install and app launch are observed, but full app-data preservation, recovery, negative tests, backup integrity, original settings and Android signer state post-install have not been independently retested.
- Independent secondary encrypted backups to USB and Dropbox were previously planned; no transfer or independent restore is proven.
- Earlier `DONKEY DATA CHECK: MISSING` on v1 Settings remains an unresolved label/feature issue until checked on v2.
- Production release, general deployment and future Central Update Manager remain separately gated. Owner prefers central update experience as a future design direction, NOT a new authorized build.

## Next narrow acceptance / usability sequence

1. Observe v2 Create/Recover screens and status surfaces; collect exact UI polish notes without source edits yet.
2. Run harmless password-generator and manual-entry field test without generating or overwriting any permanent key.
3. Verify recovery of existing first `gpos-keygen` permanent key using protected existing encrypted backup / independent recovery controls; no secrets in chat or cloud. Preserve backup unchanged.
4. Inspect v2 Settings/Donkey indicator and same-app update entrypoint.
5. If appropriate, review existing installer and update logs / display for evidence; do not run further unneeded signing or reinstall operations.
6. Only after real QA and separate Owner approval may TEST be considered for RELEASED.

## GPOS specialists / opinions

**GPOS:** 🟢 Real on-device update + launch succeeded. 🟡 Functional tests/UI finishing outstanding. 🟣 Release HOLD.

**DM:** Agree. Do not elevate successful install into proof of recovered permanent signing identity; preserve first key and backups. A working update path is now a reusable baseline for a future central manager.

**Jerry:** Distinguish APK installation as an in-place update from creating a separate application; reduce UI friction and unneeded Terminal/ZIP steps. Note visible version name `Permanent v2` vs build/recipe label `v2.3`.

**Marusya:** This supersedes prior `install not started` status (e.g., signed-and-staged receipt) only for observed real installation and launch, not for backups, functionality or release. Keep v1 provenance and signed TEST receipt intact.

**Dobby / Gertruda / Bone Smuggler:** Candidate reusable finding — current Lil Baker + authenticated signed TEST shelf + existing same-package/same-signer updater can complete an Android 9 in-place update, with Owner-held Android confirmation. Dedupe/appraise later; no claimed Bone ID or XP.
