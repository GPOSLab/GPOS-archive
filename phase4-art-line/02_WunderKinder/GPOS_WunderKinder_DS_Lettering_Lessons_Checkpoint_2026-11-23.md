# GPOS WünderKinder — D/S lettering lessons and continuity checkpoint
Date: 2026-11-23. Status: local evidence package, NOT installed in permanent Library or WünderKinder runtime; Owner review pending.

## Scope and authority
Existing WünderKinder/Art School, Marge, Material Factory and UI Forge production route; no new factory. No Image Creator for GPOS artwork. SVG/Bézier native construction and direct in-chat PNG previews. Owner is final approval gate. All studies are candidates unless expressly approved. This checkpoint is a human-readable extraction of the current design conversation, not evidence of autonomous learning.

## Current state
- D: `GPOS_D_Vertical_Matched_Bowl_Refinement06_CANDIDATE.svg` is the Owner-preferred comparison candidate. Medium-weight emerald body, existing normal ears, restrained lighting. The bowl engraving of Refinement 04 is specifically Owner-frozen in design intent; later candidates must preserve its curvature, placement, width variation and taper. Vertical engraving 06 is quieter, with subtle terminals; Owner likes that the bowl draws attention rather than the leg. Full D and small-size performance NOT final-approved.
- S: protected source geometry from 21U; `GPOS_S_21U_Medium_Weight_Study01_CANDIDATE.svg` is a heavier derivative, but its lower terminal became bulbous. `GPOS_S_Typographic_Study02_CANDIDATE.svg` is a rejected/unapproved exploration: oversized curls, horizontal middle, not typographic enough. Need medium-weight *typeset* S with controlled spine and bowls, retaining distinctive source swiggles. No changes to protected original.
- Next: new S study based closely on source 21U, compare against D06 at matched cap height and real header/icon sizes. No library freeze or real device print qualification claimed.

## D evolution — actual lessons
1. Study 08 / early vector: enlarging raster S caused pixelation; reconstruct from original Bézier source, preserve source and provenance. Vector sharpness is separate from small-size legibility.
2. D satin lighting: gradients and effects distracted from shape. Restrained emerald body; use dark recessed contrast, at most a hairline tonal edge, no shiny/glowing finish.
3. D engraved bowl: owner sketch was placement reference, not replacement glyph. Preserve original silhouette and ears. Place groove in middle of *stroke thickness*, not hugging inner boundary. Follow bowl nearly top-to-bottom.
4. Roman-cut approach: a variable-width incised groove with fuller middle and knife-tapered ends better suggests stone carving than uniform decorative stripe. This is technique inspiration, not Roman font replacement.
5. D02: extend vertical groove toward stroke junctions, preserve little transverse end cuts. D03: position terminal cuts nearer horizontal stroke centres; avoid crowding top/bottom.
6. D04: small extension of upper/lower bowl engraving ends improved continuity. Owner explicitly accepted/froze the bowl engraving. This is the locked bowl baseline for D05/D06.
7. D05: tapered vertical ends were more elegant but too blade-like/strong versus bowl. D06: narrower, quieter vertical incision better supports bowl; possible reduced visibility at small sizes, still untested.
8. Normal ears retained; pointed ears explored in discussion but rejected as current direction. Medium weight accepted; do not thin D merely to match S.
9. 7% Golden Rule means small, testable improvements, NOT mandatory 7% geometry changes. Isolate each change, retain previous candidate and rollback.

## S lessons
1. Original 21U source curves and distinctive upper/lower swiggles must remain recoverable and protected.
2. Uniform stroke expansion adds weight but can close curls or produce bulbous terminals; refine body and tips separately.
3. Weight is not typography. To look typeset beside D, S needs controlled bowls, spine, cap-height balance and intentional terminals, not a loose handwritten centreline.
4. S Study02 overcorrected into an ornamental flourish. Reject as final; preserve as negative evidence. Avoid inventing a replacement S without source comparison.
5. Shared family comes from optical weight, emerald colour, proportion and finish; S need not copy D engraving.

## QA and handoff
- Compare protected baseline and derivative side-by-side; large and actual document-header sizes, plus black-and-white and small icon if appropriate.
- Check D groove centred in material; bowl frozen; upright visible but subordinate; ears unchanged. Check S curls open, tips elegant, typed appearance, no distortion.
- Keep SVG source, transparent PNG, direct light preview, provenance and Owner approval state for each approved alphabet glyph; candidates separate from approved masters.
- Prior direct preview failure from empty AsyncImage query: use actual PNG opened and displayed with PIL/IPython; do not claim preview passed unless rendered.
- No fake test results, character autonomous execution, Bones, XP, automatic training or permanent sync.

## Evidence manifest
This package includes local SVG/PNG files found in the current container. File hashes in manifest are SHA-256 for identity, not proof of design correctness. Earlier stages may have additional sources elsewhere; package is not claimed exhaustive.

## Marusya handoff
Current: D06 retained as comparison; D04 bowl protected; S source protected; S02 rejected. Next Owner gate: source-based typographic S refinement and real-size DS comparison. Need to deposit checkpoint into EXISTING WünderKinder Library home `/GPOS/WunderKinder/` after verifying permissions and destination; do not assume local file is already durable.

## Bone Watch (candidate findings, no XP)
- Preserve immutable approved subgeometry across variants.
- Incised groove design needs placement, taper and optical-size checks independent of vector resolution.
- Uniform thickening can harm terminal quality; typographic structure requires independent correction.
- Distinguish lesson *recorded in a file* from lesson *installed/qualified in executable learning runtime*.
