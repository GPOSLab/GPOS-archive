# GPOS Data Steward — Alignment Lab / Marusya checkpoint

Date: 2026-11-22 (America/Toronto). Mode: owner-authorized visual presentation experiment only; no rebuild, deployments, production status promotion or C LIGHT modification.

## Current experiment

File: `GPOS_DataSteward_Alignment_Lab_3_Variants_2026-11-22.xlsx`
SHA-256: `e13c1cdde60faab72261fca5b03a180749a68b945442d064659e237b36493628`.
Derived from real Grandpa RECOVERY02 Field05 evidence ZIP: `grandpa_actual/13_dirty_pub_orders_4975_24821_trim_approved.csv` and `_needs_review.csv`.
Underlying RECOVERY02 cleaned CSV SHA-256: `0cdf7390edd51c9513b9daea8149263970bfe730f15a66048a136f9dd8a8e2a1`.

Three alternative data-display styles: `A_Balanced`, `B_Accountant`, `C_Easy_Read`; two review-queue styles: `Review_A_Clear`, `Review_B_Compact`; one `START_HERE_COMPARE` comparison tab. Variations in numeric/text alignment, widths, whitespace, wrapping and status emphasis. Excel **text** format for identifiers and exact decimal values; no conversions, rounding, deletion or live engine modifications.

Verification: direct XLSX XML inspection verified 91 displayed values on EACH of the three data sheets (one explicitly labelled formula-like cell), and 45 displayed values on EACH review sheet; 0 mismatches; no worksheet formulas. Provenance retains exact source CSV separately. Formula-like note in the experimental XLSX is intentionally labelled `GUARDED AS TEXT (display): ...` to avoid representational ambiguity; it is **not** byte-identical to the CSV in that one display cell. It must not be passed off as client output or used to claim downstream formula safety.

Caution: standalone manually formatted XLSX mockup, **NOT** output produced by the current Go engine; native XLSX formatting remains unimplemented and unqualified. Workbook rendering may not faithfully show leading zeros/decimal tails even when stored XML text is correct; inspect stored values in target apps before accepting display. No customer formatting standard selected yet; final choice is Owner gate.

## Candidate learnings (not official Bones or XP)

- Presentation acceptance must be separate from safe-data acceptance.
- Do not infer preservation of leading zeros/precision from a preview renderer alone; verify XLSX cell types and values.
- Long review reason fields need wrapping and adequate widths; statuses should have distinctive alignment or restrained visual emphasis.

## Next action

Owner opens workbook on Grandpa, examines `START_HERE_COMPARE`, full `A/B/C` tabs and `Review_A/B` tabs, chooses or mixes the best alignments. Carry preferred choice to an engineering specification only after Owner GO. Preserve original RECOVERY01 and RECOVERY02 source/release packages and C LIGHT freeze.
