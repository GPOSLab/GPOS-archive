# GPOS Ad Forge V0.6 — Layout Discipline Checkpoint

Status: 🟢 BUILT / RUNTIME-PROVEN / APK-PROVEN / INSTALL UPDATE NOT YET AUTHORIZED

## Why V0.6 exists
Rubber Duck three-direction testing exposed a real layout defect: styles differed, but geometry could still be uneven. V0.6 makes precision a gate rather than a manual afterthought.

## UI Forge organ reused
- source-coordinate geometry independent of displayed scale
- containment discipline
- alignment/rail reasoning
- deterministic geometry repair

## New Ad Forge organ
Layout Discipline:
- safe-margin checks
- bounds checks
- text-fit checks
- text-text collision checks
- near-alignment drift checks
- vertical spacing rhythm checks
- CTA rail checks
- optical balance warning
- candidate score/grade before selection
- RED candidate selection block
- RED preview block
- Auto-neaten repair
- intentional asymmetry remains allowed

## Runtime proof
Rubber Duck acceptance: 15/15 PASS, zero browser errors.
Generated candidate scores: 94 / 100 / 94.
Deliberate Headline/Body collision turned the layout RED and blocked Preview.
Auto-neaten repaired the same specimen back to GREEN.
390px mobile viewport: no horizontal overflow.

## Android source proof
17/17 source-file hashes match the preserved local V0.6 package exactly after bounded transport repair.

## APK proof
- App: Ad Forge
- Version: 0.6-alpha
- Package: com.beerlicity.adforge
- APK: GPOS/APKs/AdForge/Ad-Forge-v0.6-alpha.apk
- Size: 50,508 bytes
- SHA-256: 74F5CD29D2681B31308E4A66E1540EA51349DB5E3B1EF568068341F50C4538E7
- Factory: GPOS_APK_FACTORY_OK
- Signature verification: v1=true, v2=true, v3=true
- Independent hash readback: MATCH

## Owner gate
V0.5 remains the installed current app until Owner explicitly approves V0.6 update/install.
