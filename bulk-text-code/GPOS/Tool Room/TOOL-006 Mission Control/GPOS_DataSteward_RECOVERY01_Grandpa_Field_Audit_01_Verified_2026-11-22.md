# GPOS Data Steward RECOVERY01 — Grandpa baseline audit JSON verified

**Date:** 2026-11-22, America/Toronto. **Home:** existing `/GPOS/Tool Room/TOOL-006 Mission Control/`. **Classification:** incremental field evidence, not a replacement for Data Steward CURRENT or P02. No source change or app update.

## Observed evidence
- Owner uploaded the actual Windows-generated output `01_baseline_clean_373_21109_audit.json` following a screenshot showing the CMD/Windows audit complete. This establishes one Windows execution with generated report, not a Windows stress test or export qualification.
- JSON parsing PASSED; `schema=gpos/data-steward-recovery01/report/1`; `version=DataSteward-RECOVERY01-2026-11-21`; `mode=audit`, `source_format=csv`.
- `input_file=C:\Users\GPOS\Desktop\DATA STEWARD\R01\practice\01_baseline_clean.csv` (as represented within report, see raw attachment for exact Windows spelling).
- 3 `data_rows`, 6 `columns`, zero `issues`, `proposed_trims=0`, `applied_trims=0`, `formula_guards=0`.
- Independently opened the original distributed `01_baseline_clean.csv`; confirmed exactly three non-header CSV records and six columns. Its SHA-256 matches the report's `input_sha256` exactly.
- **Scope verdict:** 🟢 PASS_BOUNDED for Windows baseline audit/result match. 🟡 Not yet independently verified original file unchanged on Grandpa after test, exports, dirty testcases, long Windows runtime, handling timeouts or client reports.

## Usability defect identified
- The generated report's static `limitations` array includes `No native Windows device result, no C LIGHT integration` even though this report was actually generated on Grandpa. Separate `C LIGHT integration` remains false/Owner-protected, but the first clause is now misleading in post-field context. Fix wording as a source change in next controlled revision with output regression checks; **do not alter original RECOVERY01 source/EXE without scoped work**.
- The console launcher's separate previously documented `Finished` false-success label remains an open issue. Actual JSON content passed here; launcher message is not success proof.

## Next smallest field action
Run export option 2 for clean baseline with `START_HERE_WINDOWS.cmd`, then provide the resulting exported CSV plus JSON report. Compare both to input, check original unchanged and report provenance. Do not start C LIGHT UI design or pay-client release.

## Marusya continuity
KEEP RECOVERY01 source and 13 practice file set. KEEP original RC04/P02 source missing. NEW: one independently validated Grandpa report and input hash. OPEN: exports, duration/stability, client-facing explanations/ledger, report limitation text, launcher false-positive wording. Protect originals; no Bones/XP automatically awarded.
