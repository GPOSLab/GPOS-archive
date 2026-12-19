# 📝 Marusya — Data Steward FIX10 native Grandpa normal-export field checkpoint — 2026-11-22

**Existing CURRENT home:** GPOS Library / GPOS / Tool Room / TOOL-006 Mission Control. Additive to FIX10 build/QA09 field receipt. Evidence of the actual Grandpa Windows run, not customer release. No modification of R02, R03 or 🟣 frozen Green Grid v3.

## Job and observed result
- User-run native Windows FIX10 option **5** (export CSV + Green Grid XLSX + approved trim) on bundled `practice/13_dirty_pub_orders.csv` with user console screenshot and six exact output files submitted.
- JSON version: `DataSteward-RECOVERY03-FIX10-2026-11-22`, outcome: **`EXPORTED`**, mode `export`, `data_rows=13`, `columns=7`, `changed_cells=3`, `corrections=2`, `review_required=9`, `applied_trims=2`, `formula_guards=1`.
- Windows console says **SUCCESS for this job only**, with all six output destinations. Screenshot provided; cropped evidence in archive. Native Excel GUI not displayed.
- Input SHA **`f8e06fd9e41b73e90d70e3d6c712e303ddae63ee307166a803300ce0e58d943a`** matches the known untouched fixture in the packaged FIX10 Windows kit. This verifies reported source identity; Grandpa's source file mutability was not separately monitored.
- All **five** output file SHA-256 hashes (clean CSV, XLSX, changes CSV, review CSV, summary TXT) independently match JSON. JSON upload SHA: `23a0fb6a86ede24d62b3daa2bbe92b0c60158b7fe8e65b9ff5d14102b1481c80`.
- Actual cleaned CSV vs original practice CSV: **exactly 3 different cells, precisely matching all 3 report ledger entries**: row 2 `customer_name`, row 9 `customer_name`, row 10 `notes` (formula-text guard). No other data change; 13 rows x 7 columns retained.
- Cleaned CSV SHA **`0cdf7390edd51c9513b9daea8149263970bfe730f15a66048a136f9dd8a8e2a1`** matches the older R03 known-good practice export; this does NOT mean every R03/FIX10 path is equivalent.
- GreenGrid ZIP structure is intact, with exactly **01 Orders / 02 Needs review / 03 Changes**; 91 of 91 compared order-data cells match the CSV or their documented presentation substitutions (blank ID → visible `MISSING`, formula-like note → explanatory display). Review tab has 9 findings and Changes tab has 3 entries.
- Green Grid master SHA **`3d33fe7aff7c3db2e9f747bf88662cbee3da04ddf7f54054538f656afc71a0b0`**, byte-identical XML for **styles, theme and workbook sheet structure** vs frozen master. Presentation remains 🟣 LIQUID NITROGEN. This is not an independent Microsoft Excel on-screen rendering test.
- Duplicate `0006` remains, exact unrounded decimal strings remain, missing id/amount remain missing in CSV. 9 review issues remain open; export does **not** certify cleaned customer data.

## Judgments / next precise gate
**GPOS OPINION 🟢 GREEN:** FIX10 has a successful normal-path Windows field run, with independently reconciled source, reports, output bytes and frozen workbook structure. Its separate QA09 Windows **HOLD** detection is documented in previous checkpoint.

**DM OPINION 🟢 GREEN scoped / 🟡 YELLOW for release:** Agree; regression check passed against expected practice results and no observed output corruption. Native Excel layout rendering, customer consent provenance, formula-text safety in downstream applications, wider hostile inputs and release evidence remain unqualified.

**🟠 Commercial release restricted, 🟣 frozen design and original code protected.** Do not silently promote to sale/customer service. **Next smallest step:** if desktop Excel or compatible viewer actually available, manually open this generated `_GreenGrid.xlsx` read-only and visually inspect all three tabs (especially narrow/wide columns, label text, and preservation of leading-zero IDs), with no template edits. No need to rerun export or QA09.

## Evidence custody
- Full native-field evidence ZIP: `GPOS_DataSteward_FIX10_Grandpa_Normal_Field_Evidence_2026-11-22.zip` SHA-256 `6144609ac3fad65bb8358eb54a7bc070bc846631c6ed9794a8826a7ea9b84d7c`. Contains all six raw uploaded output files, a file-hash + postcondition JSON manifest, and a cropped console screenshot for provenance.
- Evidence manifest: `GPOS_DataSteward_FIX10_Grandpa_Normal_Field_Manifest_2026-11-22.json` SHA-256 `f7558a75946a0ccb4ce005131abfa4c523fbb93623208df9c24180a20dc5630c`.
- This Marusya checkpoint SHA-256 must be independently calculated after write; it cannot self-embed its own hash.
- GPOS Library upload/readback status **PENDING** until observed, not implied by file creation.

## 🦴 BONE WATCH / MINING FINDINGS
- Evidence-backed candidate operational practice: treat **safe refusal (HOLD)** and **normal success (EXPORTED)** as two independent native acceptance postconditions; compare the actual exported CSV cell-by-cell against the source fixture and ledger, plus exact hashes and frozen XLSX structure. This is a reusable QA *candidate* for Dobby / Gertruda / Bone Smuggler dedupe/appraisal, **not** a newly approved Bone or XP.
