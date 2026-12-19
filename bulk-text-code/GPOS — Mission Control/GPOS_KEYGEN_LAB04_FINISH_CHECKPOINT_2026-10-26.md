# GPOS — Key Generator LAB04: Finish checkpoint and acceptance QA repair candidate
**Date:** 2026-10-26, Toronto. **Source lineage:** Existing GPOS Production Factory / Lil Baker / Donkey Laboratory.  
**Status:** 🟢 SOURCE-ONLY QA CORRECTION PROVEN IN ISOLATION; 🟡 DEVICE RUNTIME / DURABLE SIGNER OPEN; 🟣 INSTALL / PERMANENT KEY CUSTODY / RELEASE OWNER HOLD.

## Plain-language result
KeyGen is not starting from scratch. A real native Android 9 LAB04 debug APK was compiled on Grandma on October 25. Owner-reported SHA-256 is `9a4452edaa538f74cabd1b46a6df2b4c6480c5afc9ab413266516e13623c6515`, package ID `com.gpos.keymakerlab.permtrial`, versionCode 4, minSdk 28, targetSdk 35; API28 `apksigner verify` PASS v3-only. **Its bytes were not fetched or installed in this mission**, and its original machine receipt remains HOLD. It is named `DEBUG_NOT_FOR_INSTALL` for a reason.

## Existing feature integration — actual source
The original packet `GPOS_KeyGen_LAB04_Original_UI_Permanent_Update_Bakery_2026-10-25.zip` contains `lab04_patch.py`, adding a **debug-only** permanent-key UI and using the original RSA-3072/PKCS12/GPOSKEY1 encrypted backup and two-copy flow, plus `Lab04OfflineUpdater.java` and `Lab04UpdatePolicy.java` with same-package, same-certificate and newer-version checks. The updater stages only a privately hashed selected APK via Android PackageInstaller and still requires system confirmation. Historic local RSA/disposable disk QA 17/17 and update policy 10/10 were previously recorded, but actual Android 9 permanent-key save/reopen or update UI have NOT been tested. The test APK's throwaway signer is **NOT** the Owner permanent signer and cannot establish future same-signer upgrades.

## Work performed in this continuation — exact narrow repair
Recovered original source packet into disposable container working copy. Original frozen `build_keygen_lab04.py` SHA-256 `5134029416d3de810d14882d48291633773e17a11c9c3c379ba8ae9539c01ab8` (historical archived builder, not proven to be present phone builder).

Created derived builder-copy SHA-256 `0b2cf81220005d3d47436c98f519b854c6a00facc8882e8315d46cf9d3c6d241` and unified patch `KEYGEN_LAB04_Android9_acceptance_SOURCE_ONLY.patch` for reviewer recovery. ONLY changes in candidate:
- `apksigner verify` constrained to `--min-sdk-version 28 --max-sdk-version 28` and command success remains mandatory.
- Accept API28 valid **v2 OR v3** signatures, require one identifiable signer, HOLD on missing/invalid signature.
- Parse actual `aapt2 dump xmltree ... AndroidManifest.xml` minSdk 28 and targetSdk 35 (typed numeric/decimal), rather than one fragile `sdkVersion:'28'` badging substring. Reject absent, duplicate, malformed and mismatched SDK fields.
- Original app package ID, original icon, 22 source-pins and Owner HOLDs are untouched. `zipalign` remains historical `-f 4` here; its separate compatibility fix was already diagnosed and this candidate MUST NOT replace that newer device-side fix.

**Fresh disposable regression:** test suite `test_derived_acceptance.py` final **18/18 PASS** on synthetic transcripts derived from known Android tool formats, including Android9 v3-only PASS, v2 PASS, v1-only/multi-signer/missing signer HOLD, SDK mismatches and package exact-anchor continuity. Original archive and original extracted builder hash unchanged. **No official `aapt2`, `apksigner` or Android SDK tools exist in this container**; tests are NOT fresh native APK/API28 phone qualification. The actual latest local phone builder/receipt were not fetched and MUST be compared before any candidate integration.

## Protect the future update route
First Owner durable signer is intended for **KeyGen itself**, not automatically every installed GPOS app. Android update continuity requires same package ID, same signing certificate or valid signing lineage, and acceptable newer versionCode; ordinary sideload updates require Android approval. A one-off debug signer cannot update an existing differently signed BETA. The minimum safe progression is:

1. **Owner-authorized isolated LAB04 test installation** only after reconciling the `NOT_FOR_INSTALL` gate; preserve installed KeyGen BETA and original version. Confirm original UI, permanent controls and UPDATE button with no secret created in QA.
2. **Owner-controlled on-device durable signing-key rehearsal** after custody approval: encrypted backup A + distinct independent backup B, readback/recovery/fingerprint equality, guarded no-secret logs. No keys/passwords ever exported into ChatGPT, GitHub, logs or project archive.
3. **Two versions signed by the same durable key:** initial isolated test package installed only with approval; higher-version test APK signed with **same cert**; verify Android accepts Owner-confirmed upgrade and preserves data. No re-sign of existing differently signed installs, no silent uninstall.
4. Only then qualify per-app signer/package inventories and supported installer workflow for Micrathene, Media Player and other GPOS applications. KeyGen supplies custody/signing ability; it does not independently implement automatic updates across other apps.

## Current exact blocker and next useful action
- The actual signed debug APK **already exists according to Owner screenshots**; do NOT bake it again solely to satisfy a false textual guard.
- Need reconciled Owner permission and `NOT_FOR_INSTALL` policy for a **separate test-package, supervised LAB04 smoke test**, before enabling permanent key generation. No implicit owner authorization for signing, installation or production release was exercised in this checkpoint.
- Actual device-side builder may be patched beyond archived v6. Apply only a source-diff under exact current-device hash check if a *future build* needs repaired receipts. Never deploy historical v6 bytes over newer phone builder.
- Source original Git commit `d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3` and installed BETA remain protected.

## BONE WATCH / MINING FINDINGS
Candidate: Android API28 validation should check the actual binary manifest and API-appropriate verified signature, not one tool-output substring. Existing source/receipt evidence already established this issue; 18 bounded synthetic tests support the proposed correction, but no new approved Bone/XP or production gate added.

**Marusya:** Additive checkpoint in original GPOS Donkey Laboratory / KeyGen lane; does not overwrite canonical CURRENT, signatures or release receipts. No native APK compiled, no device run, no key created, no installed-app change in this turn.
