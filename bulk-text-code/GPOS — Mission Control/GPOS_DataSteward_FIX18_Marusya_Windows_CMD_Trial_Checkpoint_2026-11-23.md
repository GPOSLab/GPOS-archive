# GPOS Data Steward — FIX18 Windows CMD trial / Marusya checkpoint

**Date:** 2026-11-23  |  **Home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`  |  **Status:** 🟡 isolated native field candidate, not deployed/released.

## Current practical meaning

Owner expected a new Windows CMD program that generates the accepted FIX17 four-tab workbooks, rather than merely downloading standalone XLSX examples. The existing FIX14 Go engine and Windows menu were recovered from actual project files. A distinct FIX18 trial binary, CMD launcher, practice data, approved visual references and source branch were built **beside** the original; no protected parent altered.

## Evidence

- Local Go `go test ./...` and `go vet ./...`: PASS.
- Windows PE x64 crossbuild: `DataSteward_RECOVERY03_FIX18_win64.exe`, SHA-256 `158b3f626cca582ed8313da110e536d1cb8e5d9b6b54d6108ea8740382f151f3`. Native Windows execution: **NOT RUN**.
- FIX17 pub template SHA-256: `46eb76bf8ce53989df170e57fd046fba86f112e45900d47c1ebe2995e1390d70`. Template pinned in source and runtime.
- 13-order pub local CLI export: 13 records; 9 review findings; 3 logged changes (2 trims + 1 formula guard). Workbook 4 tabs, exact cell values and approved sheet geometry match FIX17.
- 14-line historical retail local CLI export: 14 records, 4 logged changes; workbook 4 tabs; source-facing cell values match FIX17. Only two additional approved horizontal-indent styles on last row D15/G15 compared to the preview; widths/heights/values match.
- Refusal QA09: `POST_TRIM_DUPLICATE_ID`, exit 3, HOLD report only; 0 applied trims, 0 changed cells, no cleaned XLSX/CSV output.
- XLSX output packages validated as well-formed XML in all four tabs; no Excel formula nodes, macro binaries, or external workbook links.

## Protection and gates

- FIX14 source, FIX17 approved presentation files and prior FIX010/011 remain untouched.
- Existing engine business rules, menu options, CSV/JSON contracts and explicit HOLD semantics preserved.
- Engine protocol version intentionally remains FIX12. FIX18 identifies packaging/presentation integration, **not a newly qualified engine protocol**.
- Native Grandpa CMD and Excel test **PENDING**, evidence servant Windows qualification **not claimed**, independent release/security and customer legal approval **HOLD**.
- Commercial release, signing and install **not approved**. Use only bundled non-customer practice data.

## Next step

Owner extracts the Windows trial ZIP to a new `FIX018` folder and double-clicks `START_HERE_WINDOWS.cmd`, selects `5`, then opens new output `_GreenGrid.xlsx` in Microsoft Excel and returns it with matching `_report.json`. No old installation touched.

## 🦴 BONE WATCH / MINING FINDINGS

Candidate: syntax-level Go unit tests passed while independent XML parsing caught an undeclared prefix in newly generated XLSX; fixed before release packaging. Keep an independent OOXML integrity gate on every new template integration. No award/XP.
