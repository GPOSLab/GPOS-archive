# GPOS — UI Forge M8.0-alpha.1 experimental visual workbench checkpoint

**Date:** 31 October 2026 (America/Toronto)  
**Workstream home:** `/GPOS/Projects/UI Forge/`  
**Owner instruction:** "let's start upgrading UI Forge one version by one version slowly". GPOS-wide shared-production capability; actual applications are consumer examples.  
**State:** 🟢 ISOLATED BROWSER + CONTRACT EXPERIMENT CREATED/TESTED; 🟡 EXPERIMENTAL M8.0-alpha.1 ONLY; 🟠 M7.2.2 source lineage unresolved; 🟣 NO CANONICAL M8 PROMOTION / INSTALLATION / RELEASE.

## My English — what changed
One small **M8.0-alpha.1 sidecar** was added without altering M7.1 originals or any installed app. A self-contained HTML preview has four selectable test subjects: Player, Micrathene Browser, Key Generator, and synthetic Member Login. It has a small contextual menu, illustrative before-style versus M8 candidate density, graphite/bronze/light CSS palettes, 360/390/412 widths, responsive comparison notes, and safe simulated controls. The standalone browser page has no back-end, secrets, real credentials, audio, network navigation or key-making. It is a live *visual prototype*, not a native application.

## Original source/provenance
- Recovered verified UI Forge M7.1 Library engine `m7_gate_engine.js` from `/GPOS/Projects/UI Forge/M7.1/` — SHA256 `19a225f999d2fd3d42bc99ee24dcd06d7a8e4c3f6b735d9d09b350bccc9c4986`; copy in alpha archive byte-identical.
- Original 2026-10-03 M7.1 CLI/profile/reference/manifest files and saved old reports unchanged.
- UFO v0.2 prior source/APK inventory notes `GPOS-UI-Forge-M7.2.2-debug.apk` SHA256 `a1cadaa7c341b03377747390fef801f439f65418b2d5c9e68f0e07e60b2fd050`; this is acknowledged and preserved, but its source lineage was NOT recovered. Alpha is deliberately additive from verified M7.1, **not declared direct successor to M7.2.2**.

## The actual new source
- `m8_contract.js` / UMD — typed validators `metric_card`, `evidence_status`, `responsive_comparison`, layout rationale for narrow versus wide view, and synthetic M7 manifests for 4 subjects.
- `m8_workbench.html` / HTML + JS — experimental visual preview, scenario switching, density and CSS-theme controls, device width presets, controls that only simulate behavior.
- `GPOS_UI_Forge_M8_0_alpha1_Live_Preview.html` / **single self-contained browser file** with M7.1 unchanged source, M8 source and workbench all embedded; no ZIP or phone installation required for a preview.
- `TEST_REPORT.json` plus test scripts / source archive ZIP exist as developer receipts, not a requested phone download.

## Independent tests — strict proof boundary
- **20/20 Node tests PASS:** preserved M7 source hash, valid semantic objects, malformed types/sources rejected, reported/candidate cannot be GREEN, PURPLE HOLD survives, responsive layout choice, four synthetic M7 geometry fixtures, unknown scenario rejected.
- **16/16 Chromium browser matrix PASS:** 4 subjects × 360, 390, 412, 1280 CSS px; no document horizontal overflow; tested button heights >= 48px; no page errors; simulated buttons and states exercised. `preview_390.png` is a captured screenshot of the actual Chromium-rendered prototype, *not* an installed GPOS app screenshot.
- **Standalone HTML inlined-source rendering PASS:** three embedded scripts executed in Chromium; change Login error state, palette and screen-width, no horizontal overflow or JS error.
- Browser testing was performed via Playwright `page.set_content` / `page.add_script_tag` due to this test runtime blocking direct `file://` and `127.0.0.1` navigation. Hence standalone file opening on Grandma and Android browsers is NOT field-tested.
- M7 GREEN from the preview refers to **manually declared synthetic control rectangles**, not direct pixel/DOM QA. Real browser DOM was evaluated separately by Playwright.
- **NOT PROVEN:** original product screenshot pixel equivalence, authentic Gecko/Chameleon material engine, Blue Dragon vector export, actual M7.2.2 lineage, native Android, real player audio/website navigation/keys/login, automatic ChatGPT UI Forge connection, application production quality or commercial release.

## Accepted architectural scope / next step
No new department/factory. UI Forge is shared GPOS capability; Marge/Jenny/Kolobok/Jerry, relevant art producers, UFO/Mario, Donkey and Fairies remain within their existing actual qualification. This alpha tests a small **visible** reusable interface road, so future components can be assessed with multiple consumers before touching protected apps.

**Next version gate:** Have Owner visually inspect the actual prototype; fix concrete layout/usability findings within same alpha, then retrieve authentic approved reference imagery/sources and reconcile M7.2.2 source. Only then consider the next incremental version and native or shared consumer integration. Do not auto-install or promote M8.

## Crew methodological evidence
- **Gertruda/Dobby:** original source SHA matches; immutable source retained, experimental copy only.
- **Jenny:** bounded typed data contract and explicit evidence semantics; contrast narrow and wide layouts.
- **Marge/Jerry:** constrained surfaces, compact contextual selection, non-duplicative workbench and clear preview-only disclaimers. Independent Owner aesthetic approval still pending.
- **Kolobok/Donkey methods:** actual Chromium DOM and interactions tested; 20 negative/positive Node suite and 16 browser matrix entries; none claimed as independently autonomous specialists.
- **Marusya:** additive checkpoint in existing home, preserves unresolved M7.2.2 and Owner approval status.

**GPOS opinion:** 🟢 first isolated experimental preview produced; 🟡 review and source-fidelity still needed; 🟣 no release.

**DM opinion:** Agree. This is a suitable narrow first alpha with immediate visual feedback; keep one increment at a time, avoid inventing universal readiness from one browser test.

**🦴 BONE WATCH / MINING FINDINGS:** Candidate: *a single-file, no-APK visual preview can exercise cross-consumer UI controls while quarantining real application functions and protecting originals*. Reuse earlier M7 workbench, Commercial Designer specimen, Donkey negative-test methods; dedupe before promotion. No Bone/XP assigned.
