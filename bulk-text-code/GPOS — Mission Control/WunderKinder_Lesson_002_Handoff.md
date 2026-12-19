# WünderKinder — Lesson 002 | Marusya source-local handoff

**State:** 🟢 11/11 local source-only checks passed; 🟣 product integration and final naming HOLD.  
**Project:** existing GPOS — Mission Control, original WünderKinder image-engine experiment.  
**Source:** `WunderKinder_Lesson_002.py` — SHA256 `9fdf60bd8096e218c894ea4c1e988956e1073a2eeb54187ccd42a8819cbc8ce5`.  
**Code ancestry:** imports only `clamp01`, `distance_to_segment`, `png_chunk` from the recovered `WunderKinder_Lesson_001.py`; no modification of Lesson 001.  
**Image generation:** original authored glyph strokes, circles, Bézier and PNG byte writer; no pretrained model or external image creator.

## Verified in this session
- Exact text **WünderKinder**, including two rounded umlaut dots, is drawn with our OWN stroke glyphs, not a downloaded font.
- Smiley has two circular eyes, a small dash/nose and a clockwise-rotated `:-)`-style U-shaped smile; two ink colours.
- Spacing is **37.0 px**; vertical centring difference is **0.5 px**.
- Canvas is **1500 × 430**, transparent PNG + cream preview PNG + editable geometric SVG.
- Final PNG/SVG hashes repeat identically after a second full run. Two additional configurations (`ocean` and `berry`) were composed/tested in memory only.
- Original Lesson 001 source, its smiley, its receipt, and original logo files had matching SHA256 before and after this work.
- Visual review caught the first candidate smiley sitting low; corrected that defect and added a centring test. Initial render from this lesson is SUPERSEDED by the final files below.

## Final outputs
- `WunderKinder_Lesson_002_Wordmark.png` — SHA256 `a471fef5e3cad7a642ec7916063cc234573271787979d7967da23ec71714f053`
- `WunderKinder_Lesson_002_Preview.png` — SHA256 `a51e5f22a5f10786c1a536317e62c14d268a5f5b54c4a128b781681042931782`
- `WunderKinder_Lesson_002_Wordmark.svg` — SHA256 `a93f1aec751d030726ddf121a1410eec91fbbaefc7a874613239b0344c3bf8e6`
- `WunderKinder_Lesson_002_Receipt.json` — source-local test record (11/11).

## Not proven
No Grandpa/Windows or Grandma/Android run; no production build, learned neural model, protected-design change, brand registration, external source host or commercial viability. Passing source assertions does not prove user acceptance or device quality.

## Next bounded initiative — Lesson 003
Teach WünderKinder **controlled choices**: from one supplied seed and design constraints, vary smile size, colour and position to produce a small, reproducible selection of artwork; retain the original artwork and require actual image inspection. This is deterministic procedural variation, **not AI training**. No installations or protected changes implied.

## Character/specialist contributions
Jenny: rendered shape/geometry; Marge: visual coherence; Jerry: caught vertical misalignment and fixed the test gate; Marusya: this handoff; Dobby/Gertruda/Bone Smuggler: possible reusable bone candidate *visual checks must complement geometry assertions*, not awarded.

**Continuity boundary:** This standalone handoff is created in the conversation workspace. It is NOT claimed to have been promoted to a canonical GPOS repository or memory database. Owner approval remains final at product integration/branding gates.
