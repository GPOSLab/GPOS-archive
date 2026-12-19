# GPOS Ad Forge v0.8 — Current APK Reconciliation Checkpoint

Status: 🟢 APK-PROVEN / 🟡 DEVICE INSTALL-RUNTIME NOT AUTHORIZED / 🟡 LEGACY INDEX SOURCE HYGIENE
Date: 2026-09-30 America/Toronto
Authority: continuity/currentness checkpoint; does not expand Owner install authority.

## Why this checkpoint exists
The Library v0.7 checkpoint was stale relative to live Grandma/Termux evidence. Live relay history and current source show Ad Forge had already advanced through v0.7 and v0.8 APK builds. This checkpoint reconciles the actual current package state instead of rebuilding an older generation.

## Current live source target
Project: `~/GPOS/Projects/AdForge`
Package: `com.beerlicity.adforge`
Manifest versionCode: `6`
Manifest versionName: `0.8-alpha`
Minimum SDK: `23`
Target SDK: `35`
APK config target: `Ad-Forge-v0.8-alpha.apk`

MainActivity runtime path:
- WebView wrapper remains `src/com/beerlicity/adforge/MainActivity.java`.
- MainActivity reconstructs the editor from `assets/editor.gz.part1` through `assets/editor.gz.part11` using GZIP and loads it with `loadDataWithBaseURL`.
- Therefore `assets/index.html` is not the Android runtime editor source for the current wrapper.

## Existing v0.8 build proof recovered
Historical live build receipt:
- `GPOS_APK_FACTORY_OK`
- package `com.beerlicity.adforge`
- signing mode: debug
- v1 signature: true
- v2 signature: true
- v3 signature: true
- APK size: 66,964 bytes
- APK: `~/GPOS/APKs/AdForge/Ad-Forge-v0.8-alpha.apk`
- build SHA-256: `07a918a213013d94714617f9f7a959d9451156a44a0b898671224172590663b7`
- Gradle build: SUCCESSFUL

## Independent current artifact readback
A fresh bounded `GPOS_HASH` readback on the existing v0.8 APK returned:
`07a918a213013d94714617f9f7a959d9451156a44a0b898671224172590663b7`

Result: exact MATCH to the v0.8 build receipt. Because the current APK bytes are identical to the previously signature-verified build artifact, the v0.8 APK package proof remains valid without an unnecessary rebuild.

## v0.7 reconciliation
An earlier live build receipt also proves `Ad-Forge-v0.7-alpha.apk` was built successfully with v1/v2/v3 verification and SHA-256 `b072e8522e3d4351a07596d7f857c1391238362487907e918188f21cbd642664`.
Therefore the Library checkpoint that described v0.7 APK proof as pending is superseded for package state by this newer live evidence.

## Legacy index.html defect
Current `Projects/AdForge/assets/index.html` contains a 155-byte stray file-reference error sentence rather than Ad Forge HTML.
Relay history shows that exact 155-byte payload was written on 2026-09-30 UTC by a prior `GPOS_WRITE` operation.

Boundary:
- 🟢 This does NOT affect current Android runtime because MainActivity does not load `index.html`.
- 🟡 Keep as source-hygiene debt / legacy artifact until the exact intended current canonical content is established.
- Do not overwrite it from an older v0.7 specimen merely to make it look clean.

## Current verdict
- v0.8 source version identity: 🟢 verified.
- v0.8 APK build: 🟢 proven.
- v0.8 APK independent hash readback: 🟢 MATCH.
- v0.8 signature state: 🟢 v1/v2/v3 proven for the exact same APK bytes.
- Rebuild required: NO.
- Installation/update authorized: NO.
- Device runtime proof for v0.8: not claimed.
- Legacy `index.html`: 🟡 isolated source-hygiene defect, non-runtime.

## Owner gate / next exact route
STOP before install.
The next consequential step is v0.8 device update/install and runtime smoke proof. It remains behind the global GPOS Owner hard gate requiring an explicit request for this exact installation plus explicit safe/approved authorization.
