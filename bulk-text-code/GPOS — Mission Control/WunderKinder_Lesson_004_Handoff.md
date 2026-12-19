# WünderKinder — Lesson 004 / First Camomile / Local handoff

**Authority:** Owner authorized "go" in this conversation on 2026-11-02.  
**Status:** 🟢 Local source-only qualification PASS; **not** a trained neural system, deployed app, released product, Grandpa test or Grandma test.  
**Scope:** One original, childlike camomile from first-principles geometry. Original logo and prior lessons protected and unchanged.

## What was actually produced

- `WunderKinder_Lesson_004.py`: new Python procedural draw lesson, built on original `WunderKinder_Lesson_002.py`, which itself imports `WunderKinder_Lesson_001.py`. Canvas masks, antialiased ellipses, circles, lines, Bézier stems, and pure-Python RGBA PNG encoding. No font, external image generation, pretrained model or model training.
- `WunderKinder_Lesson_004_Camomile_Preview.png`: 512×512 camomile on warm cream background for display.
- `WunderKinder_Lesson_004_Camomile_Transparent.png`: 512×512 transparent RGBA artwork with coloured petal outlines.
- `WunderKinder_Lesson_004_Camomile.svg`: structured editable vector geometries, drawn from the same parameters, not raster artwork embedded as an image.
- `WunderKinder_Lesson_004_Receipt.json`: named check results, source and output hashes, rendering parameters, seed, qualification scope.

One flower: twelve slightly varied off-white elongated petals, warm yellow speckled central disc, gently curved green stem, two attached leaves, proper layering (leaves→stem→petals→disc). Deterministic seed `20261104`. Optional CLI supports `--seed`, `--petals` (10–14), and `--output-dir`.

## Qualification evidence

- 🟢 **18/18 local assertions pass** (source integrity, petal count, leaf count, drawing order, independent PNG decode, alpha, golden disc, visible stem, SVG structure, repeatability and seed variation).
- 🟢 **Independent second process execution** rendered byte-for-byte identical preview PNG, transparent PNG and SVG; SHA-256 verified against receipt.
- 🟢 Earlier Lesson 001–003B and prior concept logo hashes unchanged in the local before/after protection guard.
- 🟡 Actual preview visually inspected in chat. One childlike shape has subtle merging of inner petal outlines; acceptable for first lesson, but not expert botanical realism. Petal contours can be refined in a later lesson if Owner requests.
- 🟡 No Grandpa/Grandma field execution, marketing test or external accessibility review claimed.

## Exact file hashes (SHA-256)

- Source `WunderKinder_Lesson_004.py`: `50993e39e981400ea69eddce3858edab93bbddc29d588c3f2127dc27f2237d66`
- Preview PNG: `1e2b23881a8e8cda717342061a4bcc1ba6eb893600f990cb63ec8b144b7faa23`
- Transparent PNG: `1bf68d0e94ac345a6aa45830d5b8643d9cba1921dc326e2cb4b62b982e89a425`
- SVG: `6be469b323e3d8745d491d71b5833acd7884e7a07fdfc9a2a5a6148a04fed6f6`

## Continuity / gates

- Owner's working name **WünderKinder**, artwork choice and branding/legal name registration are still 🟣 HOLD.
- This artifact is **an experimental lesson**, not a canonical deployed product update; no existing GPOS protected source or project repository was mutated.
- No new character authority, Bone, XP or autonomous action was asserted. Gecko/Chameleon not needed for this elementary geometry lesson.
- **Next DM proposal:** Lesson 005, two camomiles of different sizes with foreground/background placement and spacing. Inspect both flowers as distinct subjects, require no unintended intersections and same-seed reproducibility. Owner may choose a different object.

## Reproduction

From a folder containing Lesson 001, Lesson 002 and Lesson 004 Python source:

```bash
python WunderKinder_Lesson_004.py --seed 20261104 --petals 12 --output-dir OUTPUT_FOLDER
```

The renderer itself needs Python standard library only; its built-in verification step uses Pillow to decode/check PNG files. A Python environment without Pillow cannot complete the *verification harness* unchanged. Do not claim the drawing engine relies on Pillow to produce the artwork.

## 🦴 BONE WATCH / MINING FINDINGS

Candidate: a small read-only geometry core can be extended with original new primitives (rotated ellipses) while protecting predecessor lesson hashes. Candidate for deduplication/appraisal, not awarded Bone or XP. Larger lesson: distinguish procedural learned-in-code drawing capabilities from statistical model training. 
