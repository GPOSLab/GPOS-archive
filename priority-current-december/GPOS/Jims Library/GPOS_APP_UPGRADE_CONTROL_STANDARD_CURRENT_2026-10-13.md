# GPOS — APP UPGRADE CONTROL STANDARD (OWNER APPROVED)
**Date:** 2026-10-13  
**Owner request:** "create .exe with upgrade button implemented. and make it as a rule for all future exe and apk"  
**Scope:** Future GPOS Windows graphical EXE applications and installable Android APK applications; apply in their existing Production Cycle and release acceptance. No duplicate factory / new numbered tool.  
**Status:** Owner-approved requirement; implemented first as offline review/staging in Watchtower v0.4.1; other products remain NOT IMPLEMENTED unless separately built and qualified.

## Nonnegotiable GUI requirement
Each future GPOS graphical Windows executable and user-facing Android APK must include a clearly labeled, discoverable **UPGRADE / CHECK FOR UPDATES** control (or approved equivalent in Settings/About). It must be functional for the application's actual qualified delivery channel, not decorative. If an app is deliberately headless, its controlling GPOS console must expose the equivalent version/upgrade action; do not add an unsafe GUI to a service merely to satisfy a label.

## Common behaviour contract
1. Show **current product identity and current installed version**.
2. Check a candidate's **target product/package identity, supported platform/architecture, newer semantic/versionCode ordering and compatibility**.
3. Require a **trusted release origin** and independent **publisher signature or independently authenticated expected checksum** before the install stage; self-declared ZIP SHA-256 alone proves only internal consistency, **not who supplied it**.
4. Present clear **version, source, release notes, size, permissions/dependencies, rollback availability** to the Owner, and request explicit approval before an actual upgrade.
5. Preserve protected source, current executable/APK, last-known-good and relevant app data. No silent overwrites, broad file deletion, policy bypass, administrator rights or network/server subscription by default.
6. Stage untrusted/unproven candidates separately, non-overwriting. **Stage/verify is NOT install**. No automatic execution of newly received bytes.
7. Perform upgrade only through the **qualified, platform-specific installer** with rollback plan and post-install tests. Fail closed and keep LKG usable on failure.
8. Emit a versioned upgrade receipt: current/candidate versions, identity, source, hashes, checks, authority, stages, tests, outcome (STAGED/HOLD/INSTALLED VERIFIED), rollback.
9. If no trusted update distribution exists yet, the Upgrade button must truthfully provide **local review / documented handoff** or an explicit **NOT AVAILABLE** state, not invent a network updater. All candidates need their own qualification.
10. No auto-update, recurring payment, mandatory signup, remote network service or third-party upload without an Owner-approved change to that exact product.

## Windows application path
Prefer an explicit local `.zip`/installer choice at first. Native UI must not replace the running EXE in place; stage under the approved GPOS Test/Executable shelves. Validate Win64 PE identity for native candidates and independent authenticated publisher proof before executing/installing. Installer must preserve LKG and be regression tested. Do not run PowerShell execution-policy bypass as a workaround.

## Android application path
App shows an Update/Upgrade action; use OS-approved package/document picker and package-installer flow. Verify same applicationId/package, signing certificate, compatible versionCode, required permissions, and approved release source before requesting the normal Android installation UI. Android may require system consent; no silent install or unauthorized broad storage access. If Google Play is the authorized distribution channel, use its permitted update workflow rather than replacing it with an unreviewed installer.

## Fairies/Workers and Reuse
Qualified Delivery/Evidence/Archive Fairies may participate through existing qualified workers. Do NOT treat Fairy identities as proof that a capability ran; use FIRED/HOLD receipts. Reuse common **release-manifest + version comparison + artifact verification + rollback receipt** contracts, with separate Windows/Android adapters. The Watchtower v0.4.1 `internal/upgradekit` is a **candidate reusable adapter**, not a released universal updater or proof of Android support.

## Release acceptance gate for EVERY future GUI EXE/APK
- Upgrade control visible and operable; exact current version shown.
- Good update/candidate path exercised in platform test; tampered/wrong-app/old-version candidates rejected.
- User cancel preserves the running version; upgrade/install/rollback tested on target platform.
- No silent network, policy weakening or uncontrolled overwrite; manifests and receipts readable.
- If upgrade capability is pending due to an unavailable trusted distribution path, record explicit **UPGRADE HOLD**. Do not claim complete update functionality.

## Current first implementation
Watchtower v0.4.1: UPGRADE button prompts for a local strict two-member `gpos-update-v1`-schema ZIP (manifest schema value `gpos-upgrade-v1`) containing `gpos-update.json` and `WATCHTOWER.exe`. Validation checks product ID, target windows-amd64, version higher than 0.4.1, PE32+ AMD64 header, SHA-256 consistency, member limits and size. With Owner approval, stages an unchanged copy within `C:\GPOS\Tests\Watchtower Observer\UpgradeReview\`, O_EXCL/no overwrite. **No cryptographically trusted publisher source exists in this first slice; NO install or execution.** Owner must compare package digest to independently approved release receipt and use a separately authorized install road.

**Governing relationship:** This is an additive Owner-approved operational standard for the existing GPOS Production Cycle; it does not replace CURRENT, release authority, device-specific storage standards or security boundaries. Future chats must retrieve and apply it when packaging new GPOS EXEs/APKs. Library documentation alone does not automatically enforce future execution; QA and Mission Control must check it.
