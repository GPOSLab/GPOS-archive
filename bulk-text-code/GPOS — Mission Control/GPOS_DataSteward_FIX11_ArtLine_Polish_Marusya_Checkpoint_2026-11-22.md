# GPOS Data Steward — FIX11 Art Line Two-Seam Polish — Marusya CURRENT Handoff

**Parent work card:** existing GPOS Data Steward / TOOL-006 Mission Control. **No parallel factory.**  
**Owner action:** explicit `GO` (Nov 22, 2026), immediately following Art Line final opinion: *one surgical polish pass*, exactly two defects, keep 03 Changes.  
**Status:** 🟢 isolated FIX11 built, source regression/negative checks and local rendered workbook PASS; 🟡 actual Grandpa Windows FIX11 viewer acceptance PENDING; 🟠 customer/commercial release RESTRICTED; 🟣 Owner-frozen v3 + C LIGHT remain intact.

## RIGHT MEMORY / protected truth

- Original Owner-frozen `GPOS_DataSteward_ArtLine_GreenGrid_v3_Compact_2026-11-22.xlsx` SHA-256 `3d33fe7aff7c3db2e9f747bf88662cbee3da04ddf7f54054538f656afc71a0b0` unchanged. An original byte-identical copy is also packaged in FIX11 `reference/` and in FIX11 source under `engine/template/GreenGrid_v3_OWNER_FROZEN.xlsx`.
- Last-known-good FIX10 **native Grandpa** safety HOLD and normal 13-order export remain distinct, proven records. FIX10 source ZIP SHA-256 `138d17d6cd3604b98a8d03a48029b87f7d7b9cd9a43f7abe6c68204cf9cdb1fe`; trial kit SHA-256 `d24d448a9cde1bef593390f9d78b7339ea8c24bfc1a9d7e667d1a251f2a60d82`. **Neither modified.** R03 / R02 and C LIGHT likewise untouched.
- FIX11 embeds **a separate derived Art Line candidate** `GreenGrid_v3_ArtLine_Polish_CANDIDATE.xlsx` SHA-256 `b6f25983dc1678f6779f81842f024cbbadb37db372ef54aa62408a5bdf0e28d4`. This candidate is not retroactively the frozen master and does not supersede it pending Owner visual acceptance.

## Exact implemented delta

1. `01 Orders` column D **Amount** source width `25` → derived `18.5` workbook units (~26% narrower). No change to underlying right alignment, preserved text, row count or other widths.
2. `02 Needs review` **Explanation**: source exporter styles `101/102` (non-wrapped) → corresponding existing palette-matched wrap styles `22/27` for that column only. Dynamic row height increases `24 → 40 pt` when explanation >74 characters/newline (`58 pt` >135 characters); shorter rows remain `24 pt`. In actual dirty-pub example only worksheet row 6 **Formula Like Text** changes height 24→40.
3. `03 Changes` **zero modifications**: generated worksheet XML byte-identical to FIX10's previously uploaded native Grandpa output.

No new severity authority, auto-corrections, formula conversion, string rewrite or headers. The distinct executable is `DataSteward_RECOVERY03_FIX11_win64.exe` called by the launcher in a *new* FIX11 trial folder.

## Evidence / proof tiers

**Linux local source:** Go `46/46 PASS` (includes two newly added FIX11 regression assertions), `go vet PASS`; Windows x64 CGO-free executable cross-built; no native Windows FIX11 execution claimed.

**Local functional positive:** FIX11 practice file exported **13 rows, 7 columns, 3 changed cells, 2 approved trims, 1 formula guard, 9 review-required issues**. Cleaned CSV SHA-256 **exactly matches FIX10 known-good `0cdf7390edd51c9513b9daea8149263970bfe730f15a66048a136f9dd8a8e2a1`**. In actual XML diff all Orders worksheet data cells unchanged; all Needs review data cell values unchanged; all `xl/styles.xml` and `xl/theme/theme1.xml` bytes equal to FIX10 generated workbook; 03 Changes XML equal exactly. Only the approved Orders width, Needs review wrap styles/long row height, and routine package metadata differ.

**Local functional negative:** Existing QA09 fixture exports **HOLD** code `POST_TRIM_DUPLICATE_ID`, exit code `3`, zero cleaned CSV, XLSX or companion outputs, only HOLD JSON created. Original dangerous bug remains blocked in FIX11 Linux local test.

**Local viewer preview:** the rendered candidate shows Formula Like Text explanation on two lines fully within the column and narrow Amount with scientific-notation display visible. Viewer = artifact-tool local render, **not the actual Grandpa browser or Microsoft Excel**. Source exact high-precision amount text remains intact even when a viewer abbreviates its visual form.

## Artifacts

- `GPOS_DataSteward_RECOVERY03_FIX11_ArtLine_Polish_Windows_Trial_Kit_2026-11-22.zip` SHA-256 `3f29361be47d9f5f1cde7c23319c97ad31a7128154e6f3d4b2cfa401f4eea465`
- `GPOS_DataSteward_RECOVERY03_FIX11_ArtLine_Polish_Source_and_Evidence_2026-11-22.zip` SHA-256 `0536eb2c2feaf5115219a4330100e1834048685d28fed37e18440c989c91cadb`
- `GPOS_DataSteward_FIX11_13_Pub_Orders_ArtLine_Polish_PREVIEW_2026-11-22.xlsx` SHA-256 `645c8ecaf3b1f0c56276f06485da5af185cd2d0143d77ae71502dec40616cd06`
- `GPOS_DataSteward_FIX11_ArtLine_Polish_Build_Receipt_2026-11-22.json` SHA-256 `fff631741f9ecce215bc17bb49f8fb8b846102888201d8ddf8cfcdc87328ed4b`

## Specialist applied effects (in-chat / tools, not autonomous character runs)

- **Marge** constrained this to Owner-approved visual identity, no redesign. **Jenny** mapped two exact technical deltas and source-stable work order. **UI Forge + Kolobok** quantified width, clipping, wrap and height checks; actual producer path was Go exporter plus authorized spreadsheet tooling, not a claimed native UI Forge worker. **Jerry** separated cosmetic width from mandatory explanation legibility and cut Owner burden to one simple trial. **Mayya/Farnsworth** regression check protected functional and negative outcomes, without claiming independent native Windows execution. **Dobby/Gertruda** verified protected frozen/master/source hashes and kept provenance separated. **Marusya** records current checkpoint, not silent registry overwrite. **Bone Smuggler** candidate learning below.

## Single next Owner-facing step / gate

**Do NOT touch FIX010.** Owner may extract FIX11 Windows Trial Kit to a new folder beside it, run `START_HERE_WINDOWS.cmd`, choose **5** using its bundled default practice file, and inspect `02 Needs review` row 6 and `01 Orders` Amount visually in the newly created output workbook. One screenshot showing the explanation in full is sufficient for the visual judgement; submit JSON and XLSX only if tighter provenance is needed. **Until this happens, FIX11 native viewer proof is not GREEN.** No customer release.

## 🦴 BONE WATCH / MINING FINDINGS

Candidate evidence: source-sheet values and style XML can stay byte-identical while a very small visible geometry seam remains in a real viewer; enforce combined *display-fit* check and data-integrity check for long text. Source: FIX10 Grandpa screenshots and FIX11 local renderer proof. Deduplication/Owner approval/reuse outside this work remain **NOT CLAIMED**. No Bone ID or XP created.
