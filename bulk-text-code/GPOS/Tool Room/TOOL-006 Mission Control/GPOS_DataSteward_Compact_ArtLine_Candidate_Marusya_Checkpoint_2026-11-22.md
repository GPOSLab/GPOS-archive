# GPOS Data Steward — compact customer layout candidate, 2026-11-22

**STATUS:** AUTHOR-DRAFT / isolated visual experiment / OWNER REVIEW PENDING.
**Scope:** Spreadsheet presentation only. **NOT** RECOVERY02 engine, native release, C LIGHT design change, source update, or customer certification.

## Owner critique captured
- Large Data Steward banner and intro paragraphs dominate customer sheet and cause fat/tall rows.
- Widths should be tight but allow a little breathing room; row heights should not be inflated to auto-fit maximum content everywhere.
- Branding is tiny in an unobtrusive bottom corner, not occupying first rows.
- Alignment: IDs centred/preserved as text; amounts right; names, email, notes left; business status and currency centred.
- Color must communicate triage, not decoration. Original earlier Data Steward exact approved color scheme was NOT verified in accessible current sources. Do not call candidate mapping canon.
- Review queue sorted by derived visual attention, always showing source CSV row and exact issue codes. Never imply automated correction of unresolved issues.

## Actual artifact
- `GPOS_DataSteward_Compact_Customer_Layout_ArtLine_Candidate_2026-11-22.xlsx` SHA256 `38abb96c4f3a25a77c75bcacd4723b6401848331da55329179bca1bc212f8394`
- `GPOS_DataSteward_Compact_ArtLine_TrueText_Preview_2026-11-22.png` SHA256 `ae059428bf0c2502866af9fa1fba208e19cb64b6d74d0bfc5fdcc69ce34b7a54`
- Cleaned R02 Grandpa CSV used as source (unmodified), SHA256 `0cdf7390edd51c9513b9daea8149263970bfe730f15a66048a136f9dd8a8e2a1`
- Workbook sheets: `01 Orders` (13 data records + visual attention), `02 Needs review` (9 findings), `03 Changes` (3 actions).
- Candidate visual severity: red ACTION (missing/duplicate IDs, missing amount); orange CAUTION (nonstandard money, guarded formula); yellow REVIEW (precision tails); green NO FLAG (no issue detected by current checks, *not* general data certification).
- Actual business status column kept distinct from visual risk.
- Output workbook stores IDs and amounts as strings; 90 exact cell-text matches; one formula-like note intentionally prefixed `TEXT ONLY: ` in spreadsheet preview. Original CSV unchanged; exact original and final values kept in R02 JSON report.
- XLSX contents checked for zero formula tags, 13 orders, 9 review rows and 3 change records.
- A generic spreadsheet preview renderer can display numeric-looking text stripped of leading/trailing zeros despite OOXML storing exact text. Code-authored PNG preview displays exact strings and is explicitly a visual mockup, not native Excel evidence.
- Target: bounded columns, body rows about 24pt, only multi-line/long-precision rows taller, no oversized brand banner.
- Source-authored using spreadsheet tooling and Marge/Jenny + Jerry/Kolobok design and QA methods. **Original UI Forge / Ad Forge / Blue Dragon engines NOT executed.** Ad Forge is not applicable to customer data sheets.
- No additional paid services, installation, deployments, original source writes, or customer delivery.

## Owner gate
Owner to judge visual quality on Grandpa (prefer native Excel; browser previews may coerce numeric-looking text). If accepted, keep presentation-only spec for later engineering handoff. Do NOT silently implement in RECOVERY02 or thaw frozen C LIGHT.

## Bone Watch
Candidate: readable spreadsheet export is its own qualification axis independent of validated CSV correctness; machine-coded priorities must not be silently promoted to business truth. No Bone/XP awarded.
