# GPOS Material Factory Android v0.3.2 Compact LAB — Independent QA Receipt

Date: 2026-10-15. Work order: Owner mobile UX correction, Gecko/Chameleon integration, visible Update button.

## Provenance and authority
- Owner approved rechecking the existing app through applicable GPOS factory roles. Original v0.3.0 and v0.3.1 installed apps unchanged.
- GPOS GitHub private isolated branch: `gpos-mf-mobile-v032-lab` (main untouched).
- Build run: `38719026804`. Build commit: `e739d172da4c0057c92eb5bcd8cd0bd515b1713d`.
- Original source archive SHA256 gate: `fbe05ab28db50ff154bcf0422616d5bf4f6a5a0f45609dada5f63f6fb07d5172` PASS.
- Protected unchanged: gecko-engine.js, gecko-v02-extension.js, chameleon-engine.js, chameleon-integration.js, assets/workshop.js, assets/chameleon-ui.js — SHA-256 equality vs prior source verified locally; GitHub workflow checks protected Gecko/Chameleon originals.

## Shipped isolated debug package
- APK: `GPOS_MaterialFactory_v032_CompactMobile_LAB_debug.apk`
- SHA256: `158dab4afc9fff3427b846ac7ee07a1fac4c0c0014daf0a45844c2ef35f9bc6a`
- APK bytes: 467309
- Package ID: `com.gpos.materialworkshop.compactlab`; version `0.3.2-lab`, versionCode 5; Android min 26, target API 36.
- Signature Scheme v2: verified (debug signer, **not** a production stable identity).
- Launcher: Material Factory Compact LAB (label verified through Android aapt).
- `No INTERNET permission` manifest unchanged; no paid API, remote endpoint, phone operation, original app replacement.

## UI engineering and actual tests
- Distinct Gecko and Chameleon screens, not just jump-to-section link; ONE shared live preview canvas and original engine objects.
- Flat dark-olive mobile-first interface; smaller preview, simplified selectors, Finish chip buttons, hidden fine tuning and advanced export by default, optional rulers/grid.
- Green Update button opens truthful status. **It does not query a server or install APKs.** Android signed-update channel is not configured, so genuine updates remain HOLD.
- Controlled embedded Chromium fixture: widths 360, 390, 412 CSS px each passed navigation, render and viewport checks; no horizontal overflow; no page exceptions.
- Independent deeper browser QA: 21/21 checks PASS; same canvas before/after switching, Matte/Satin/Gloss rendering produce distinct actual PNG hashes; Off restores original pixels.
- Controlled browser fixture uses inlined scripts and neutralized CSP. This is not evidence that Android WebView file:// startup, SAF folder picker, export, installation or touch-screen input works on the Owner's phone.

## Production roles and verdicts
- SOURCE FAIRY / CHECK THE CELLAR: protected source reused, diff isolated, SHA parity PASS.
- JENNY / UI FORGE: two genuine tabbed workspaces, responsive 360/390/412 PASS.
- GECKO / CHAMELEON: protected procedural engines unchanged and materially distinct rendered output PASS.
- HOMER / JERRY: tested first batch in Chromium PASS; real phone taste not yet fired.
- NDT / FLYPAPER: no new Android INTERNET permission; unsigned/install/update claims barred. APK v2 debug signed, package hash verified.
- EVIDENCE FAIRY: build receipt, SHA256 and browser pixel hashes captured.
- MARUSYA: lab artifacts only, no production CURRENT/LKG overwrite.
- ANGRY JURY: reject commercial/production acceptance without device test, stable release signing and real updater.

## Golden Rule / final qualification
- GREEN — APK compiled; package/label/signature/hash verified; protected engines unchanged; browser tabs and finish tests PASS.
- YELLOW — Owner visual review and actual Android WebView, Chameleon touch, export/save test required.
- RED/HOLD — genuinely working remote Update mechanism, stable signing lineage, rollback strategy, production publication.

Next Owner flight test: install new LAB package side by side; tap CHAMELEON, choose Satin, tap GECKO, expand Fine tune, tap green UPDATE, verify visible source-unconfigured message. Do NOT uninstall other versions or rely on this debug key for future updates.
