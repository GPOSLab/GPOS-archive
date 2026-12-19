# GPOS — Cypress V7 / Gecko + Chameleon reflective-roughness learning lab
**Date:** 2026-10-28, Toronto. **Status:** GREEN in isolated computational/browser checks; YELLOW artistic adoption; PURPLE Owner and production gates. **Disposition:** Additive disposable learning specimen — not the CURRENT department release or an approved GPOS Learning Runtime lesson.

## In My English
Used the V5 protected four-plate login design and V6 laboratory material treatment to teach two *optional and disposable* surface tools a new distinction: changing roughness changes the width and concentration of reflected light rather than merely making the material uniformly brighter. Two finishes applied to the *same actual Welcome plate texture with unchanged light settings* have different reflection widths and peaks. The selected V7 preview places tighter sheen on the upper/Welcome surfaces, a wider quieter satin response over the Login plate, and a gentler reflected sheen on the raised Sign in button. The original login geometry, copy, events, four-plate structure and ten rivets remain protected; no APK or installation.

## Original evidence / freeze
- Frozen V5 HTML: `/mnt/data/cypress_relieved_cta_v5/cypress_v5_relief_button_candidate.html` SHA256 `ad05bb12ecaf3c300a4a2ae39ad1f27be733da71afd9a2f25d314c3172a3c471`. Checked unchanged.
- V6 original lab source: `/mnt/data/cypress_gecko_chameleon_lab/cypress_v6_material_lab_candidate.html` preserved. V7 changes precisely the four embedded PNG texture data URLs in a copy; reverse substitution restores V6 HTML exactly.
- Original Gecko v0.3.0 quality inspector + its original 14 tests preserved locally as byte-identical recovered originals from `GPOSLab/GPOS-Reminder-Dispatch`, `gpos-mf-gecko-v03-lab`, `mf-gecko03`. Gecko v0.2 **full material renderer was not recovered/executed** in this job.
- Original Chameleon v0.2.0 engine SHA256 `8e55acc7ed00afd9fc2a89230f5fb74538a11e1f180e5fbbbbf19ab6c23b96e9` preserved. The original v0.1 dependency was represented by an explicitly restricted `finish:'off'` compatibility fixture. Actual Chameleon v0.1 matte/satin/gloss coating **NOT executed**.
- V7 editable candidate: `Cypress_V7_Roughness_LAB.html` SHA256 `d4c1f284971fa6a2e3ed46045ac507ff65df6295f5dec819c947225c255d14b4`.

## What was REALLY added and executed
1. `engines/chameleon-v022-roughness-reflection.js` — new **v0.2.2-lab**, isolated JS extension whose inputs include `roughness`, intensity and light direction. Calls existing v0.2.1-lab wrapper and original v0.2.0 (`finish:'off'`); applies a bounded Gaussian reflected-light stripe plus small ambient/edge shading. Lower roughness = narrower, brighter stripe; higher roughness = wider, softer stripe. This is a deterministic 2D approximation, **NOT physical BRDF/PBR, measured material optics, normal mapping or Android finish code**.
2. `engines/gecko-v032-reflection-audit.js` — new **v0.3.2-lab** diagnostics calling prior v0.3.1-lab + original v0.3.0. Checks highlight clipping, intensity bounds, alpha stability, grain-orientation sign and material change. Measures pixels, not artistic merit or physical roughness.
3. `render_plate_v7.cjs` plus `build_v7.py` — actually rendered four V6 texture inputs and verified all four against the optional Gecko audit. Header roughness .40, Welcome .48, Login .77, button .34; no layout change.
4. Controlled same-source comparison `counterfactual_v7.py`: both specimens use original V6 Welcome texture, intensity 26, light angle 26°, same centre and grain. Roughness **.18** produced Gaussian width `sigma=.1438`, nominal model peak `23.473`, 30.68% above the model's 70% peak test. Roughness **.82** produced width `sigma=.4062`, nominal peak `14.487`, 89.80% above 70% peak. These *are algorithm measurements*, not laboratory photometry. Both outputs have `Gecko.grade=PASS` and valid unchanged alpha.

## Tests / actual results
- Original Gecko v0.3.0: **14/14 PASS**, executed `node engines/test-gecko-v03.cjs`.
- Previous V6 lab extension tests: **18/18 PASS**, executed original V6 test script unchanged.
- New v0.2.2/0.3.2 disposable tests: **20/20 PASS**, including version pin, deterministic output, source immutability, roughness width/peak response, changed output, alpha preservation, clipped/over-bright checks, malformed option/buffer refusal, output size refusal, no-treatment warning and legacy satin finish fail-closed.
- Original UI Forge M7.1 physically executed on browser-derived effective hitboxes: **GREEN 3/3** (360×800, 390×844, 412×915). Deliberate interactive overlap **RED** and frozen source mutation **RED**.
- Original Ad Forge v0.7 in Chromium on a manually mapped representative poster-like composition: **GREEN 88/100 with two `NEAR_RIGHT_ALIGN` warnings**. Injected text collision **RED**. This score does not certify the native layout, and the Ad Forge v0.8 APK was **NOT RUN**.
- Real Chromium/Playwright `page.set_content`: all three profiles no horizontal overflow, zero page errors, zero network requests; preserved password toggle and demo Sign in. Form geometry and positions **0px deviation** from frozen V5. At 390×844, **159,422 pixels changed inside card, ZERO outside**. Existing four CTA rivets and two bottom rivets confirmed by DOM; four upper header rivets remain within the image, not counted by DOM.
- No render through original Gecko v0.2, no Android app, no on-device battery/performance measurements, no field surface-material metrology and no Owner final visual approval.

## Seven Lessons / Round 2 / proposed Lesson 8
- **Point 2 + Point 3 (self-heal / Glass Memory):** originals are hash-protected; PNG substitutions reversible exactly. No real crash rollback scenario.
- **Point 4 (Plant Signals):** clipped highlights, no treatment, alpha drift and grain sign warning checks; real negative controls exercised.
- **Point 5 (Bacterial Contracts):** version-pinned additive parent interfaces, validation and fail-closed legacy finish. No installed system adapter.
- **Point 6 (Pigeon):** actual dual-source controlled comparison uses exactly the same plate input and illumination; avoid mistaking aesthetic taste for numerical proof.
- **Point 7 (Gel Resources):** bounded input scope and small source changes; **no measured energy saving**.
- **Proposed Lesson 8 — reflection discipline:** An identical surface can have either narrow/glossy or broad/satin highlights by changing a single bounded roughness parameter, but an algorithmic `sigma` metric alone cannot establish real-world photorealism. This is a **candidate hypothesis plus an executed numerical controlled comparison**, not an Owner-approved new lesson.
- Seven historical entries in Learning Runtime v0.5 remain PENDING from the available evidence. **Original learning DB not loaded, no import, no Owner approval, no Pattern Evaluator trial or automatic cross-chat hook in this job.**

## Specialist and routing results
- **Marge/Jenny:** narrow design brief and protected-source modification boundary (planning roles, not autonomous agents).
- **Real Gecko/Chameleon:** genuine recovered base engine/inspector code executed as above plus disposable add-ons.
- **UI Forge / Ad Forge:** real original tools executed with bounded applicability as above.
- **Plastic Surgeon / Gertruda / Dobby:** reversible byte-targeted material edits and hash evidence, no original modifications or independently running characters claimed.
- **Jerry:** flags misleading physical-BRDF claims, body-text legibility and confusion between V5 protected candidate and V7 experimental finish.
- **Marusya:** preserve V4 freeze, V5 frozen visual LKG candidate, V6 lab supersession ONLY for *this isolated roughness experiment*, V7 optional candidate; no external authoritative CURRENT write made.
- **Donkey/Farnsworth:** true negative controls + limits; Owner artwork preference and live phone finish quality remain HOLD.
- **Mario/UFO:** no live automatic pipeline dispatch or publication; artifacts staged in this local folder only.

## Exact next action
Owner to visually inspect V7 compared with V5 and same-plate roughness counterfactual. If Owner likes the result, recover original Gecko v0.2 full renderer + Chameleon v0.1 coating source and inspect existing Material Factory integration points **without replacing source or installing**; route any later real product integration through current factory/Owner gate. Do not automatically promote v0.2.2-lab or v0.3.2-lab to product versions.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate for Dobby/Gertruda/Bone Smuggler appraisal: *a controlled same-input light-width comparison and a source-preserving reflection guard separate instrument validity from human aesthetic acceptance*. Deduplicate with existing Seven Expeditions Point 4/5/6 and prior V6 anisotropy candidate; **no Bone ID, XP, Core rule or accepted new lesson claimed**.
