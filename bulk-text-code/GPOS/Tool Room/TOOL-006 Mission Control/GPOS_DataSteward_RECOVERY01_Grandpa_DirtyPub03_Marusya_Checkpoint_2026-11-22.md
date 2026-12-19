# GPOS Data Steward RECOVERY01 — Grandpa Dirty Pub Trial 03
Date: 2026-11-22. Additive continuity checkpoint, not a replacement CURRENT. Protected C LIGHT remains frozen.

## My English — verified evidence
- Owner uploaded the **actual** CSV exported on Grandpa and the **actual** engine JSON report.
- Independently compared against `practice/13_dirty_pub_orders.csv` from the original published 13-file ZIP. Source file SHA-256 `f8e06fd9e41b73e90d70e3d6c712e303ddae63ee307166a803300ce0e58d943a` agrees with engine report input hash. ZIP original equals saved practice file.
- Export SHA-256 `fd7ffa97888d41fee86e043fc2a8e8d33587d019e7b96998afcd9128af1501b0` agrees with engine report output hash.
- 13/13 data records and all 7 columns preserved; 10/10 reported REVIEW issues present; 2 suggested trims, 0 applied trims, 1 formula guard applied.
- Exactly one **cell value** changed at CSV row 10 (`notes`, ID `0009`): `=HYPERLINK(...)` → `'=HYPERLINK(...)` (leading apostrophe). The remaining cells have unchanged parsed values, including decimals and Unicode.
- Bounded verdict: **🟢 PASS** for this one native Windows safe export + independent data-value comparison; **🟡 OPEN** formula safety across spreadsheet applications; **🟠 NOT CLIENT READY** for human-readable traceable deliverables; **🟣 HOLD** C LIGHT redesign/release.

## Important uncovered seams
1. **Missing amount not flagged:** CSV row 13 has empty `id` *and* empty `amount`. Report flags `MISSING_ID` but not amount. This is a rule coverage gap, not proof of silent error.
2. **Automated safety edit needs a ledger:** Engine labels formula-like text `REVIEW` yet transforms the exported cell. Must explicitly explain automatic guard with old/new, rule and approval terms in customer reports.
3. **Stale field limitation:** JSON still says no native Windows result; Owner has now demonstrated native field audit/export through actual output.
4. Launcher reports Finished even on error, and file drag-and-drop was confusing. Previously recorded; no silent source repair done.
5. Only one real Windows dirty-file run observed; no extended stability or client dataset qualification.

## Current work and next action
- Keep original practice ZIP/source and field outputs protected and source-custodied.
- Next simple bounded native test: Drag the original pub CSV onto `START_HERE_WINDOWS.cmd`, select **3** (export + approve trimming); expect exactly 2 names trimmed, one formula guard; compare both outputs with input and check no other cell changes.
- After Windows acceptance, implement additive customer-readable issue summary + before/after change ledger and negative checks with Owner authority; do not conflate an assistant-composed audit addendum with an engine-generated deliverable.

## Evidence file
`GPOS_DataSteward_RECOVERY01_Grandpa_DirtyPub03_Independent_Verification_2026-11-22.json` contains reproducible values, full report issue list and independent hash/row checks.
