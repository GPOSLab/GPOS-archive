# GPOS Data Steward FIX19 — Real Grandpa Dirty Thirteen field-output inspection

**Date:** 2026-11-23 (America/Toronto)  
**Existing current home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`  
**Evidence tier:** Owner-uploaded actual Windows-generated outputs; independent byte/data/XLSX inspection in current session  
**Verdict:** 🟢 FIX19 Dirty13 reporting repair FIELD PASS, 🟡 customer-facing data issues open, 🟣 separate Windows collision HOLD/commercial release not qualified.

## In My English
The actual FIX019 output sent by Owner is identical byte-for-byte to the local FIX19 sample previously tested. The two jury catches from FIX18 are repaired. Only five strings in `03 Changes` changed; Green Grid design, other three sheets, protected financial/ID/text data and audit CSVs stayed untouched. This is a real Windows field-output receipt, not a claim that a separate autononous juror team executed 13 independent tests.

## Exact evidence / binding
- Input: `GPOS_Simpsons_Jury_Dirty13_EXPORT.csv` — SHA-256 `7979558be0dbd740f83f9a2c8faef8fd8421f3a1c6cdfabb660a0814fd186b49`. Equals reported input hash.
- Owner-uploaded FIX19 report: `GPOS_Simpsons_Jury_Dirty13_EXPORT_24905_10202_report.json` — SHA-256 `d11df785f5fb37ce465dd052f304ef3cbe523689e5aece75848b8dd22c4f8940`; EXPORTED, 13 data records, 7 fields, 16 findings, 13 require human review, 3 outer-whitespace trims, 4 formula guards, 6 distinct changed cells and 7 sequential change events.
- FIX19 Windows-produced XLSX `GPOS_Simpsons_Jury_Dirty13_EXPORT_24905_10202_GreenGrid.xlsx` — SHA-256 `0618a76fd3d24337a99b9cf1c10bbb779dc7d7d926027caedc36368f29b874ee`. Equals earlier local FIX19 sample and the actual Windows JSON `xlsx_sha256`.
- Previous FIX18 Grandpa XLSX `GPOS_Simpsons_Jury_Dirty13_EXPORT_17437_4596_GreenGrid.xlsx` — SHA-256 `097900a3f9598250e31ec1fb09149fddbbc8223124cc8b785d766bc91279b664`.
- Both workbooks comprise four worksheets. ZIP integrity passes; no Excel `<f>` nodes, macro or external workbook connections.
- FIX18-versus-FIX19 ZIP diff: only `xl/worksheets/sheet3.xml` changed, and only these five text cells: `A10`, `E3`, `E6`, `E7`, `E8`. Their style IDs, worksheet geometry, row heights and original before/after audit values match the baseline. `sheet1`, `sheet2`, `sheet4`, styles/theme and all other ZIP members are byte-identical.
- `03 Changes!A10`: `6 cells changed; 7 operations recorded. TEXT: and ⟦ ⟧ mark exact text boundaries; markers are not original data.`
- `03 Changes!E3,E6,E7,E8`: `Formula-like text prefixed with apostrophe; downstream safety unverified.`
- All five matching output hashes:
  - `Cleaned CSV` SHA-256 `761a40d0e52f03c4254408671d3f8e045deb83dce5a9d07e90d6bb850f5d28a0`
  - `Changes CSV` SHA-256 `7f50d5c33994a1756655f28ce7b203e072788fa862666c1bc6a7b64b4aab5284`
  - `Needs review CSV` SHA-256 `f73b73bc0a757fa2d932880a435c0938e47f98e3d9213685a5c3b2faef8fce44`
  - `Summary TXT` SHA-256 `9b0a4a70fd929185ba7196c0ab684765cf955e0423e3b6152ae090c1e747023b`
  - `Excel XLSX` SHA-256 `0618a76fd3d24337a99b9cf1c10bbb779dc7d7d926027caedc36368f29b874ee`
- FIX18-vs-FIX19 cleaned CSV, changes CSV and needs-review CSV are byte-identical. Summary's path changed to the FIX019 Windows directory; business counts did not change.
- Actual Excel style/indentation match is verified in workbook XML. Display in Microsoft Excel with exact long numbers and leading-zero IDs is not separately evidenced by screenshots during this turn.

## Repair status and remaining safety gate
- 🟢 Source schema remains 7 columns; process did not invent money, identifiers or settlement evidence.
- 🟢 Two precise jury F01/F02 issues verified repaired on Grandpa outputs.
- 🟡 Thirteen review items are *intentionally outstanding* — four formula guards need human follow-up, money-format values must not be treated as reconciled.
- 🟡 Original lower-level JSON `version` still says `DataSteward-RECOVERY03-FIX12-2026-11-23` while delivered package is FIX019. Existing continuity says this is an inherited engine protocol, not necessarily version misrouting; document clearly for clients.
- 🟣 FIX019 Windows collision-HOLD exam `RUN_JURY_COLLISION_HOLD_WINDOWS.cmd` has not been supplied as a Grandpa run. Prior local HOLD is not a substitute. Expect refusal code `POST_TRIM_DUPLICATE_ID`, no cleaned CSV/XLSX, refusal JSON only.
- 🟣 Formal 13×13 independent blind inspection, cross-app formula safety, financial settlement, customer-data legal agreements, paid service and release all remain distinct evidence/Owner gates.

## Next action
**No new FIX20 and no redesign.** Run the existing FIX019 `RUN_JURY_COLLISION_HOLD_WINDOWS.cmd` against the supplied synthetic input, choose 5. Send the refusal JSON plus console screenshot. Check `HOLD`, no exported CSV/XLSX, no original alteration. Keep FIX017 visual baseline and FIX018 kit protected.

## Jerry / Marusya
Jerry: maintain distinct meaning of 7 operations vs 6 changed cells; don't misreport PASS as approval of 13 unresolved records. Marusya: this receipt supersedes the FIX19 candidate's `native Grandpa not yet run` entry for the **Dirty13 export branch only**, not for collision safety or commercial release.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: A surgical repair can be field-qualified by comparing the *actual* Windows XLSX member-by-member and CSV hashes to an approved, prior independent baseline. No Bone IDs/XP awarded.
