# GPOS PIT STOP — CRT scanline taste batch / Marusya checkpoint

Date: 2026-11-08 (Toronto)  
Scope: Owner-requested design tasting of subtle CRT scanlines on Hybrid 2.6, **not** a build, release or design freeze.

## Current inputs and protected boundary
- Base: `GPOS_PITSTOP_HYBRID_2_6_DARK_GREEN_BUTTON_TRIAL_2026-11-08.html` (existing Owner-reviewed but not frozen visual candidate).
- Prior design direction: medium vs strong GPOS green, darker green narrow action button; owner later supplied real green CRT desktop wallpaper as alternative brand reference.
- Existing Download Manager Option C visual baseline remains Owner-frozen and untouched.
- Project-wide ChatGPT Image Creator prohibition and RDC prohibition are respected in this run. No generated-image tool or RDC tool was invoked.

## Actual output and method
- HTML/CSS design study: `GPOS_PITSTOP_CRT_TASTE_2026-11-08.html`, with three direct visual modes `No scanlines`, `Very light`, `Soft CRT`.
- Chromium renderer via local Playwright, offline `page.set_content`, no external web requests; rendered clean/light/soft desktop PNGs and narrow screen QA PNG.
- Scanlines exist only over the header and the outer page background. Main controls, texts and cards have no overlay. App version `v1.1.0` is illustrative; update action is explicitly preview-only.
- A first implementation incorrectly placed scanlines across work panels (body pseudo overlay); it was caught in visual review, corrected by moving the outer texture into the CSS background layer. This is an observed defect and repair, not an engine run claim.

## QA receipts and precise limits
- 7/7 Chromium design assertions PASS; no JavaScript page errors and no external network requests.
- 1400px desktop, 960px, 780px, 420px responsive widths checked, no horizontal scroll.
- Toggle state and CSS opacity checked (off 0, light 0.10, soft 0.19 header overlay).
- UI primary control correctly remains a no-op preview; no update package fetched and no installation performed.
- Pixel comparison of clean vs soft screenshot confirms main work area is pixel-for-pixel unchanged (crop x120..1240, y335..926); only header and outer background change.
- NOT a qualified native UI Forge engine execution, native Windows EXE test, installed PIT STOP, Supabase release, production QA, or human Michelin Guest trial.

## Opinions / gates
- GPOS: 🟡 YELLOW review candidate, tasteful CRT texture feasibility shown at HTML level.
- DM: 🟢 GREEN recommendation to consider Very light for persistent desktop usability; Medium/Soft CRT is worth trying on the decorative header only.
- Owner design selection 🟣 HOLD. Working source/LKG and Supabase publications unchanged.

## Next action
Owner judges the three-mode HTML preview. If Owner chooses a preferred mode, Marge/Design route refines and Owner approves exact design change before applying it to PIT STOP source. Later real Windows field QA and recurring online update tests remain distinct.

## Bone watch
Candidate: Decorative overlays must be z-order checked against actual work surfaces, not merely checked for existence/contrast; caught wrong-layer CRT texture before approving a design. No Bone / XP awarded.
