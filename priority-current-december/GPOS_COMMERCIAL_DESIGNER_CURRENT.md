# GPOS COMMERCIAL DESIGNER — CURRENT

**Date:** 2026-10-07
**State:** 🟢 ACTIVE BUILD / STANDALONE ANDROID PRODUCT
**Mission mode:** OVERALL / NEW PRODUCT

## Product identity
- Name: Commercial Designer
- Android package: `com.gpos.commercialdesigner`
- Version: `0.1.0` / versionCode `1`
- GitHub repository: `GPOSLab/GPOS-Reminder-Dispatch`
- Branch: `commercial-designer-v0.1`
- App source root: `commercial-designer/`

## Purpose
Standalone GPOS commercial-design workshop for professional application/product visual direction. It must remain useful when CHA is unavailable.

## v0.1 direct lane
Commercial Designer can directly create bounded style direction for:
- full style packs
- screen direction
- panel/card direction
- banners
- icon direction
- palettes, typography, materials, component language
- locally saved design briefs

## Specialist sockets
Truthful v0.1 state:
- Direct Designer: ACTIVE in source
- UI Forge: socket reserved / not yet physically connected
- Icon Maker / Blue Dragon: socket reserved / not yet physically connected
- Ad Forge: socket reserved / not yet physically connected
- CHA: optional; v0.1 direct lane does not depend on CHA

## Upgrade architecture
Consumes the proven shared GPOS Android updater source from `gpos-android-shared/updater`.
In-app `CHECK FOR UPDATE` is wired for `com.gpos.commercialdesigner` and expects the stable GPOS signer. Release-manifest publication is pending the first persistent-signed APK.

## Cloud proof
Canonical compatibility commit: `8ae63d86e2775cb89b0c0f0f958a5d022174dc4a`
GitHub Actions run: `37677613501`
Result: GREEN / build successful
Canonical cloud debug APK SHA-256:
`c5695f99820bc83546461a6a370abb3a551571516e60f0563bf4bd5544dfbe9d`

Old-phone compatibility rule applied before phone staging: spinner adapter is a normal top-level class rather than an anonymous compiler-generated class.

## GPOS registration
Subsystem key: `commercial_designer`
Package: `com.gpos.commercialdesigner`
Mission key: `commercial-designer-v01`

## First qualification mission
Media Player — Retro Console design package.

## Current next action
Use the already-qualified Grandma/APK Builder road to create the first persistent GPOS-signed v0.1 APK, then install/runtime-test the app on the Samsung S20 FE. After runtime proof, publish its update manifest and run the Media Player Retro Console qualification.

## Current blocker / queue hygiene
At the latest check, Grandma had 30 commands in `claimed` state. Do not queue-jump other active work. Phone staging waits for the qualified relay/build road to become available.

## Release rule
Commercial Designer v0.1 is not runtime GREEN until the persistent-signed APK is installed and the direct-design workflow is proven on the real phone.

## 🦴 BONE WATCH
A capability intended to evolve independently needs a durable executable surface: package identity, source branch, version, updater, runtime proof and CURRENT state—not only a conversational department.
