# 📝 MARUSYA — Cypress V04B Step02 Four-Corner Nails

**2026-10-29 · isolated procedural source LAB. Not Material Factory installation / production CURRENT.**

## Owner invariants and source precedence

Owner requires four fasteners, not arbitrary counts. GPOS external ImageGen/stock/external texture bans remain absolute. This slice began only after the STEP01 gap-lighting boundary correction. Source reference: `baseline-step01/`; previous STEP01 folder remains unchanged, along with prior V03/V04/V04B.

## Verified change

- Modified Gecko's nail placement construction only: four fixed visible-corner groups at two x anchors on the first and last plank (single-board mode: two rows). Same procedural head shading, radius formula, grain, cracks, gaps and wooden colours.
- Chameleon STEP01 code source hash unchanged. Stored gap masks and roughness maps unchanged versus original STEP01 renderer for the default recipe.
- Browser still uses `object-fit:cover` and crops source; nails now lie inside the visible region for tested layouts.
- **Version identity:** Gecko `0.0.5.1-lab` differentiates changed material output; Chameleon remains original STEP01 `0.0.5-lab`. Recipe schema is unchanged, but the Gecko version differs and is checked on JSON load.

## Actual QA

- `NAIL_STEP02_SOURCE_RECEIPT.json`: 10/10 PASS on source geometry, deterministic output, mask preservation, four heads for 1–7 board selections, actual independent coverage and corrected Chameleon source SHA.
- `BROWSER_STEP02_RECEIPT.json`: 4/4 PASS at 360/390/412/1100 CSS px. No horizontal overflow, JS exception or external requests; all four connected fastener heads inside cropped visible canvas in each viewport. 390px export/recipe interactions tested.
- `CHAMELEON_STEP02_GAP_REGRESSION.json`: 0/3072 gap-adjacent samples brightened >10 red levels by Chameleon, versus Gecko raw. Corrected lighting preserved.
- `STUDY_STEP02_EDGE_DIAGNOSTIC.json`: no raw white pixels (>175 red) within 3px source of gaps; **perceived bright flecks remain an OPEN visual issue**, not falsely closed. Distinguish text overlay and crop scaling.
- Actual browser screenshots and no-caption/RAW diagnostics included.

## Protected outputs and status

V04B and STEP01 versions retained. No external generation, no Android build, no real authentication, no signed release or production factory changes. Art Fairy's recorded offline SVG-inspection role is not a trained autonomous material worker.

## Open gates and next precise step

1. **🟡 Visual Owner gate:** compare actual 390px four nail image. Four visible does not imply fully realistic heads.
2. **🟠 Gap flecks:** independent pixel-space/display-space study with caption removed and `object-fit:cover` versus source geometry; avoid changing wood palette blindly.
3. **🟣 Factory integration:** Gecko/Chameleon original dependencies and physical phone acceptance remain separate.

## Bone watch

Candidate: acceptance must be performed after crop/scaling; tests must verify output-visible design invariants, not source counts alone. No Bone ID or XP promoted.
