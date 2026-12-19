# GPOS / Marusya — Data Steward RECOVERY03 source and engineering handoff — 2026-11-22

**Parent:** Existing GPOS Mission Control / TOOL-006 Data Steward work order. No new factory.
**Owner GO:** Connect the RECOVERY02 evidence-first engine to Owner-frozen Green Grid v3 in an isolated candidate; qualify refusal before release.

## What was actually built
- RECOVERY03 standalone Go standard-library engine, Windows x64 cross-built PE32+ command-line EXE; **not executed on Grandpa**.
- Optional `-xlsx-out` produces three-tab workbook by using the exact 8,580-byte Owner-frozen Green Grid v3 original as immutable embedded styling source (SHA `3d33fe7aff7c3db2e9f747bf88662cbee3da04ddf7f54054538f656afc71a0b0`).
- Exact allowed XLSX input schema: `id,customer_name,email,amount,currency,status,notes`. Unsupported schema or ambiguous headers => HOLD, no CSV/XLSX copies. Generic valid files still support the older CSV-only flow.
- Launcher options 1,2,3 keep original flows; option 4 adds XLSX without approved trimming; option 5 adds XLSX with operator-approved trim. Default input 13_dirty_pub_orders.csv.
- No Excel formulas introduced. Preserve IDs/precision as strings; `MISSING` is display-only; formula-like notes are safely replaced with a display explanation, exact originals in JSON/CSV evidence. Existing Green Grid v3 visual approval respected; C LIGHT remains independently frozen.

## Hard evidence and boundaries
- **36/36 Go tests PASS**, Go vet PASS, exact 13 practice-file sweep **13/13 audits PASS, 11/11 valid exports PASS, 2/2 expected HOLD**.
- Dirty-pub clean CSV SHA `0cdf7390edd51c9513b9daea8149263970bfe730f15a66048a136f9dd8a8e2a1` identical to Grandpa's verified R02 result. Workbook independently imported, valid three tabs, no formula nodes, exact underlying string ID and money representation; browser preview is known to visually shorten values.
- Original R02 source package preserved byte-identical, SHA `162fba00ef9f7ba43309f915dcbe347eb8ad5321afd7613e01526cbffefda3f9`; original Green Grid v3 protected reference byte-identical. R01 original nested in R02 source remains protected.
- R03 output has **NOT** been run on native Windows, tested for long uptime, verified in Microsoft Excel or qualified for customers. Art Line original native UI Forge executable was not run; current implementation is an independently authored Go integration with the frozen template.
- Attention colors frozen visually **but historical risk classification rules are unverified**; no commercial certification. Operator trim flag is not authenticated customer approval.

## Custody (additive records, same GPOS Library home)
- `GPOS_DataSteward_RECOVERY03_Windows_Trial_Kit_2026-11-22.zip` SHA `05be797b78da699d93e6d29092feb2e6ea9acfe4b79e6197066d1436efb89bd8`
- `GPOS_DataSteward_RECOVERY03_Source_2026-11-22.zip` SHA `5f0f43051bdb29791bde0f4134b126ff1fa97b797528c0ee83e1e88bb28df375`
- `GPOS_DataSteward_RECOVERY03_ALL_IN_ONE_2026-11-22.zip` SHA `cbf59e0eaff38315e48f7cf2f39e9077664d010c6e09aa281debebf9096afdd7`
- `GPOS_DataSteward_RECOVERY03_Build_Receipt_2026-11-22.json` for hashes and exact claims.

## Next single operator step
On Grandpa extract R03 kit into NEW folder alongside R02, do NOT replace R02. Double-click `START_HERE_WINDOWS.cmd`, choose **5** for default dirty pub, inspect actual `_GreenGrid.xlsx` in a native spreadsheet app and compare to `reference/GreenGrid_v3_FROZEN_DO_NOT_EDIT.xlsx`. Return screenshot of 3 tabs, console status and generated JSON for native qualification. Owner/Spike commercial release gate remains HOLD.

**GPOS:** GREEN scoped local source and tests; YELLOW native Windows; ORANGE professional readiness; PURPLE C LIGHT & Green Grid freeze unchanged.
**Jerry:** do not demand reinstall/programming from Owner; keep default file path correct; don't claim formula security certification.
**Marusya:** this is new candidate state; prior R02 real Grandpa field evidence is still last native Windows PASS. Record only after actual Library write/readback.
**Bone Watch:** candidate reusable immutable-template-plus-preserved-raw-data handoff, no award/XP.
