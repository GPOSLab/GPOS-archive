# GPOS Data Steward RECOVERY01 — Windows trial expectations and bounded stability addendum

**Date:** 2026-11-21 (Toronto). **Workstream:** existing GPOS Data Steward, not RC04/P02. **Scope:** read-only source inspection and bounded locally compiled Linux-host audit exercise; no Windows, device, source edit, frozen design, installation, or release.

## Current Owner-facing truth
- The packaged Windows program is **a command-line/console program**, launched with `START_HERE_WINDOWS.cmd`, not a native C LIGHT graphical interface.
- Menu choices: `1` audit -> JSON report; `2` safe CSV copy + JSON report; `3` same with explicitly approved whitespace trimming; `Q` exit. Each invocation processes **one selected file**. The default is `practice/01_baseline_clean.csv`. To select another file, drag the file onto the `.cmd` launcher. There is no file-picker, upload button, auto batch, graphical summary, or automatic repair of all detected issues.
- Reports are JSON with source/output hashes, record counts, proposed/applied trims, formula guards, issue level/code/row/column/detail. They do **not** grade overall cleanliness or explain all business decisions in Human English. A blocked export may only print a general HOLD message in console; the report is not written on early refusal.
- CSV/XLSX input supported; **only CSV cleaned-copy output**. Styles, XLSX workbook structure and formula semantics are not preserved. XLSX formulas cause export refusal.
- `README_OWNER_START_HERE.md` within 13-kit still says **12 practice files**, while actual ZIP member list includes 13; `README_13TH_PRACTICE_FILE.txt` corrects it additively. Jerry usability seam; do not rewrite archived source silently.
- Source sets **64 MiB input cap**, XLSX 2,000,000 cell cap, and archive/member limits, but there is no observed native Windows watchdog or guaranteed zero-freeze property. Native Grandpa test remains NOT_RUN.

## New bounded diagnostic (not native Windows)
- Original RECOVERY01 source compiled to a temporary Linux AMD64 test executable, preserving archived Windows exe/source and original practice inputs.
- Twenty independent **process invocations** of `audit` completed exit 0, using the 13 current practice files **repeated** (not twenty distinct test datasets). Every invocation created the expected JSON report. Maximum elapsed wall clock among these 20 process calls: **0.0074 s** on the assistant Linux host.
- Generated one temporary synthetic CSV with **25,000 data rows**, four columns, 1,913,921 bytes. Audit returned exit 0 and a JSON report in **0.1407 s** on the same Linux host; it reported 25,000 review issues (amount precision tails). This is an isolated performance smoke, not customer acceptance, full memory profile, or Windows no-freeze proof.
- Machine receipt in local `/mnt/data/ds_freeze_smoke/receipt.json` includes per-invocation paths, exit codes, timings, and stress summary. No archived source or shipped Win64 binary modified.

## Professional-grade quality acceptance definition (not yet attained)
1. **Integrity:** original bytes and raw records safe; exact values preserved unless approved. Verify hashes and input-vs-output row/field comparisons.
2. **Correctness:** each issue code maps to the right cell and policy; reject ambiguous input rather than guess.
3. **Completeness:** exactly the fields and features promised; one-file console audit currently works at limited scope, not customer-ready broad cleansing.
4. **Explainability:** Owner can understand what was detected, what changed, what remained for human review, why. Current raw JSON is not yet a polished presentation.
5. **Repeatability and safety:** identical rules on clean/dirty/large/adversarial inputs; no overwrite; expected HOLD behavior; bounded resource use. Native Windows field check outstanding.

## Real next action
Run `START_HERE_WINDOWS.cmd` on Grandpa with `01_baseline_clean.csv` -> option `1` (expect **3 data rows, 6 columns, 0 issues**; JSON report) then option `2` (clean CSV copy + JSON report). Inspect `output/`. Test `13_dirty_pub_orders.csv` (expect **13 data rows and 10 review issues**, no automatic dedupe, one formula guard on export). For expected negative test, `07_conflicting_headers.csv` export must refuse rather than produce a copy. Keep source/copy/report for comparison. No customer confidential data yet.

**Verdicts:** 🟢 source-under-test bounded local audit performance; 🟡 Windows host and functional user acceptance unproven; 🟠 user-facing trust/quality grading and full business cleaning incomplete; 🟣 C LIGHT design HOLD unchanged.

**GPOS view:** next priority native Windows evidence. **DM view:** agree; the engineering is a useful cautious prototype, not yet a finished professional cleaning product. **Bone watch:** user-visible human-readable traceable differences and no-freeze field qualification are candidate acceptance methods, not awarded Bones/XP.
