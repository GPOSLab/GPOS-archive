# GPOS Data Steward — Client Proof & Runtime Reliability Acceptance

**Recorded:** 2026-11-21 (America/Toronto)  
**Existing home:** `/GPOS/Tool Room/TOOL-006 Mission Control/` (additive Data Steward decision/acceptance checkpoint; NOT replacement CURRENT).  
**Status:** OWNER REQUIREMENT CAPTURED; IMPLEMENTATION AND CUSTOMER ACCEPTANCE NOT PROVEN.  
**Protected:** C LIGHT design LIQUID NITROGEN, original RC04/P02 sources/LKG if rediscovered; no GUI redesign, installation, release, customer files, or changes to RECOVERY01 executable/source in this checkpoint.

## 1. Owner's practical requirement

The owner, operator/Cletus and customer must independently understand what Data Steward actually did, why each change was justified, what remains unresolved, and what verification supports the result. A file that looks clean but has no defensible evidence is NOT an acceptable customer delivery. Program launch alone also does NOT establish reliability: freezing after one minute or after an hour is a functional failure and, for a long job, a possible data-loss incident. Differentiate startup success, runtime stability, processing completeness and data-quality correctness.

## 2. Source-grounded CURRENT engineering (RECOVERY01, inspected 2026-11-21)

- Go `main.go`, `engine/engine.go`, `engine/xlsx.go` inspected directly from `/mnt/data/data_steward_recovery01_source/`. Windows launcher `START_HERE_WINDOWS.cmd` inspected.
- Current engine supports one-file CSV/XLSX audit to JSON, guarded CSV copy export plus JSON. No customer-oriented PDF, complete cell-by-cell change ledger, automatic batch processor, Windows GUI or safe-resume checkpoint.
- JSON includes mode, version, input/output hash, row/column count, issues (level/code/row/column/detail), proposed/applied whitespace trims and formula guard counts. It does NOT contain complete original/new cell values for every actual mutation; there is no client summary with business explanation. For invalid export, early HOLD may produce only a console message and no report.
- No original CSV/XLSX input changes. Output file creation refuses collisions. Formula-like text may be prefixed on CSV export; trims require explicit owner approval. Numbers preserved as strings; no automatic monetary rounding/dedupe. `.xlsx` output NOT supported: `.xlsx` may be read, data export is CSV; formula-containing workbooks are blocked from export.
- Cross-compiled Windows x64 executable exists and was packaged, but actual Grandpa native run, 1-minute/1-hour stability and client reliability acceptance NOT RUN. 20 local Linux audit launches and a synthetic 25,000-row smoke are historical receipts at their bounded level, not a Windows guarantee.
- Sources/archive custody for RECOVERY01 and 13 practice fixtures were saved and read back in existing Library in the originating chat; original historical P02/RC04 sources remain missing.

## 3. Planned client-facing delivery package (NOT CURRENT PRODUCT OUTPUT)

1. `01_Cleaned_Data.csv` or `.xlsx` **only when native format preservation/output is verified and contracted**; no unexplained deleted rows/columns/amount changes.
2. `02_Cleaning_Summary.pdf`: plain language overview (what came in, what was checked, what changed, what was held, what still needs customer approval, outcome and limitation). No fake '100% clean' claim.
3. `03_Changes_and_Reasons.csv`: complete and reproducible per-change ledger; worksheet, original physical row and column, stable source row identifier even when IDs are duplicated/missing, before value, after value, rule/version, why, action class (automatic/explicit approval/safety guard), and relevant approver/time. Distinguish source bytes, parsed cell values, output formatting and security escaping.
4. `04_Needs_Your_Decision.csv`: unresolved issues with understandable choices and recorded status; do not guess missing IDs, duplicate correctness, localized currency or ambiguous dates.
5. `05_Verification_Receipt.json`: machine-verifiable inputs/outputs SHA-256, source/rules identifiers, counts, comparisons, exact tests, warnings/HOLD, runtime status and completion marker. A receipt is not proof by itself unless independent check confirms it.

Protect private data in human-readable summaries: keep raw sensitive before/after values to an explicitly authorized restricted ledger; use masked/redacted client summaries where appropriate. Do not claim compliance certification or privacy guarantees without verified procedures.

## 4. Acceptance gates for a fee-earning service

**Windows reliability (must actually execute on Grandpa):**
- Starts, operates, returns results, and exits normally; no hang after one minute idle or during small-file processing.
- Real 15–20 **distinct** files covering formats and realistic failure patterns; compare actual outcomes to predefined expected results, not just exit 0.
- Long-run workload test on suitable legal non-confidential sample data, with bounded cancellation and recoverable/no-data-loss behavior before long customer jobs. Record elapsed time, memory/CPU, results, errors; if an input is too large, visibly refuse without damaging original. No implication that a one-hour test has already occurred.
- Failed/cancelled/refused job must visibly state outcome and must not mislabel partial files as finished; outputs must not silently disappear or overwrite originals. Need design/implementation for progress reporting, cancellation and safe output transaction where absent.

**Data quality and defensibility:**
- Zero unexplained edits: independent parsed value comparison and complete per-change ledger for every changed cell; known safe transformations compared against golden expected results.
- Original remains recoverable and hash-verified. Stable row lineage preserved even with duplicate/missing IDs. Verify row counts, column mapping, numeric exactness, CSV quoting/unicode/newline, workbook metadata limits and formula safety.
- Ambiguous data defaults to REVIEW/HOLD and is not represented as definitely corrected. Manual approvals are explicit and traceable.
- Per-file customer summary: issues by category, resolved vs outstanding, limitations and validation result. Client can ask WHY a particular record changed and receive evidence.
- Confidentiality/retention/deletion/delivery policy must be agreed for real customer work; no real customer uploads to unqualified test stage.

**Engineering before design:**
- Do not reopen frozen C LIGHT until input/output engine and customer-proof contract pass acceptance, then separate Owner gate.
- Do not claim RECOVERY01 equivalence with lost P02/RC04; do not claim a commercial service is finished because a CLI smoke passed.

## 5. Next physical action & next engineering task

Owner tests the unchanged 13-file Windows trial kit on Grandpa. Record exact outcome, especially open/idle stability, first audit, safe export, output creation and defects. Until evidence arrives, `WINDOWS_NATIVE=NOT_RUN`.

Next authorized engineering slice *after* field observation and Owner scope check: explainability/provenance (readable summary, complete change ledger, explicit HOLD receipts) plus progress/error handling. First make and independently test a new versioned candidate; never overwrite RECOVERY01 LKG/source and always persist + SHA readback in the same existing Library home.

## 6. Specialist and disposition

- Jerry: correct customer/owner-facing terminology; distinguish 'opened', 'processed', 'cleaned', 'verified' and 'ready for client'; no claims unsupported by actual file outputs.
- Marusya: this is an additive durability checkpoint, not edited governing CURRENT and not engine modification.
- Dobby/AntiSKID: protected originals; unearned field/release green refused.
- Dobby, Gertruda and Bone Smuggler: **candidate** reusable acceptance contract: every customer transformation needs a traceable reason and independently checked proof. No Bone/XP assigned.
- **GPOS:** ORANGE client-output and Windows-runtime qualification gaps; PURPLE C LIGHT design remains on HOLD.
- **DM:** agrees with requirement; GREEN to test and build an evidence-first service, not to customer release.
