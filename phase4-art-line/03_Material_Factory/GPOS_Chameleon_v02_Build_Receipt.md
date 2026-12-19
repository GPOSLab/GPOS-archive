# GPOS — Chameleon v0.2 Android LAB and Factory Module Receipt

Date: 2026-10-15

## Identity and safety
- Owner-approved goal: Evolve Chameleon 0.1 to 0.2 inside Material Factory. Reuse new technology as a modular GPOS Production Factory asset, preserve Gecko and old Chameleon engines.
- GitHub private repo: GPOSLab/GPOS-Reminder-Dispatch; isolated branch: gpos-mf-chameleon-v02-lab.
- Latest CI commit: 6ae877fdc83d7866d9f6aa6543b27a20cf161125.
- GitHub Actions successful run: 38801215266. Job: SUCCESS, no failed steps.
- Android APK: GPOS_MaterialFactory_Chameleon_v02_Android_LAB_debug.apk, 475318 bytes.
- APK SHA-256: ddc3fce6a917f47c5c16b57d634e82c103b0e5b03cedc92abb47e2ebd04e63e8.
- Package: com.gpos.materialworkshop.cham02lab, versionCode 6, versionName 0.4.0-chameleon02-lab.
- Min API 26, target API 36; Android debug signature v2 VERIFIED. Debug signer is not the eventual stable production signature.
- Existing Material Factory installs and private main branch not overwritten.

## Implemented and tested
- Chameleon v0.2: Original, Matte, Satin, Gloss; adjustable finish intensity, warmth, saturation, and optional tile-periodic 2D highlight direction/strength.
- Six starter presets: Satin aluminium, Aged bronze, Lacquered walnut, Matte black, Polished brass, Satin leather.
- Genuine compact indigo/violet Chameleon workspace inside Material Factory, with old Gecko UI and actual engine retained.
- Before/After split preview, saved finish presets and JSON recipes, PNG export.
- Reusable offline, headless JS engine packaged separately; versioned recipes `material-factory.chameleon-finish/2`. v0.1 recipes supported.
- Existing Gecko and Chameleon 0.1 JavaScript engine files SHA-preserved by CI gate; only 0.2 overlay and Material Factory integration changed.
- New independent engine tests: 21/21 PASS (CI log).
- Browser simulation of APK-extracted assets: UI switch, preset, strength adjustment, A/B toggle, Update panel, no horizontal overflow and no JS errors at 360, 390, 412 CSS px: PASS.
- Real controlled browser JSON download included Chameleon 0.2 settings: PASS.
- PNG export compared with A/B active vs inactive: identical SHA-256 5c5af94fc90c9e9e3a1b7131d5bbbf52f83632623077559364f3ae2b1a561e77. Thus A/B affects preview only.
- The browser fixture neutralizes CSP to inject APK assets; this is not a native Android WebView execution claim.

## GPOS reusable bone
- Separate downloadable reusable factory module ZIP includes renderer, v0.1 compatibility engine, Material Factory integration/UI adapters, example v0.2 recipe, portable smoke test, SHA manifest and evidence.
- Ready for controlled LAB experiments across GPOS product families. Production promotion requires relevant downstream tests and explicit approved handoff, not merely this receipt.

## Remaining gates
- Real phone v0.4 LAB installation and Gecko/Chameleon touch/UI performance/SAF export acceptance: PENDING.
- Working remote signed updates: NOT CONFIGURED; UPDATE button truthfully reports that condition.
- Stable app signing, commercial distribution, full device QA and factory canonical CURRENT update: HOLD.
- Do not uninstall previously working Material Factory applications during LAB testing.
