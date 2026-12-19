# GPOS — Gecko + Chameleon + Material Factory — actual pixel-engine Level 3 LAB
Date: 2026-10-28. Status: isolated engineering candidate GREEN for specified lab/browser tests; production/android promotion PURPLE Owner HOLD.

## Why this work exists
Owner requested actual upgraded Gecko + Chameleon engines to **make** the wooden-crate login, not a picture built by Python and CSS while the engines only supplied control metadata. This corrects the previous Level 3 lab's limitation.

## Sources and preservation
- Protected metal Cypress V10: `/mnt/data/cypress_v10_machining_lab/Cypress_V10_Machining_Rivets_LAB.html` was not modified.
- Previous wood lab: `/mnt/data/GPOS_MaterialFactory_L3_Integrated_Wood_Text_LAB/` was not modified. Its standalone login and workbench SHA256 values are pinned in `evidence/source_manifest.json`.
- Existing Gecko v0.3 quality auditor source was rerun: 14/14 PASS. Gecko v0.2 full original renderer source remains **not recovered** here.
- Original Chameleon v0.2 source SHA256 `8e55acc7ed00afd9fc2a89230f5fb74538a11e1f180e5fbbbbf19ab6c23b96e9` was inspected. Original v0.1 dependency is still unrecovered here. No claim that original Chameleon v0.2 performs the newly implemented surface-map shading.

## Real new engines
- `engines/gecko-l3-wood-lab.js`, v3.0.0-lab: deterministic **actual RGBA pixel generation** of oak, walnut or pine, four separate material parts, horizontal grain and knots; returns height and roughness maps. Header texture includes six actual generated fastener marks; other rivets are retained in Cypress HTML/CSS. Does not produce volumetric 3D, accurate end grain or complete material families.
- `engines/chameleon-l3-wood-lab.js`, v3.0.0-lab: consumes Gecko **height/roughness maps and RGBA buffer**; outputs changed shaded RGBA for raw/satin/waxed/aged finishes, directional light 0..180 and depth control 0..100. Approximate 2D normal/roughness shading, **not** calibrated PBR / ray tracing.
- `engines/material-text-treatments-v01-lab.js`: existing 10 CSS glyph treatment controls (burned, laser, carved, engraved, embossed, stencil, painted, inlaid, stamped, charcoal) carried forward, no claim of physical glyph cuts or laser heat physics. Password and form labels left untreated.
- `GPOS_L3_REAL_ENGINES_WOOD_LOGIN.html` runs Gecko→Chameleon in actual browser and applies output to the four login textures. Default burned-in heading.
- `GPOS_L3_REAL_ENGINES_MATERIAL_FACTORY.html` is a standalone integrated lab UI with actual texture regeneration when wood species, finish or light changes, metal V10 reference preserved, text modes/heading, form and export. **Not** integrated into a current Android APK.

## Actual tests this turn
1. `node tests/engine_tests.cjs`: 30/30 PASS, including deterministic RGBA, material-map existence and variation, species/finish/light differences, alpha preservation and negative inputs.
2. Original Gecko v0.3 quality auditor tests: 14/14 PASS (not a claim original v0.2 generated the new pixels).
3. `python tests/browser_integration.py`: PASS 360, 390, 412 and 1120 CSS px. Browser reports no exceptions or horizontal overflow. Actual regenerated texture data changes on species, finish and light changes. Metal switch restores protected V10 reference; wood switch back passed after a caught and fixed cache bug. Password reveal, demo Sign in, heading edit, text mode selection and export controls exercised.
4. Standalone wood login: browser rendered with actual Gecko/Chameleon flags; `GPOS_L3_Gecko_Chameleon_Burned_Wood_Login.png` is real Chromium 390×844 screenshot.
5. `python tests/geometry_and_preservation.py`: SHA protected-source equality PASS; 7 login element rectangles show 0 px movement at 360/390/412 widths compared with prior wood baseline. Did not run external/pixel-exhaustive diff on every region; no blanket no-pixels-outside-card claim.

## Known limitations / Owner holds
- The Level 3 label is **a target/lab contract**, not a qualified release. Original Gecko v0.2 and Chameleon v0.1 source and full engine compatibility have not been resolved here. No Android APK, installation, signing, permanent updating, physical Galaxy phone acceptance or real-world material optical calibration.
- Wood 2D procedural model still lacks physically accurate plank cut ends, species-accurate knots, grain-dependent reflection, 3D geometry or wood joinery. UI workbench may be computationally heavy on Android 9; real phone test REQUIRED.
- Text treatments are CSS-rendered previews, not physical burn/laser/engraving simulation. A dedicated text-material engine would be a separate qualification.
- Existing static asset atlases remain embedded as fallback in the large self-contained HTML; new pipeline overwrites wood textures on load. The metal mode continues to use frozen original V10 textures.
- Before proposing production promotion: recover exact current Material Factory complete source and compatibility contract, work through stable update/signing and device gates, visually inspect wood/metal cross-material realism, add surface-map repeatability and performance tests.

## Owner next decision
Visual review of true engine-generated wooden login and integrated workbench. If acceptable, take the smallest next slice: full Material Factory source recovery and original v0.2 compatibility adapter, Android 9 performance/first-use proof, before any owner-gated install. No new departments and no release authority invented.

## BONE WATCH / MINING FINDINGS
Candidate: Distinguish **visual prototype, engine plan, actual pixel-generation, and runtime integration** as separate proof levels. This experiment caught a misleading equivalence and two browser wiring defects. Dedupe against existing modular contract/evidence lessons; no Bone or XP awarded.
