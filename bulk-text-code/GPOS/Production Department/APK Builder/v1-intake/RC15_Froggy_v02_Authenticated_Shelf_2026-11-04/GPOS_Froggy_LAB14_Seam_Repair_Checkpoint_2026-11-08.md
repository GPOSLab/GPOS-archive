# GPOS Froggy / UI Forge — LAB14 1–2 webbing seam repair

Date: 2026-11-08, Toronto. Owner instruction: "GO" for previously agreed LAB14 scope: seal small gap in webbing between first and second toe and check stray pixels only. Owner and spouse liked LAB13 Froggy EQ visual concept. No authorisation to modify installed native player or promote to production.

## Source / protection
- Source: `/mnt/data/froggy_paw_lab13/Froggy_LAB13_Outer_Webbing_Only.html` (read-only parent). Original not rewritten.
- Output: `/mnt/data/froggy_paw_lab14/Froggy_LAB14_Seam_Repair.html`.
- Keep LAB13 as true compare branch; earlier first LAB14 draft accidentally compared to LAB12 and was corrected before final test.
- Only visible path-geometry change in LAB14 version: left web `M21 73 C28 68 35 57 42 47 C40 62 42 72 47 79 C37 83 28 79 21 73Z` becomes `M21 73 C29 65 37 52 44 44 C44 55 42 65 45 72 C46 75 47 77 49 80 C37 85 28 79 21 73Z`. Exact LAB13 underlay retained in the Before branch. Entire LAB12/13 hand outline, finger proportions, other web shapes, palette, controls, band values unchanged. Text/header updated to LAB14.

## Test evidence
- Chromium via local Playwright with `page.set_content` of original HTML; not real Samsung S8 phone field test. 360/390/412 CSS widths: 10 bands, no overflow, no JS errors, comparison switches, 18px size switch and +0.5 dB fine button PASS.
- High-res same-position same-background images created for real LAB13 versus LAB14; pixel difference threshold >5 confined to image bbox (94,202)-(179,307) within 500x548; no incidental pixel differences outside left web patch. This shows local edit only; subjective aesthetics remain Owner gate.
- Receipt: `/mnt/data/froggy_paw_lab14/LAB14_browser_receipt.json`, source sha256 in receipt.
- Screenshot: `/mnt/data/froggy_paw_lab14/LAB14_390.png`; detail crops before and after retained.

## Verdict & next
- 🟢 Scoped patch & browser quality checks PASS. 🟡 Aesthetic approval and real-phone touch QA PENDING. 🟣 Native build / install / protected source modification HOLD.
- Neither Material Factory nor Gecko/Chameleon, WunderKinder runner, Image Creator, Blue Dragon, or native Lil Baker fired. Original signed Froggy v0.2 unchanged.
- Marusya continuity: LAB14 new candidate; LAB13 owner-and-wife-liked reference still preserved. Jerry seam: 'before' comparison now genuinely LAB13; don't claim a phone test from browser emulation.
- Bone watch: candidate principle—if Owner approved the overall silhouette, repair a local membrane path and prove changed pixel bbox is local; no Bone/XP recorded.
