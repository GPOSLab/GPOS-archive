# GPOS Data Steward — FIX18 Simpsons Angry Jury 13-lens + Burns' Lawyers Inspection
**Date:** 2026-11-23 (America/Toronto)  
**Existing home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`  
**Mode:** read-only independent adversarial *analysis by inspection lenses*, not thirteen autonomous people, not formal blind CC13/13×13 and not legal counsel certification.

## Owner practical result
**Overall: 🟠 ORANGE (customer-facing reporting defects), plus 🟣 HOLD (commercial release / full exam).**  
**Engineering outcome of Case A / Dirty13 EXPORT: 🟢 BOUNDED PASS.**  
FIX18 on Grandpa exported the expected synthetic hard test, correctly retaining 13 rows, 7 columns, 16 issue events, 13 unresolved reviews, 3 approved trims, 4 formula guards, 6 distinct changed cells and 7 sequential ledger events. Five companion output SHA-256 hashes match the uploaded JSON report; input fixture SHA matches the recorded source SHA. Four-sheet XLSX opens as valid ZIP/OOXML and contains no `<f>` formula nodes, macros, ActiveX or external workbook links. Data source mutation *on Grandpa* is not independently checked by a post-run hash.

### Actual submitted files (read-only)
- `GPOS_Simpsons_Jury_Dirty13_EXPORT_17437_4596_GreenGrid.xlsx`: SHA-256 `097900a3f9598250e31ec1fb09149fddbbc8223124cc8b785d766bc91279b664`
- `_trim_approved.csv`: `761a40d0e52f03c4254408671d3f8e045deb83dce5a9d07e90d6bb850f5d28a0`
- `_changes.csv`: `7f50d5c33994a1756655f28ce7b203e072788fa862666c1bc6a7b64b4aab5284`
- `_needs_review.csv`: `f73b73bc0a757fa2d932880a435c0938e47f98e3d9213685a5c3b2faef8fce44`
- `_summary.txt`: `22f251fbd35bfa39bccaff0b6affd1a8b6ae74d39bd08bb0374a797c74469dc8`
- `_report.json`: `0ad9ce12a14607cc73c8779783df5e7d7b6b5130b5e455a7644bebb9974ecda9` (self-hash is not embedded in report).
- Original synthetic input from the matching disposable exam pack: `7979558be0dbd740f83f9a2c8faef8fd8421f3a1c6cdfabb660a0814fd186b49`, matching report input SHA.

## Evidence-backed objections
**F01 — 🟠 ORANGE: ambiguous change-event count in 03 Changes**  
Worksheet footnote **A10** reads `6 recorded changes`, but sheet rows 2–8 contain **7** ledger entries; JSON has **7** `changes[]`, and the companion changes CSV has **7** rows. This is not an arithmetic defect: **6 distinct cells** changed while one Notes cell was processed sequentially twice (TRIM-001 then FORMULA-GUARD-001). Repair the footnote to distinguish `6 cells changed; 7 recorded operations`. No data edit required.

**F02 — 🟠 ORANGE: wrong generic formula-guard explanation in 03 Changes**  
Column E rows 3,6,7,8 all say `Looks like an Excel hyperlink formula; apostrophe keeps it as text, not a live link.` That describes `=HYPERLINK(...)` at row 3, but is factually wrong for `-2+5`, `@SUM(1,1)` and `+SUM(1,2)` at rows 6–8. Correct to accurate neutral `Formula-like text guarded with a leading apostrophe; inspect original and downstream behaviour`. Do not imply the guard certifies downstream spreadsheet safety or literally opened/blocked a URL. Preserve exact before/after evidence and existing Green Grid style.

**F03 — 🟡 YELLOW: viewer-dependent exact-value display**  
Actual OOXML cells store leading-zero IDs, long decimals, `1e6`, `+4.25` as `t="str"` with original text. Yet an artifact-tool/ChatGPT-rendered preview displays `0001` as `1`, `0.30000000000000004` as `0.3`, the giant decimal in scientific notation and `1e6` as `1000000`. That discrepancy is *preview evidence*, not proof of a native Excel mutation. Native Microsoft Excel on Grandpa must demonstrate exact visible text or an explicit nonlossy view of the original. Do not market the preview as evidence of fidelity.

**F04 — 🟡 YELLOW: recognized capability limits**  
`XYZ` is not independently validated as a currency code; mixed CAD/EUR are never reconciled. `Paid` or `Refund` statuses are supplied by source, not bank settlement. User/individual/customer consent to apply trims is not independently attested. Excel/third-party formula-injection security is not certified by XLSX no-`<f>` alone. Report Guide appropriately disclaims financial/legal certification, so restrictions are visible but still commercially material.

**F05 — 🟣 PURPLE: deliberate HOLD exam not executed on Grandpa**  
Only the `GPOS_Simpsons_Jury_Dirty13_EXPORT.csv` case was submitted. `GPOS_Simpsons_Jury_PostTrimCollision_HOLD.csv` expected refusal case has no user-submitted Windows run receipt. Target: HOLD `POST_TRIM_DUPLICATE_ID`, zero applied changes, no cleaned CSV/XLSX (a HOLD JSON only), and nonzero exit. Cannot infer its success from old local tests.

## All thirteen jury lenses (casting per Owner's 2026-10-30 supersession)
| Seat | Persona | Finding on the actual submission | Verdict |
|---|---|---|---|
| 1 | Fat Tony | Mixed currencies (CAD, EUR, XYZ) and `Paid`/`Refund` are not validated financial transactions. No conversion claimed. | 🟡 |
| 2 | Cletus Spuckler | Four tabs and clear issue columns aid nonexpert users; `NO RULE ISSUE` still requires reading the disclaimer; unresolved findings must be visible. | 🟡 |
| 3 | Grandpa Simpson | Exact string storage passes, but preview coerces leading-zero IDs and large decimals; native Excel readability unproven. | 🟡 |
| 4 | Comic Book Guy | 03 Changes explanation uses generic hyperlink language incorrectly on three non-hyperlink values; visualization must remain frozen outside repair. | 🟠 |
| 5 | Professor Frink | Exact CSV deltas are six cells; ordered JSON ledger seven operations; precision text, multiline Notes, Unicode and duplicates retained. | 🟢 |
| 6 | Chief Wiggum | Four formula guards applied. No executable `<f>` nodes, macros or external links in XLSX; downstream CSV import safety remains unqualified. | 🟡 |
| 7 | Krusty the Clown | JSON and guide disclaim payment and full-clean certification; marketing must not present this trial as a certified clean bill. | 🟡 |
| 8 | The Bullies (one seat) | Export correctly retains missing ID/amount, duplicate `0006` and 13 unresolved findings. Dangerous post-trim collision trap still unrun. | 🟡 |
| 9 | Principal Skinner | Seven-column contract, counts and hashes match, but 03 Changes footer conflates six changed cells and seven events. | 🟠 |
| 10 | Edna Krabappel | Report structure is consistent; three nonspecific and inaccurate hyperlink descriptions fail finish quality. | 🟠 |
| 11 | Kent Brockman | Five output SHA-256s match report; exact fixture source hash matches; `6 recorded changes` contradicts seven visible records. | 🟠 |
| 12 | Groundskeeper Willie | Four tabs, controlled Green Grid geometry, intended Amount/Notes indent and Currency centre maintained; no general redesign justified. | 🟢 |
| 13 | Ralph Wiggum | Formula text stored inertly; dangerous missing/duplicate fields reported rather than invented; HOLD refusal remains an open safety gate. | 🟡 |

## Mr. Burns' Lawyers — separate adversarial legal/commercial review
Mr. Burns stays Treasury persona and **not** Jury Seat 1; his legal team is an additional legal-risk review lens, not an actual law firm. Lionel Hutz is the internal legal drafter; none of these personas are licensed counsel.

**L1 — Customer-data rights and privacy (🟣 HOLD for real customer data):** The synthetic fixture contains mock names and `example.test` contacts. Real customer datasets may contain personal information; a lawful processing purpose, customer authority, data-minimization, secure transfer/storage, controlled access, retention/deletion, breach handling and jurisdiction-appropriate privacy notices require verification. Review the applicability of Canada's PIPEDA and provincial laws before commercial handling.

**L2 — Deceptive promises (🟠):** Must not advertise `financially verified`, `clean`, `reconciled`, `safe in every spreadsheet`, `certified`, or `zero errors` based on these tests. The current workbook itself contains two misleading details in its change explanations. Canada's Competition Bureau emphasizes adequate support for product performance claims and truthful advertising.

**L3 — Scope and approval (🟡):** The current Report Guide discloses limited services and no financial/settlement/tax/legal certification. A customer service agreement still needs exact deliverable, limitations, corrections, payment terms, consent/authorization and responsibilities. No proof of final approved terms exists.

**L4 — Audit custody (🟡):** The JSON/CSV/Excel workbooks are bound by SHA-256 evidence. A professional customer package must actually supply the matching evidence and explain `6 cells / 7 operations`. No finalized business identity, legal review or data handling SLA is demonstrated.

## Inspector conclusion and next actions
1. **GREEN, bounded:** Case A Windows export and audit-data preservation have passed this 13-lens desk audit. The program did *not* certify all data clean.
2. **ORANGE:** Customer-facing `03 Changes` wording fails. Surgical fix only: A10 (`6 cells changed / 7 steps`) and E3/E6/E7/E8 guard descriptions as appropriate. Freeze layout and exact source data; later retest both reference and hard fixture.
3. **YELLOW:** Native Excel exact display remains unconfirmed for this hard fixture; preview coercion must not be mistaken for actual source modification.
4. **PURPLE HOLD:** Run the distinct post-trim collision refusal on Grandpa; no marketing, legal approval, CC13/13×13 qualification or release inferred.
5. **Continuity:** Protected FIX14/FIX17 unchanged; FIX18 field trial remains the current tested candidate. These findings are local read-only inspection outcomes. No canonical Character Barrel update, autonomous character execution, approved legal opinion, commercial release or Bones/XP claimed.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate reusable failure mode: source data and hashes can pass while the **human explanation layer** miscounts ledger events or mislabels formula types. Add explicit assertions for `changed_cells` versus `len(changes[])` and content-specific guard descriptions to the existing QA suite. Secondary candidate: certify both the typed OOXML value and the client-visible interpretation in the target viewer. No Bone IDs or XP awarded.
