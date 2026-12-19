# GPOS Universal Updater — Android 9 Session API LAB flight test

**Status:** Qualified for controlled OWNER phone flight test; *not* for production-wide rollout.

## Original Owner defect
Screenshot from Galaxy Android 9: `UPDATE BLOCKED — Missing or unsupported APK signer set` on original `com.gpos.updaterlab` v0.1. Original app unchanged.

## Repairs
1. Android 9 signer compatibility with strict legacy `GET_SIGNATURES` fallback. Reject absent/multi-signer/mismatched certs.
2. Use `.apk` archive staging to support Android package archive introspection.
3. Resolve client/server release family channel mismatch.
4. Replace legacy self-hosted `ACTION_VIEW` content-provider installation with native `PackageInstaller.Session` staging and Android user-approval callback.
5. Preserve HTTPS release allowlist, SHA-256 and byte length, package ID and version, signer continuity and manifest certificate fingerprint verification.
6. Keep original updater and Material Factory untouched via isolated LAB Android ID `com.gpos.updaterfixlab`.

## Verification evidence
- Private build branch: `GPOSLab/GPOS-Reminder-Dispatch / gpos-universal-updater-android9-fix-lab`.
- **Native signed pair CI:** run `38832479629` — SUCCESS.
- **Independent HTTPS release probe:** run `38832819759` — SUCCESS. Correct 18,572-byte v0.2 APK, exact SHA-256, manifest match, invalid token rejected.
- **Actual Android 9 API28 emulator:** run `38832874612` — SUCCESS. Installed v0.1, tapped CHECK FOR UPDATE, INSTALL UPDATE, Verify and install, Android Install; package manager moved from `versionCode=1` to **`versionCode=2`**. Logged marker `ANDROID9_UPDATER_FULL_IN_PLACE_TEST_PASS`.
- **Package:** `com.gpos.updaterfixlab`, versionCodes 1 -> 2; Android APK Signature Scheme v2 verified.
- **Signer certificate SHA-256** (same for both versions): `f530db97cf220609a1d833ca0d5c955ca6bbacdc26d0f97c3800614978042587`.
- **v0.1 APK:** 18,572 bytes; SHA-256 `4e62555b52f258e6c3b01e524791b7c41e83687ee023d050950fc023b3b5175f`.
- **v0.2 APK:** 18,572 bytes; SHA-256 `e7bb3ba1795fe70227fb05e118f99db0d248b073896aae44a987efddf105fdcb`.
- Emulator took approximately 58 seconds from tapping Android Install until versionCode 2 was reported; allow the device a minute or more to finish.

## Owner test
Install only the **v0.1 Session LAB** APK once. It coexists with the original GPOS Updater LAB. In new `GPOS Updater A9 LAB`, tap CHECK FOR UPDATE, INSTALL UPDATE, confirm verification, then Android INSTALL and wait for completion. Relaunch and verify v0.2. Take screenshot if blocked.

## Restricted LAB scope
- The release endpoint expires **2026-10-22 23:59 UTC**.
- Signing certificate is ephemeral for this LAB pair; **not** a permanent signer for ongoing product updates. A durable secure signing/release lane is required before commercial integration.
- Unknown-source installation authorization and Android confirmation remain under Owner control. No automatic or silent installation, no cross-product update, no subscription or new paid infrastructure.
- Owner physical phone acceptance: **PENDING**. Samsung-specific OEM behavior still requires verification.
