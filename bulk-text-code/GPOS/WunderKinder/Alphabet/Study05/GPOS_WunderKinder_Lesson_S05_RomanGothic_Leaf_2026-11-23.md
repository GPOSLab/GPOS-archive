# GPOS / WünderKinder — S Study 05: Roman/Gothic skeleton + leaf-waist engraving

**Checkpoint:** 2026-11-23  |  **Status:** 🟡 ISOLATED CANDIDATE; no Owner artwork acceptance; no master overwrite, release, model retraining or automatic runtime installation.

## Why the design changed

Owner drew an S and a D on yellow paper to clarify the intent. The original 21U/S03 S possessed attractive comic/calligraphic circular inward curls, but it did not belong comfortably beside the architectural emerald Roman-cut D06. The task is not to thicken a cartoon shape or paste D's ears on it. **Keep the S skeleton, reconstruct the silhouette in a predominantly Roman with subtle Gothic-cut terminal style.** The middle of S is to be fuller like a leaf/blade, narrowing towards the ends; engraving belongs in the strong middle. Endpoints can be reinterpretations of the curls rather than exact copies.

## Protected sources

- `GPOS_S_Typographic_Anatomy_Study03_CANDIDATE.svg` — immediate original-S comparison source; earlier 21U original is independent and remains untouched.
- `GPOS_D_Vertical_Matched_Bowl_Refinement06_CANDIDATE.svg` — D family reference; the D04 bowl engraving rule is protected. D06 stays a comparison candidate, not an approved alphabet master.
- `image-1795477918721.jpg` — Owner's hand sketch as design reference; no assumption that its geometry is the desired final outline.
- Previous S04 overlay-stripe method is **rejected**; do not overlay a second thick stroke.

## Executed source-level study (actual)

- `GPOS_WunderKinder_S_Study05_RomanGothic_Leaf_Construct.py` is a self-contained deterministic Python vector drawing script, not a learning-model update.
- Constructed an open S centerline from ten editable cubic Bézier arcs carrying a compact upper turn, restrained cross-body, lower turn and inner terminal.
- **One closed integrated silhouette** is computed by sampling the spline, obtaining normals and offsetting both sides according to a smooth, variable full-width profile. Weight is narrow near both terminal tips and reaches ~36 viewBox units through the central leaf-like waist. No separate stroke overlays or detached strips.
- A second *separate geometry element* is a subtle tapered recessed central groove drawn within the strong middle of the letter, along the same Bézier skeleton. It tapers to fine ends, similar in intent to D06 bowl engraving. A faint side edge helps simulate cutting without turning into extra ornament.
- Chisel-cut asymmetry at terminal edges is deliberately small. Full gothic spikes and literal pasted-on D serifs are excluded.
- Emerald fill `#176047`, near-D dark groove `#0e4937`; light paper ground only in preview.

## Observed checks and limits

- Local source generation completed and produced true editable SVG and PNG renders.
- Script geometry check reported one *valid* closed polygon outline (`shapely.is_valid=true`); manual visual inspection showed no detached weight strips, no collapsed counters, and a recognisable S.
- D06 source was **read only**, not modified; both parent SHA-256 hashes recorded in `GPOS_S_Study05_RomanGothic_Construction_Receipt.json`.
- PDF made by SVG-to-PDF vector conversion: **2 pages**, rendered with local PDF renderer; PyMuPDF reported **0 embedded raster images on either page**. Page 2 demonstrates cap-size tests 100/52/34/24 pt. PDF has vector artwork in all four examples.
- Optical caveat: the fine engraving becomes difficult to see at 34/24 pt; at 52 pt it is faint. This is a size/contrast design issue, not PDF failure. Future optical-size variant may use a slightly broader shallow groove if Owner requests it.
- Aesthetic qualification pending: compared to D06, the S still carries significant lively flourishes. This is a first reconstructed study, not a proven matched alphabet.

## Deliverables

- `GPOS_S_RomanGothic_Leaf_Study05_CANDIDATE.svg` — editable vector master **candidate**.
- `GPOS_S_RomanGothic_Leaf_Study05_CANDIDATE.png` — transparent rendered comparison.
- `GPOS_S_Study05_RomanGothic_Leaf_Light_Preview.png` — S03/S05/D06 visual QA.
- `GPOS_S_Study05_RomanGothic_D06_Vector_PDF_Proof.pdf` — two-page vector proof.
- `GPOS_WunderKinder_S_Study05_RomanGothic_Leaf_Construct.py`, `GPOS_WunderKinder_S05_PDF_Proof_Generator.py` — reproducible code.
- `GPOS_S_Study05_RomanGothic_Construction_Receipt.json` — parent hashes and geometry/identity truth record.

## WünderKinder transferable lesson candidate

**Form-family reconstruction is not an outline thickening.** Preserve a recognisable glyph skeleton and rebuild the outer geometry with controlled variable width, compatible chisel-cut terminals, and a groove derived from the same centerline. Assess with the reference sibling and actual PDF/print sizes. A source-backed version is reusable in other letters once separately qualified. **No Bone or XP awarded.**

## Roles and handoff

- **Owner:** judges whether S05 is an improvement and gives the next artistic direction. No final approval presumed.
- **Marge / WünderKinder craft (analysis, not autonomous executions):** maintain Roman architectural language with only restrained Gothic character; use original skeletal structure.
- **Jerry:** separate successful PDF vector export from the still-open small-size engraving legibility; prevent false family approval.
- **Marusya:** retain the S05 candidate without superseding the original 21U/S03 or the D06 reference.
- **Bone mining:** collect the source-level leaf-waist, terminal and optical-size technique for later appraisal; no minted Bone/XP.

**Next:** Owner views S05 comparison and PDF size proof. Only if useful, refine the middle and terminal cut geometry from this isolated source. Never replace the protected originals without explicit approval.
