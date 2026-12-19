# GPOS Data Steward FIX19 — Marusya Current Checkpoint
**Date:** 2026-11-23 (America/Toronto)  
**Home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`  
**Status:** 🟡 isolated engineering candidate; native Windows execution and commercial release HOLD

## My English / why
The real FIX18 Grandpa Simpsons Dirty Thirteen test demonstrated correct data integrity but showed two false customer-report claims in `03 Changes`: a footer called six changed cells "six recorded changes" when there were seven ledger operations, and an overly specific hyperlink explanation mislabeled other formula-like strings.

## Actual controlled repair
New isolated FIX19 source derived from FIX18. **No GUI redesign, no change to the original FIX17 style, and no business-rule changes.** The new `03 Changes` wording is:
- Footnote: `6 cells changed; 7 operations recorded.` (numbers dynamically derived from existing counters)
- Four affected formula-guard explanation cells: `Formula-like text prefixed with apostrophe; downstream safety unverified.`

Native user-uploaded FIX18 Dirty13 XLSX SHA256 `097900a3f9598250e31ec1fb09149fddbbc8223124cc8b785d766bc91279b664` compared to local generated FIX19 SHA256 `0618a76fd3d24337a99b9cf1c10bbb779dc7d7d926027caedc36368f29b874ee`. Exactly ONE ZIP member changed (`xl/worksheets/sheet3.xml`) and exactly five text cells (`A10`, `E3`, `E6`, `E7`, `E8`). All other 10 ZIP members including `01 Orders`, `02 Needs review`, `04 Report guide`, styles, theme, geometry unchanged **byte for byte**. The change log's original and resulting exact values, CSV export and ledger, and review queue match prior Grandpa evidence. Summary varies only by Windows/Linux path slash presentation, not business counts.

## Engineering gates and evidence
- Go source tests: 🟢 PASS; `go vet`: 🟢 PASS; targeted jury regression test added.
- Portable CLI local Dirty13: 🟢 13 records, 16 issues, 3 approved trims, 4 formula guards, 6 distinct changed cells, 7 ledger operations, 13 requiring human review.
- Local post-trim collision: 🟢 exit 3, `HOLD` code `POST_TRIM_DUPLICATE_ID`, no cleaned CSV/XLSX output. **Still not a Grandpa Windows result.**
- Windows x64 EXE cross-built (PE32+); executable SHA256 `4800885d7e14e8ae77cf444df3008ad72322275a2a319d8f87c1bafac19edc47`. No native Windows FIX19 execution claimed.
- Package `GPOS_DataSteward_FIX19_Grandpa_Windows_CMD_Jury_Fixes_2026-11-23.zip` SHA256 `b8a1d649e5ee993a12c96877568efb76468dac05cceadc596755a01f5710bec5`; 13 packaged files have SHA manifest verified. Contains one-click Dirty13 and distinct collision-run CMD wrappers to reduce Owner path-entry errors.
- Source ZIP `GPOS_DataSteward_FIX19_Source_and_QA_2026-11-23.zip` SHA256 `9fc0507579ce2f423fec490aad813ab20ccf4170b5ee3dbd5e870ae5e8975fa9`.
- Machine receipt: `GPOS_DataSteward_FIX19_Jury_Wording_Local_QA_Receipt_2026-11-23.json`.

## Strict status / protected state
FIX14, approved FIX17 visual references, working FIX018 Grandpa kit, original uploaded field evidence, and previous GPOS protected sources not overwritten. Earlier jury F01/F02 should be marked **repaired in local FIX19 candidate only**, not accepted in native Windows yet. Marketing, privacy, payment and legal issues remain unchanged and separately gated. The formal blind CC13/13×13 structure has not been performed by autonomous independent agents.

## Next action on Grandpa
Extract the ZIP to a NEW folder named `FIX019` beside `FIX018`. Double-click `RUN_JURY_DIRTY13_WINDOWS.cmd`, choose **5**, and inspect `03 Changes` in the generated Excel. Upload matching XLSX and JSON. Once inspected, run `RUN_JURY_COLLISION_HOLD_WINDOWS.cmd`, choose **5**, and upload HOLD JSON and console screenshot; correct result HOLD with no cleaned output. No installation, replacement, cloud change or release.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate reusable acceptance gate: report display text must distinguish **changed cells** from sequential **change events**, and generic formula safety descriptions must not invent a specific formula type. Prove the change scope by comparing all OOXML package members against the real field baseline. No Bones / XP awarded.
