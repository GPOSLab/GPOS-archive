# GPOS — Key Maker LAB04: Android 9 structural APK admission

**Local field date:** 2026-10-25 (Toronto)  
**Authority:** Owner-presented Samsung Galaxy S8 / Android 9 Termux screenshots, read-only review of compiled APK values.  
**Scope:** Evidence receipt only. Not an installation, key creation, production signer approval, release, or automatic supersession of any protected original.  
**Status:** 🟢 compiled disposable APK exists and core structural compatibility checks PASS; 🟡 on-device runtime not tested; 🟣 installation, real permanent key/custody, update lineage and release still OWNER HOLD.

## Existing APK — do not modify or overwrite

- Device path: `/data/data/com.termux/files/home/GPOS/LilBaker_KeyGen/runs/LAB04_20261025_214136/GPOS_KeyGen_LAB04_Permanent_DEBUG_NOT_FOR_INSTALL.apk`
- Reported APK SHA-256 (Owner's Termux output): `9a4452edaa538f74cabd1b46a6df2b4c6480c5afc9ab413266516e13623c6515`. Reported only; the APK bytes themselves were not independently retrieved into this workspace.
- Package ID: `com.gpos.keymakerlab.permtrial`; `versionCode=4`; `versionName=0.4-permanent-lab`. This is separate from the installed BETA app; do not equate it to an in-place upgrade.
- AndroidManifest.xml binary inspection using `aapt2 dump xmltree` confirmed `minSdkVersion=28`, `targetSdkVersion=35` (Owner screenshot 23:38).
- Android permissions from `aapt2 dump permissions`: `android.permission.REQUEST_INSTALL_PACKAGES` only. No INTERNET / broad external storage permission listed (Owner screenshot 23:38).
- `apksigner verify --min-sdk-version 28 --max-sdk-version 28 --verbose` returned success and `ANDROID9_SIGNATURE_PASS`; APK Signature Scheme v3 `true`, v2 `false`, one signer (Owner screenshots 22:52 and 22:58).
- The prior builder status `WRONG_MIN_SDK_REJECTED` was a false-negative guard: source compared `sdkVersion:'28'`, while binary manifest explicitly reports `minSdkVersion=28`. The prior v2-only signature guard is also too restrictive for an Android 9-valid v3 signature. Neither rejection is evidence of an app runtime failure.
- The previous run successfully reached APK signing, `apksigner verify`, and `aapt2 dump badging`, thus real native assembly occurred. Builder's JSON receipt remains HOLD; this supplemental structural qualification does not rewrite that machine receipt.

## Boundaries

- Owner's original GPOS Key Maker visual style and original icon were preserved in the LAB04 build route. Experimental E/F art not installed.
- Reused existing Lil Baker / S8 / Termux; no GitHub Actions, new ZIP delivery, production keystore or cloud private key.
- The APK name includes `DEBUG_NOT_FOR_INSTALL`; it is a disposable one-off signed LAB specimen. Do not silently install or promote it as an approved release. A fresh signing key cannot update an app installed under a different signer; self-upgrade continuity needs its own protected same-signer lineage.
- **Not proven:** successful app launch, accurate rendering of the original UI, active permanent-key controls on device, actual secure PKCS12 key creation and recovery, two independent key backups, functional UPDATE button, Android Installer confirmation, app data preservation, production key custody, real Key Maker same-signer update.

## Next smallest viable action

1. Preserve this exact APK unchanged, with this hash and the 3 field screenshots.
2. Perform an Owner-authorized supervised isolated LAB installation only after reconciling the `NOT_FOR_INSTALL` builder policy / test-artifact hold; do not replace the existing BETA or main Key Maker.
3. Execute minimal Android 9 smoke test: opens, original navy-gold UI, correct isolated package, permanent controls accessible, UPDATE button no unsafe install. The permanent **production** signing key remains HOLD until storage/backup/custody rehearsal and separate Owner authorization.
4. Independently amend Bakery's **validation logic** (parse manifest SDK, permit Android 9-valid v3) for *future* builds without modifying the existing signed APK. No automatic retest loop.

## Evidence source filenames

- `Screenshot_20261025-225219_Termux.jpg` (APK package, v3 signature and device SHA-256)
- `Screenshot_20261025-225850_Termux.jpg` (`ANDROID9_SIGNATURE_PASS` and 1 signer)
- `Screenshot_20261025-233836_Termux.jpg` (compiled manifest SDK 28/35 and exact permissions)

## GPOS crew evidence / responsibility

- **Chef / Jenny:** original bakery pipeline recovered; no claim of independently autonomous characters.
- **Donkey:** Owner field inspections on real Galaxy S8, positive structural checks; the previously rejected guard is now diagnosed as a misleading acceptance parser.
- **Farnsworth:** compare manifest and signature requirements against actual platform acceptance before advancing.
- **Jerry:** original UI continuity must be checked on device.
- **Marusya:** preserve artifact identity, receipt, failure and supersession relationship.
- **Spike / Owner:** release and signer gates remain closed.

## BONE WATCH / MINING FINDINGS

**Candidate only:** Guard parsers should inspect Android manifest attributes and OS-specific verified signature schemes rather than require narrow strings (`sdkVersion:'28'` or v2 `true`). No Bone ID or XP minted or presumed.
