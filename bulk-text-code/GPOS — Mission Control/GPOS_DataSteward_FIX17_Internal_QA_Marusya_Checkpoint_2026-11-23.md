# GPOS Data Steward — FIX17 internal presentation QA / Marusya checkpoint

**Date:** 2026-11-23  
**Target CURRENT home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`  
**Source:** actual protected FIX14 retail and pub XLSX files compared with actual FIX17 retail and pub XLSX files, plus Owner's statement that all four tabs look acceptable in their viewer.  
**Nature:** internal workbook-only final presentation inspection; not software/runtime qualification, not customer publication or legal compliance approval.

## Current decision and lineage

- **FIX14** is protected, used as the original geometry/style/data comparison baseline. Its own earlier release gates remain separate.
- FIX15 B/C and FIX16 were visually rejected presentation iterations; no regression in those files is inherited as acceptance authority.
- **FIX17** is the current **Owner-visually accepted** four-tab presentation candidate, subject to remaining gates; the Owner reported all four tabs look OK. Browser/ChatGPT-viewer acceptance is not independently verified as native Microsoft Excel acceptance.
- Current discussion authorizes **internal QA and Chef/Moe visual-finish inspection**; it does not release an external Michelin guest, full historical 13×13, application rebuild, legal certification, customer deployment or publication.

## Inspection performed (actual read-only tool checks)

1. `17/17` static checks PASS on **Real retail FIX17**; `17/17` PASS on **Pub safety FIX17**. See linked companion receipt `GPOS_DataSteward_FIX17_Internal_QA_Receipt_2026-11-23.json` for check-by-check results, scope and SHA256 hashes.
2. Both are valid XLSX ZIP packages; exactly four visible tabs (`01 Orders`, `02 Needs review`, `03 Changes`, `04 Report guide`); no active formula elements, macros, external workbook links or embedded objects detected.
3. FIX17's **first three tabs** are compared cell by cell with each protected FIX14 parent. Source values, positions, column widths, row heights, fonts, fills, borders and number formats preserved. Only data-cell alignment changes occur in Amount (`D`) and Notes (`G`) and consist of one stored horizontal Excel indent; Currency (`E`) alignment unchanged.
4. Real retail sample: 14 historical retail records, 4 recorded change-log entries, zero separate unresolved findings. Pub safety: 13 order records, 3 recorded changes and 9 review findings. Checks include a pub record with a deliberately missing ID — count records by row/content, not by nonempty ID alone.
5. Report Guide covers purpose, source traceability, uncertified finance/tax/legal claims, human responsibility, rule results, evidence and Owner-review-only status. Visual example has a dark-green header and restrained alternate rows. Owner says four-tab presentation looks OK from their viewer.

## Internal specialist inspection lenses, not fabricated agents

- **Maya / Donkey Lab:** Static structure, data-preservation, count, formula safety and regression evidence; **GREEN in scope**. No new Go/Windows/native full-engine tests executed.
- **Marge/design + Chef:** Recovered FIX14's compact visual family; the Report Guide now shares its typography/colour rhythm. Available render and Owner appearance feedback support visual-readiness **GREEN for Owner-viewer presentation only**.
- **Moe / customer-eye:** Clear labels and scope notes help, but source `Status: Paid` in pub data is **not independently verified settlement**, despite Report Guide and Orders footnote caveats. **YELLOW for later customer marketing/handoff**.
- **Jerry:** No fallback to widened/taller-cell versions B/C/FIX16; browser previews do not certify that Excel indentation displays the same way in native Excel. **YELLOW native-display seam remains**.
- **Lionel Hutz / Burns' lawyers:** Proposed legal-risk inspection lenses only; no lawyer consultation or actual jurisdiction-specific legal opinion completed. **PURPLE legal publication gate**.
- **Marusya:** Exact candidates and release constraints preserved by this checkpoint; no implication that historical gates are automatically satisfied.

## Last QA finding (real check-harness defect)

The first candidate QA script mistakenly counted only rows having a nonblank ID and produced 12 orders for the pub file. This was a **test harness false failure**: the safety dataset intentionally includes a record with a missing ID. The counting rule was corrected to count populated records independently of ID presence. Final controlled rerun passed **13/13 pub records**. This script correction did not change the Excel workbooks.

## Green / Yellow / Purple gates

- 🟢 **Static workbook presentation/structural checks:** 34 of 34 checks PASS across both files.
- 🟢 **Owner visual review:** Owner says all four tabs look OK in their viewer.
- 🟡 **Native Excel appearance:** not independently witnessed in Grandpa's installed Microsoft Excel.
- 🟡 **Handoff packaging:** Guide references an accompanying JSON receipt, but matching receipt and original-source evidence were not verified as an actual future customer package in this run.
- 🟡 **Human-facing claim:** Pub `Paid` status is input-supplied, not settlement verified. Keep that distinction visible before customer handoff/marketing.
- 🟣 **Customer release:** no new Grandpa application build/engine regression/native three Evidence Servants proof; no external Michelin/13×13 independent final gate; no real legal certification; Owner controls all release actions.

## SHA256 (FIX17)

- Retail: `3c0c4c6d4b8568afb7624ed43376ba603e17525127a226e3694e3d3c76ea2aaa`
- Pub safety: `46eb76bf8ce53989df170e57fd046fba86f112e45900d47c1ebe2995e1390d70`

## Next action

Preserve FIX17 as the visually accepted **workbook-only** presentation candidate. If Owner approves later, run separate professional/customer readiness gates: native Excel visual, engine/export regression on Grandpa, evidence-servant qualification, matched report/evidence pack, legal terms review, and only then independent Michelin/13×13 gate as required by the established current procedure. Do not alter accepted four-tab layout during these checks.

## 🦴 BONE WATCH / MINING FINDINGS

1. **Candidate:** Record counters for data-cleaning QA must include rows with invalid/missing keys rather than silently dropping them from denominator. Evidence: first harness failure and corrected rerun.
2. **Candidate:** Keep file-level indentation and true client-viewer visual acceptance as independent gates.
3. **Candidate:** Every delivered report referencing an audit receipt must bind to the matching accompanying receipt by hash before customer delivery.

No new Bone IDs or XP awarded.
