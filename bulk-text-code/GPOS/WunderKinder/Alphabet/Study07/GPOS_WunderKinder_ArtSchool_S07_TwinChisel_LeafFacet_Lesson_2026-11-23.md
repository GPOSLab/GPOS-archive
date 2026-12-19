# GPOS / WünderKinder Art School — S07 twin-chisel + leaf facet

Date: 2026-11-23 (Toronto). Workstream: existing `/GPOS/WunderKinder/Alphabet/`. **Additive design study, not a new factory or approved master.**

## Owner's CURRENT direction
- Owner likes S05 as the first genuine Roman/Gothic S relative of engraved D06 and explicitly wants it kept.
- Owner likes S06's cleaned lower chisel and requests the **upper curl's end to receive the same deliberate chiseled finish**.
- Owner senses something missing in the already-good central leaf. This does **not** approve arbitrary ornament: test small engraved V-cut relief against unmodified middle.
- D06, S05, S06, original 21U remain protected. No Image Creator or model-generated replacement art.

## Art Fairy teaching lens: one fault at a time
**Diagnosis:** The upper terminal's flat oblique cut differs from the pointed lower S06 chisel. The leaf's central groove currently reads mainly as a dark ink line rather than a shallow carved incision.

**S07A — terminal-only control:** Sample 19 points at each end of the same upper terminal contour and reconstruct both with a single shared tip using smooth cubics. The rest of S06's 1,862 outline points, the lower terminal, central engraving and existing edge highlight are unmodified. Note a first overshot-spike attempt was rejected and a first overrounded candidate was retuned before this retained comparison.

**S07B — optional relief comparison:** Keep S07A's exact silhouette and existing dark engraving. Lift the existing tapered cut-edge highlight to a restrained sage-toned glint and add a thin opposing dark bevel, derived parametrically from the *same* groove centreline. There is no secondary S-shaped decoration or surface sticker.

**Why two studies:** The upper terminal's correctness can be judged separately from a hypothesis about missing leaf detail. We should not let a near-invisible bevel claim credit for improved silhouette.

## Real execution and evidence
- Authored source: `GPOS_WunderKinder_S07_ArtSchool_Chisel_and_Facet_Construct.py` (isolated source-level derivation from S06 SVG).
- New editable candidates: `GPOS_S_ArtSchool_S07A_TopChisel_CANDIDATE.svg`; `GPOS_S_ArtSchool_S07B_CarvedLeaf_CANDIDATE.svg`, each with corresponding transparent PNG.
- Actual comparison artwork: `GPOS_S_ArtSchool_Study07_Light_Preview.png` and `GPOS_S_ArtSchool_Study07_Detail_Plate.png`.
- Vector PDF: `GPOS_S_ArtSchool_Study07_Vector_Proof.pdf`; rendered inspection image `GPOS_S_ArtSchool_Study07_PDF_Render.png`.
- Raw code-run receipt: `GPOS_S_ArtSchool_Study07_Receipt.json` lists input and candidate SHA-256 hashes; do not treat hashes as visual approval.
- Checks: valid integrated polygon; S06 parent, S05 and D06 hashes unchanged; lower/body mid contour exactly same outside upper 36 changed samples; original dark central engraving path unchanged; source parsing and PNG decoding pass; PDF one page and no raster images embedded. These are **local procedural and vector QA**, not physical printed/device acceptance or independent autonomous Art Fairy execution.

## Honest visual appraisal
- S07A is cleaner and closer to the lower chisel, but top and bottom wedges should be judged together by Owner. The first attempted variant produced a small second spur; it was discarded before this retained design.
- S07B's added V-facet is **intentionally very subtle**, clearly more visible enlarged than at document size. It is *one visual hypothesis*, NOT proof that the Owner's 'missing middle detail' has been solved. If it feels like little changed, leave S07A in place and rethink the relief without repainting the letter.
- S06 is the retained baseline for study comparison; S05 remains Owner-kept leading parent. S07A/S07B are visual candidates only.

## Reusable candidate lesson (not runtime-installed)
From an authentic vector parent, refine a typographic chisel terminal by smoothly bringing both outline sides to one deliberate apex, without moving the letter's core; then optionally convert a single dark midrib cut into a physically plausible shallow V-cut using centreline-derived microfacets. Use a control render to distinguish actual geometry improvement from superficial lighting. Inspect magnified terminal and real-size sibling comparison. Never claim the lesson installed into autonomous WünderKinder runtime without a target adapter and verification.

## Crew method status and return
- **Marge** applied in-chat: require Roman-dominant formalism, restrained Gothic terminals and preserved leaf/body.
- **Jenny** applied in-chat: separate terminal-only control from faceting variant, with original-source protection and traceable output files.
- **Art Fairy** teaching lens applied in-chat: one narrow fault→source correction→before/after→evidence record. No independently running painter.
- **Jerry:** watch top cusp for second spike and do not mistake near-invisible microfacet for completed design.
- **Marusya:** KEEP S05/S06/D06/21U; NEW S07A/B separate; NOTHING superseded; HOLD art-master promotion; NEXT Owner comparison then one targeted correction only.
- **Dobby/Gertruda/Bone Smuggler:** candidate lessons captured for appraisal; no Bone/XP minted.
