# GPOS / WünderKinder Art School — S08 sculpted-leaf micro-smoothing

**2026-11-23 America/Toronto · Existing WünderKinder / Alphabet / Art School**  
**Status:** locally drawn and QA-checked **CANDIDATE; Owner aesthetic approval OPEN.**

## Owner intent / source admission

Owner liked **S07B**, including matching upper/lower chisels, curved engraving and a fine V-cut facet, but identified **unevenness in the middle**. Owner authorized one bounded refinement: smoother progression from the upper shoulder into a leaf-shaped thick middle, and from that belly into the lower shoulder. Keep S07B as the protected rollback and D06 as untouched reference. No external image generator.

Source read in this run: `GPOS_S_ArtSchool_S07B_CarvedLeaf_CANDIDATE.svg` (SHA-256 `452c10c1fa6fc9b5b4e6ee1682ca38bf6468c3fee2e82b9692901b815dcfd859`). Other checked protected source files: `GPOS_S_RomanGothic_Leaf_Study05_CANDIDATE.svg` (SHA-256 `48fcc2ed6f4fdb33e637ad718c863498f5bd5868a593e698181f06f96a2d3dee`) and `GPOS_D_Vertical_Matched_Bowl_Refinement06_CANDIDATE.svg` (SHA-256 `7e06fd2cb5bfec6f5e3d4ab6583ee2f10b049460adf94802fdd7d8d6ec76e06d`).

## Actual Art Fairy / Marge / WünderKinder method applied in chat

1. **One obstruction:** The varying pressure of the S07B central leaf gets steep around its entry and exit shoulders. Keep the idea, improve the continuity of thickness.
2. **Source-level derivative:** Reconstruct the integrated left/right contour from the actual S07B sampled SVG polygon and calculate existing centerline and width. Only between 34.2% and 73.5% of arc progress, gently smooth width with a controlled, tapered pressure curve. Preserve centerline exactly; clamp changes to zero outside this window. Rebuild one closed silhouette. No pasted-on strips.
3. **Keep:** Original upper and lower chisel tips, glyph skeleton, central dark engraving and both highlight/return-facet paths **exactly unchanged**; original S07B, S05 and D06 bytes remain unmodified. No new ornament or serif.
4. **See:** Show one normalized three-letter comparison, plus matching magnified middle crop. Compare at PDF export as vector.

Source script: `GPOS_WunderKinder_S08_ArtSchool_LeafShoulder_Smoothing.py`. Output source `GPOS_S_ArtSchool_S08_SmoothedLeaf_CANDIDATE.svg`.

## Evidence / qualification limits

- New body outline: **valid closed polygon**; original body valid too.
- Only `s-integrated-roman-gothic-body` SVG layer changed. Three overlay/engraving paths unchanged byte-for-byte in path geometry.
- **Curls/terminals (0–34.2% and 73.5–100% of centerline arc length) unchanged**, as checked against source points.
- Centerline preserved exactly before 0.001 SVG serialization; maximum contour-side displacement 1.175 viewBox units. Maximum full stroke thickness difference 2.349 units (controlled local change).
- Measured width-profile RMS second-derivative roughness decreased from approximately 2847 to 1590 within the evaluated central band. **This is a geometric proxy, NOT proof of artistic preference.**
- Valid PNG decode 840×1074; SVG parsed.
- Two independent script process runs yielded identical SVG/PNG SHA-256 outputs (reproducibility).
- Vector PDF exported, rendered through PDF toolchain and visually inspected; **0 embedded raster images**, 1 page. Does not prove fine engraving will remain clearly visible at tiny logo sizes; that is still an optical-size limitation.
- Owner visual approval and application integration remain open. No independent autonomous Fairy or Grandpa engine was dispatched.

## Current hierarchy / next human gate

**KEEP:** S07B is Owner-liked baseline; S05 foundational S reconstruction; D06 unchanged reference.  
**NEW:** S08 local contour-only test; archive separately.  
**REJECT:** Claims that automatic machine training, a new character perk, or universal lesson installation occurred.  
**OPEN:** Owner judges whether smoothing is a meaningful visual improvement. If yes, accept S08 as new leading candidate, otherwise revert to S07B. No official alphabet master freeze / release / app integration implied.

## Reusable technique — candidate for appraisal

For a variable-width carved glyph, preserve centerline + protected terminals, adjust **normal-direction leaf pressure** only within a smooth clamped local span; test silhouette validity, layer hashes, visual macro and real PDF. Avoid thickening overlays and overcorrecting character. A geometric reduction in width roughness is useful evidence, not substitute for optical quality.

**Dobby/Gertruda/Bone Smuggler:** finding captured pending appraisal. No Bone or XP issued.
