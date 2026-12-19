# GPOS KeyGen v2.3 — Installed v1 Settings / updater check checkpoint

**Date:** 2026-10-30, approximately 19:18 Toronto local time.
**Existing workstream/home:** GPOS / KeyGen / Candidates / 2026-10-30. Supplemental field observation; does not supersede the signed TEST receipt or authorize installation/release.
**Evidence:** Owner screenshot `Screenshot_20261030-191826.jpg` from Samsung Galaxy S8 Android 9.

## New owner-observed real-device state
- GPOS KEY MAKER original installed app visibly running; UI identifies `GPOS Key Generator • Permanent v1` and Settings `Version 1.0 • permanent-key workshop`.
- Settings button `INSTALL UPDATE FROM APK` visibly available.
- Settings also displays `DONKEY DATA CHECK: MISSING`. The precise underlying check is not established from the screenshot. Do not interpret as missing private key, lost backups, or permission to ignore the status.
- Previous Termux `pm path com.gpos.keymakerlab.permanent` returned `cmd: Failure calling service package: Failed transaction (2147483646)`; installed APK signature remains unverified independently by shell.
- Earlier Grandma real-device signer stage PASS: `GPOS_V2_TEST_BUN=SIGNED_AND_STAGED`, `GPOS_V2_FINISH_EXIT=0`, matching archived v1/v2 APK certificate SHA-256 `348479c5ba76cf3da522433c157fc4a02317b7461a57ccd5d73888185183ecc7`; TEST APK SHA-256 `6173a5c1efd6234ca0e9457a42f525131dd90ff6a20a2ef9b001e121c2a8e5c9`.

## Scoped next action — check without install
- Owner can tap existing `INSTALL UPDATE FROM APK` to open SAF picker, then select `Internal storage/GPOS/APKs/TEST/KeyGen/GPOS_Key_Generator_v2.3_TEST_SIGNED.apk` for the existing app's in-app validation.
- Recovered `Lab04OfflineUpdater.java` design verifies archive against installed package, version and signatures; on successful inspection changes button to `INSTALL VERIFIED UPDATE`, requiring a subsequent separate Owner interaction to request Android install. Device behaviour not yet witnessed; do not claim PASS in advance.
- Stop at verification result and request screenshot. Do not press second INSTALL button, approve Android installer, uninstall v1, rotate key, access/export secrets, or promote RELEASED.
- If picker cannot find APK or verification refuses, preserve error; no repeated builds.

**GPOS:** 🟢 v1 running and updater UI visible, 🟡 actual in-app verification pending, 🟣 install/release HOLD.
**DM:** Agrees; investigate Donkey Data Check label separately without assuming credential loss.
**Jerry:** Differentiate selecting an APK to inspect from approving its installation. 
**Marusya:** preserve separate signer, product-key and backup identity boundaries.
**Bone watch:** candidate finding about shell package-service unavailability and using the existing in-app same-signer validator; no Bone/XP awarded.
