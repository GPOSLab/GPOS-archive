# GPOS Commercial Designer CURRENT

Date: 2026-10-07
Status: 🟠 80% VERIFIED / PHONE INSTALL HANDOFF OPEN
Mission mode: OVERALL / NEW PRODUCT

## Product identity
- App: Commercial Designer
- Package: `com.gpos.commercialdesigner`
- Version: `0.1.0` / versionCode 1
- GitHub branch: `commercial-designer-v0.1`
- Current source head: `ac7ba941c1d07631a52bd7f707f1532a172f189e` plus README-only continuation

## Architecture
Commercial Designer and UI Forge are one owner-facing Android application.

Commercial Designer owns:
- product visual direction
- palette / typography / materials
- simple direct commercial design
- project continuity
- specialist routing

Embedded UI Forge owns:
- physical screen preview
- semantic regions
- uniform contain transform
- safe-area checks
- 48-unit touch policy
- route completeness
- interactive collision gate
- deterministic device-profile qualification

Other specialist sockets remain separate:
- Icon Maker / Blue Dragon: reserved, not wired yet
- Ad Forge: reserved, not wired yet
- CHA: optional; not required for direct screen lane

## UI
Tabs:
`CREATE | FORGE | PROJECTS | MORE`

## v0.1 qualification specimen
`Retro Workshop Timer`

Prompt:
`Retro Workshop Timer. Professional compact instrument panel. Dark metal, amber digital display, quick presets, and three large controls: Start, Lap, Reset.`

Purpose: prove Commercial Designer + UI Forge can create/qualify a coherent commercial interface unrelated to Media Player and without CHA.

Bench geometry qualification:
- S20 FE logical 360x800: GREEN
- Compact 390x844: GREEN
- Large 412x915: GREEN
- routes: 3/3 on every profile
- touch: 3/3 on every profile
- safe regions: 9/9 on every profile
- collisions: 0

## Build proof
Cloud CI: GREEN

Phone APK Builder: GREEN
- APK: `/data/data/com.termux/files/home/GPOS/APKs/CommercialDesignerV01Factory2/GPOS-Commercial-Designer-v0.1.apk`
- size: 33177 bytes
- SHA-256: `d72de9afffe420a9cdc70a30291472ff8d6a8ad8d41a05458bdc7ea93ae11872`
- package: `com.gpos.commercialdesigner`
- target SDK: 35
- APK signature verification: v2 GREEN, v3 GREEN, one signer
- builder: `REUSE_DEBUG_KEY_OK`

## Upgrade contract
v0.1 keeps stable package/signing identity so future builds can update it in place.
In-app self-install handoff is deliberately deferred; `CHECK UPGRADE STATUS` remains available.

## Current blocker
Current Relay v85 returns `UNSUPPORTED_ACTION` for `INSTALL_APK`.
Current Supervisor v5 returns `UNSUPPORTED_SUPERVISOR_ACTION` for `INSTALL_APK`.
Older relay/supervisor lines previously qualified this handoff, but do not downgrade live infrastructure blindly.

## Next exact gate
1. Restore or expose a currently-qualified Android installer handoff without regressing infrastructure.
2. Install v0.1.
3. Open FORGE.
4. Run Retro Workshop Timer specimen.
5. Verify visual layout and runtime qualification report on the real S20 FE.
6. If GREEN, freeze v0.1 baseline.

## Rule
Do not reopen CHA as a dependency for this release.
