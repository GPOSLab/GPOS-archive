# WünderKinder — Lesson 003 | Marusya source-local handoff

**Current state:** 🟢 local-source prototype **14/14** checks PASS; separate repeat invocation verified identical SHA256 across all **11 image/vector outputs**. Additional seed 77 run rendered changed actual pictures, also passing 14/14 checks. **No Grandpa/Grandma device test, product QA, training or release claimed.**

**GPOS scope:** Continue the existing original WünderKinder engine using Lesson 001 and 002 source. This is NOT a replacement pipeline, third-party image generator, installed worker or independently executing specialist.

## Proven outputs
- `WunderKinder_Lesson_003.py` — source SHA256 `c7820fe8606ace27852e67d31af42e964a2939277a49b567a7fafa7c59d8e5f6`.
- `WunderKinder_Lesson_003_Crayon_Box.png` — self-generated artwork montage SHA256 `dfac3b5bb4b4878906f05f0c3204880c6e416ed442be0f013cd44125d2e229ef`.
- `WunderKinder_Lesson_003_Variation_01..05.png` + matching `.svg` — wordmarks drawn from custom glyph strokes with round-dot umlaut and 90° smile, five palette choices.
- `WunderKinder_Lesson_003_Receipt.json` — 14/14 local checks, seed/configs, hashes and protected-source hashes.

## What changed
- Added five named crayons (Ocean, Meadow, Sunbeam, Grape, Berry) and deterministic seed `20261103` to choose colour order, line size, and word-to-face spacing.
- Reused exact `WunderKinder_Lesson_002.py` `compose()` plus Lesson 001 geometry; no alteration of original source.
- WünderKinder itself rasterized each transparent PNG and emitted SVG. Pillow used **only** to place existing art on the contact sheet and draw presentation labels/mattes. A pretrained model or external image generator was **not** used.

## QA receipts and limitations
- Actual source-rendered image was opened for visual inspection. Five wordmarks and all faces looked aligned, visible and legible; no material seam observed.
- Source-local tests: same seed PNG/SVG bitwise reproducibility, five unique palettes and rendered files, seed changes, varied size/spacing, SVG native geometry, PNG decode and visible/clipped-pixel bounds, two round-dot eyes, positive gap and vertical centring, protected-original hashes unchanged.
- Full second **separate process** confirmed SHA256 repeat for gallery + five PNG + five SVG outputs (11 files).
- Alternate seed **77** produced different gallery pixels in a separate temporary directory (no promotion to user deliverables).
- Does not prove learning AI, local commercial quality, installed-device behaviour, third-party service independence at runtime outside this script, brand clearance or production readiness.

## Protected and HOLD
- KEEP read-only: both previous lessons' code/art/receipts, Lesson 002 handoff, and earlier approved-looking logo and app icon. Exact protected hashes in receipt.
- 🟣 Owner gates: project integration, protected source changes, installations, purchases, final naming, public brand and release.
- Only standalone `/mnt/data` Lesson 003 artifacts were written. Canonical GPOS repository or Library not changed.

## Next recommended experiment — Lesson 004
**First Flower**: teach a wholly new subject rather than varying the same logo. Draw a centre, five distinct petal curves, a stem and a leaf; compose layers and repeat under different seeds. Require visual inspection, repeatability and boundary checks. This teaches shapes and spatial relationships, still procedural, not an independently trained imagination model.

**Methods:** Marge visual identity and childlike style, Jenny provenance/reusable renderer, Jerry check smile-centering and honest presentation distinction, Marusya current state/handoff, Dobby/Gertruda/Bone Smuggler candidate reusable seed/geometry qualification practice. No independently executed character agents, earned Bones or XP asserted.

## 🦴 BONE WATCH / MINING FINDINGS
**Candidate:** deterministic visual seeds + actual output-pixel audits + protected-source hashes make each incremental image lesson reproducible and safely revisitable. Candidate for dedupe/appraisal only, no award.
