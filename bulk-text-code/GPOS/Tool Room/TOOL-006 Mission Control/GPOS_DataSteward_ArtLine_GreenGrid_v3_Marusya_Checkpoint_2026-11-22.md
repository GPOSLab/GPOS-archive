# GPOS — Data Steward Green Grid v3 / Art Line candidate — Marusya checkpoint
Date: 2026-11-22
Parent: existing Data Steward / TOOL-006 Mission Control. This is an additive customer-presentation EXPERIMENT, not a replacement factory and not a RECOVERY02 engine modification.

## Owner feedback and actual revision
- Owner preferred compact, green fine-border grid (v2), and requested next corrections: ID column too wide, row 14 in Orders too tall, all Changes data rows too tall, column headings including ID/Customer/Email centered, Attention column color TEXT only, not shaded fills; preserve Attention as last column.
- Current candidate: `GPOS_DataSteward_ArtLine_GreenGrid_v3_Compact_2026-11-22.xlsx` created as a separate file from retained v2, using `artifact_tool` XLSX import/edit/export.
- Orders ID column width 9 -> 7.2 character units. Header row centered in all three tabs. Business data retains sensible ID center, text left, amounts right alignment.
- Orders row 14 36 -> 22 points; row 11 remains 32 points because its note genuinely has two lines; row 13 22.
- Changes sheet body rows 2-4 40 -> 23 points; supporting display text abbreviated only in this presentation workbook, not in source ledger.
- Attention status cells throughout tabs are white/neutral with colored font, no colored status fills. Thin pale-green borders from v2 retained.
- Casey Kim's source ID is truly empty. Display-only red `MISSING` replaces blank in this visual experiment; **not** an invented sequential ID `0012`, **not** a change to original CSV. Workbook has an explanatory footnote; exact records remain in RECOVERY02 evidence.
- One formula-like source note is represented by illustrative URL in the Orders presentation experiment; its actual formula evidence stays in JSON and untouched CSV. Do not market presentation mockup as exact raw data replacement.

## Verification and open gates
- `artifact_tool` readback confirms sheets `01 Orders`, `02 Needs review`, `03 Changes`; data rows/orders and review issues retained; no workbook formulas; intended row heights 22/32 and 23 on changes.
- XML inspection of XLSX confirms original `0001`, `19.50` and long exact decimal are stored as Excel STRINGS, not floats. **Important seam:** chat spreadsheet renderer displays some strings as `1`, `19.5` or scientific notation. Do not confuse its visualization with XLSX stored data; native Grandpa Excel/compatible viewer proof remains open.
- Source-author-coded workbook: qualified Marge/Jenny/UI Forge geometry methods APPLIED_IN_CHAT, **original UI Forge/Ad Forge engine NOT EXECUTED**. Ad Forge not applicable.
- C LIGHT LIQUID NITROGEN design freeze intact. RECOVERY02 executable/source and all protected originals untouched. No deployment, installed app or customer release.
- Owner aesthetic acceptance remains pending; final color mapping remains a PROPOSAL pending authoritative original color-code recovery.

## Next precise step
Owner opens v3 workbook (preferably native Excel/compatible spreadsheet on Grandpa), checks compactness/column fit and visible leading-zero/precision behavior; marks KEEP/CHANGE; no automatic adoption into Data Steward exports without a separate approval and tested integration.

## Reusable candidate
- Presentation QA: test exact underlying strings AND target viewer display; fix gratuitous forced row heights, cap ID width to actual data, avoid colored full-cell attention blocks when Owner prefers text-only status; validate actual input blanks without inventing IDs.
- No invented Bones, XP or release PASS.
