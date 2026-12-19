# GPOS Calculator v1.2 — CDU Edition | Marusya source checkpoint
**Date:** 2026-11-19 America/Toronto
**Parent:** Existing GPOS Mission Control → Production Department → Calculator S9 native unsigned TEST pilot. **Action:** isolated visual/source revision, no installer or release.

## Owner scope and CURRENT
The Owner asked that the existing simple, elegant offline calculator have the vibe of an aircraft CDU. This is an aircraft CDU **visual analogy**, NOT an FMS computer or a request to change calculator functionality. Target remains Samsung Galaxy S9 / Android 10. No cloud, no KeyGen function, no giant buttons, no new factory. Ordinary arithmetic only.

## Source provenance / visual direction
- Parent original candidate: `GPOS_Calculator_v1_1_GPOS_Elegant_Native_SOURCE.zip` (previous turn) plus extracted native source; original protected v1 and v1.1 unchanged.
- Reused GPOS source precedent: `GPOS_Media_Player_CDU_Edition_Owner_Design_Direction_2026-11-03.md` and `GPOS_Media_Player_CDU_P08_Marusya_2026-11-03.md` (directional inspiration only; P08 not fully Owner visual-accepted). Prior owner rejected teal/mint-green and oversized toy controls. Original material direction: sophisticated dark graphite and warm yellow-green phosphor with compact tactile key family; no literal vendor keypad copying.
- NEW isolated v1.2 candidate: `GPOS_Calculator_v1_2_CDU_Native_SOURCE.zip`, app ID `com.gpos.calculator`, v1.2/versionCode 3; `MainActivity.java` native UI, unchanged pure `CalculatorMath.java`, unchanged input-handling `press(String key)` body, zero permissions. `GPOS_ANDROID_JAR` references existing local LilBaker SDK rather than KeyGen-private project. Offline update-status entry retained for standing upgrade-control rule, no actual update channel claimed.
- UI: recessed dark screen warm phosphor `#C7D98F`, dim `#90A963`, matte machined steel frame, compact 280dp × 270dp centered numeric deck (five rows), no oversized full-width keys, all keys functional; `0` double-width. No fake inactive line-select keys and no flight-management controls.

## Actual evidence
- Actual local Java arithmetic regression: 8/8 PASS, with no arithmetic-code change.
- `MainActivity.java` and `CalculatorMath.java` compiled syntactically with minimal local **Android API stubs**, NOT with Android SDK or on S9. Java syntax PASS.
- `bash -n` of bounded unsigned local oven script PASS. XML manifest/offline/no-permission and source guards PASS. ZIP integrity test and source SHA manifest PASS. Original math and input state handler exact-match checks PASS.
- Candidate main source SHA-256: `375fd8c4443a48a20cff1d3e20dd711f3c754d5b2aad6ec7741897e141fd64b3`.
- Candidate local unsigned script SHA-256: `9a411c08fab2e5df843166c6e6128f62275b8e3ba3c7e36e1b1e13b88b8325cb`.
- Local layout preview `GPOS_Calculator_v1_2_CDU_Source_Preview.png` is a **source-based illustrative rendering, not a native Android screenshot or an Owner-approved finish**.

## Proof boundaries
**SOURCE-ONLY. NO native Android SDK compile, unsigned APK, S9 application install, phone field test, signed APK, live updater, or release.** Exact S9 toolchain and local SDK location not verified here; no remote phone execution route authenticated. Expected future native marker `GPOS_CALCULATOR_V1_2_UNSIGNED_BAKE_PASS` is in source only, NOT observed.

## Authority and next
- KEEP: v1 and v1.1 sources, other GPOS apps, KeyGen, CDU Media Player, protected signer; no changes.
- NEW: v1.2 isolated candidate and source QA only.
- OPEN: Owner visual acceptance from preview/real phone; true S9 native unsigned oven execution and hash; QA and protected signing/install/release gates.
- NEXT: Only after qualified existing S9 native oven ingress, run **one** unsigned bake of this exact recipe; never substitute GitHub/cloud or old S8 proof. No further generic oven rehearsals.
- DURABILITY: Files generated in this chat/container; existing canonical Library or owner-controlled filesystem CURRENT **NOT WRITTEN**, no remote write/readback represented.

## Crew and learning
Marge visual direction/Jenny exact source-bound delta, Kolobok/Jerry compact geometry/first-use lens, Dobby/Gertruda protected source comparison, AntiSKID scope-checked PASS vs native HOLD, Marusya this checkpoint—all **applied in chat**, not autonomous worker executions.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate: an instrument-inspired UI should borrow authentic material, typography and tactile geometry without adding misleading nonworking controls, oversized buttons, or another software product. Dedupe/appraisal pending; no new Bone or XP.
