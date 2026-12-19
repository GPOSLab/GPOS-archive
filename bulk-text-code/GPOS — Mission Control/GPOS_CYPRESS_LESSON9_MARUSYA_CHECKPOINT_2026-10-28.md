# GPOS Cypress — Lesson 9: Beveled-Edge Lighting
**Date:** 2026-10-28, Toronto. **Disposition:** 🟢 DISPOSABLE LAB PASS · 🟡 AESTHETIC CANDIDATE · 🟣 OWNER MASTER / PRODUCTION HOLD

## My English
The metal panels now catch incoming light at the raised edges and fall into a softer shadow on the opposite edges, with controlled roughness. It is code-generated, not external image generation. The old Cypress V5 source and the V7 experiment are untouched; only four image payloads were replaced in a disposable V8 HTML copy. No APK, installation or upstream factory-engine modification.

## Frozen provenance
- Original frozen V5 source: `/mnt/data/cypress_relieved_cta_v5/cypress_v5_relief_button_candidate.html`; SHA256 `ad05bb12ecaf3c300a4a2ae39ad1f27be733da71afd9a2f25d314c3172a3c471` (still verified).
- V7 laboratory base: `/mnt/data/cypress_roughness_lab_v7/Cypress_V7_Roughness_LAB.html`; SHA256 `d4c1f284971fa6a2e3ed46045ac507ff65df6295f5dec819c947225c255d14b4` (verified unchanged).
- V8 isolated candidate `Cypress_V8_Edge_Light_LAB.html`; SHA256 `d8cb8810089803835045b1cd6ce0fc0c49cdad5b5616b64cd460475e1283cf27`.
- Original GPOS Gecko v0.3.0 quality module and Chameleon v0.2.0 preserved in `engines/` along with additive v0.3.1/0.3.2 and v0.2.1/0.2.2 labs. Full Gecko v0.2 texture renderer and original Chameleon v0.1 coating dependency were NOT executed. Chameleon v0.2 invoked with explicitly limited `finish:off` compatibility fixture, no matte/satin/gloss claim.

## Genuine executable learning change
- `engines/chameleon-v023-bevel-light.js` (v0.2.3-lab) adds opt-in edge-normal lighting over v0.2.2-lab; rectangle edges use facing/away light slopes and a bounded reflection/shadow response; diagonal uses the existing header's measured line slope. It preserves alpha, keeps colour delta bounded and protects rivet zones.
- `engines/gecko-v033-bevel-audit.js` (v0.3.3-lab) reads actual before/after RGBA pixels, measures top/bottom bevel luminance deltas, preserves grain classification and alpha continuity, and refuses inverted light/shadow, absent effect or excessive deltas.
- Preserved source geometry from the existing V7 login: two diagonal upper plates; Welcome rectangular plate; Login rectangular plate; four header corner fasteners, two bottom corner fasteners and four relief-button fasteners (total ten visible). No new layout/CSS/labels.

## Material tests on real images
| Layer | Light-facing edge average delta | Opposing edge average delta | Relative contrast | Auditor |
|---|---:|---:|---:|---|
| header | +0.412 | -10.110 | 10.522 | PASS |
| welcome | +4.572 | -8.410 | 12.982 | PASS |
| login | +2.572 | -5.787 | 8.359 | PASS |
| button | +5.760 | -9.390 | 15.150 | PASS |
All figures are RGB 2D image differences, not photometric units or proof of physical PBR.

## Tests executed in this job
- New Node bevel/normal/refusal tests: **16/16 PASS** (`V8_BEVEL_TESTS.json`), including deliberately inverted light, no-effect treatment, invalid bounds/shape/buffer, alpha damage, deterministic output and preservation of original input. Previous experiments' test counts are historical, not re-earned here.
- Chromium `page.set_content`: 360×800, 390×844, 412×915; 0px geometry difference from frozen V5 in measured login regions, no horizontal overflow, no browser exceptions or network requests; password reveal and demo Sign in feedback PASS. Pixel diff **0 changed outside login card**; inside visual material changed as intended (`V8_BROWSER_QA.json`). This is **browser-only** and is not native Android 9 proof.
- Original UI Forge M7.1 engine actually executed against measured DOM: three profile GREEN; synthetic overlap and frozen-source mutation refused RED (`V8_FACTORY_QA.json`).
- Original Ad Forge v0.7 source actually executed in Chromium against a **representative manually mapped composition**, GREEN 88/100 with two `NEAR_RIGHT_ALIGN` warnings; deliberate text collision RED. This is not proof of Ad Forge v0.8 APK functionality or an app-style visual acceptance.
- Rendered Chromium screenshots and HTML checked; valid PNG and HTML candidates created.

## Failure retained
First Node run threw `Cannot find module './chameleon-engine.js'` because the complete historical Chameleon v0.1 source is not available here. Fixed only the disposable render-runner by installing a strictly `finish:off` compatibility fixture (same bounded method as V7); full coating remains HOLD. The original v0.2 source is not edited.

## Opinions and next gate
**GPOS OPINION — 🟢** Tested optional v0.2.3/v0.3.3 laboratory additions have measurable edge-light/shadow response and appropriate failure refusal, preserving the prior art and interface. **🟣** Neither the original Material Factory installation nor its live version has changed.

**DM OPINION — 🟡** The new bevel reflection is believable and subtle on a phone, but the visual gain is modest; don't exaggerate the improvement or treat synthetic light as physically measured reflectance. Future proof should use actual original Gecko renderer/Chameleon legacy source plus Owner visual comparison, with a focus on readability before considering adoption.

**Jerry:** Keep “a bright bevel on a preserved screenshot” distinct from real metal depth/physical simulation, and `gecko quality auditor` distinct from the original `Gecko v0.2 renderer`.

**Marusya:** Preserve V5 frozen, V7 experimental last-known-good and V8 disposable candidate as three distinct states; no supersession, no authorized upstream sync. Existing GPOS Project/Library does not automatically update from this checkout.

**Mario/UFO:** No connector dispatch or production plug executed. Local files/receipts only.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate lesson: test metal relief through *paired highlight/shadow gradients* and reversed-light negative controls, not brightness alone. This is a refinement of the earlier Reflection Discipline candidate, and must be deduplicated against the original seven PENDING lessons. No promoted Bone, XP, automatic Learning Runtime import, Owner approval or autonomous team execution.

**Exact next action:** Owner inspects actual V7→V8 preview; if visually useful, recover currently qualified full Gecko renderer + Chameleon v0.1 dependency and make a controlled engine integration trial on an isolated copy. No APK/install without separate Owner gate.
