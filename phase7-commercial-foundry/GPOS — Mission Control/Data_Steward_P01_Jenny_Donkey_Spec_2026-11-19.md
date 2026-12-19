# GPOS Data Steward — P01 Cleaning Contract & Donkey Laboratory Acceptance

**Date:** 2026-11-19 · **Workstream:** Existing Data Steward · **Classification:** Engineering specification and NOT-RUN QA plan · **Service model:** We clean client spreadsheets; we do not sell the internal application.

**Decision:** GO for the bounded source inspection and specification slice only. Rebuilding the engine, changing C LIGHT, installing on Grandpa, using local AI with write authority, signing, and service release remain separate gated actions.

## 1. Owner intent and protections (Marge → Jenny)

- **Customer deliverables:** original never overwritten; cleaned XLSX and/or CSV; exception review; restrained professional PDF report with accurate counts, clear limitations and an auditable delivery manifest.
- **Internal operator application:** Native Win32/P3 direction; **C LIGHT LIQUID NITROGEN FROZEN**. Forest-green/light workspace/dark oak/restrained brass preserved. Windows 95/7 cues are an optional, separately gated refinement; no redesign, decoration, changed geometry, or new runtime implied.
- **Engineering objective:** Aim for exceptionally reliable, independently evidenced operation under existing 7% Golden Rule; Owner's *97% readiness target* is a target, **not a measured score, certification or present PASS**.
- **Non-negotiables:** $0 new services; local-only by default; least privilege; client authorization; source hash custody; row/cell provenance; traceable transformations; reversible/disposable staging; no third-party AI upload without authorization; no automatic deletion of ambiguous records.
- **Legacy RC04:** Historical reports of PASS are useful as comparison targets only. The original source/test receipt was not recovered. A new implementation must earn its own test PASS and never be called the recovered RC04 code.

## 2. Input evidence — inspected read-only with artifact_tool

| Fixture | SHA-256 of uploaded original | Structure | Verified anomalies |
|---|---|---|---|
| `sample_sales_data_messy.xlsx` | `d276cd4e1c0754616bbd25a4a32d94695f35a93dd50ce3ca5f1ce97e00d4abc6` | `Raw Sales Data` A1:K257 (11 columns, 256 physical data rows), plus `README - Cleaning Tasks` A1:A27 | 254 nonblank data rows; blank rows 51,121; 4 exact duplicate record pairs; 12 repeated Order IDs (12 surplus entries); 61 ambiguous numeric dates; 106 missing totals; 148/148 populated totals arithmetically match quantities × prices to ≤$0.01 |
| `dirty_customer_orders.xlsx` | `4bfe47b91c4182153636b290b8fd1838b320e9a34039d1c60fc81691b3c423cf` | `CustomerOrders` A1:H156 (8 columns, 155 physical rows below header) | 149 actual data records; blank rows 13,20,93,130,151; repeated header at row 156; 7 exact duplicate record pairs; 24 ambiguous numeric dates; 33 missing/N/A amounts; 23 parenthesized accounting-style amounts |

**Evidence conditions:** These are uploads; their origin as authorized real-client records is not established. First workbook expressly describes itself as an intentionally messy practice dataset in its README. Potential personally identifying data is present in the second workbook. Do not repeat personal contact details in reports or logs.

**Further observed sales fixture details:** 51 nonpositive numeric quantities; 25 text quantities (`five`); 30 missing quantities; 106 absent totals. Across the inspected 254 populated rows, 148 existing totals matched; this does not authorize filling the other 106. Date-shape counts: 54 ISO, 91 slash, 52 dash, 57 word dates. Existing formulas: 0 in both inspected data areas.

**Further observed orders fixture details:** 52 numeric, 23 parenthesized, 22 dollar-prefixed, 19 `USD`-labelled, 20 `N/A`, and 13 empty amounts. Repeated CustomerIDs are not a reason to destroy customer records automatically. Country and category aliases vary (e.g. United Kingdom / UK; Clothing / Apparel). Alias mappings require an approved dictionary.

## 3. Cleaning contract — deterministic rules, no hidden guesses

| Field / operation | Permitted default | Must remain review / explicit-rule gate |
|---|---|---|
| Intake, row provenance | Record workbook, sheet, Excel row, original value and cell type; preserve original SHA-256; operate on a separate copy | Missing permission, unsupported file type, checksum mismatch → HOLD |
| Blank rows / embedded headers | Flag and exclude from analytical *view* only while preserving source and audit counts | Never silently erase physical rows or alter the original workbook |
| Exact duplicate rows | Flag exact typed-cell duplicates with both source row references | Deleting/merging any row requires approved business-key and tie-break rules |
| Business identifiers | Preserve Order ID / CustomerID and leading zeros; detect collisions | Same ID with distinct record content → investigate; do not merge by ID alone |
| Names, categories, regions | Trim edge whitespace, collapse *verified* incidental spaces; case-normalize only approved fields; record before/after | Proper nouns, culturally sensitive names, category alias mergers and regional spellings need review/dictionary |
| Dates | Parse ISO and unambiguous dates according to declared input convention, retain original string and origin | Numeric dates with both positions ≤12 remain ambiguous until format/locale confirmed; do not guess based on machine locale |
| Price/amount | Parse explicit, authorized currency forms into fixed decimal precision; retain original token | Negative amounts in parentheses, unit currency, returns/refunds, and N/A semantics require confirmed policy |
| Quantities | Parse genuine positive numeric quantities as numeric | Zero, negative, missing, or words such as `five` → flag; do not impute or discard |
| Existing Total Sales | Validate numeric rows using Decimal precision and agreed rounding | Conflict, wrong sign, or missing prerequisites → exception; never silently overwrite a nonmatching value |
| Missing Total Sales | Calculate only where verified inputs and arithmetic policy permit | All 106 missing totals in this specific file currently coincide with invalid/missing quantities; no blind fill |
| Email / phone | Trim where permitted, validate cautiously; preserve original text and punctuation | Do not fabricate contact details or coerce phone numbers to numeric; normalization must preserve meaningful differences |
| XLSX/CSV export | Fresh output path, allowlist file types, atomic or recoverable write, stable columns, row provenance and source-to-output mapping | Unescaped formula-like strings, unsupported formulas/macros or loss of identifier precision → fail/hold |
| Report generation | Neutral white/light paper, dark type, restrained forest-green accents, true measured counts, exception summary, review decisions, input/output hashes, verification status | No invented CLEAN score; no PII in general report; no claims about untested workbook features |

**Policy lock:** A flagged exception is a useful professional result, not a failure to make data 'look clean.' No automatic deletion, imputation or account sign inversion without a documented recipe.

## 4. Donkey Laboratory — 13 actual acceptance cases (NOT RUN)

Each case requires source hash, exact invocation, input/output artifact IDs, observed count and pass/fail receipt. The criteria below are specifications, not executed tests.

| ID | Target and setup | Required observable PASS | FAIL / HOLD trigger |
|---|---|---|---|
| DS-01 | Both uploaded originals | SHA-256 matches section 2 before and after; originals byte-identical | Any source rewrite, checksum drift |
| DS-02 | Sales A1:K257 | 256 physical data rows accounted for: 254 nonblank and 2 blank; source row address retained | Lost, duplicated or untraceable row |
| DS-03 | Orders A1:H156 | 149 genuine data records, 5 blanks, 1 repeated header accounted for | Embedded header silently treated as customer data or lost without trace |
| DS-04 | Sales exact duplicates | 4 duplicated-row pairs identified by source row (including 27/28); no unapproved deletion | Merge/delete based only on same Order ID |
| DS-05 | Orders duplicates and identity | 7 exact duplicated-row pairs marked; CustomerID collisions not blindly consolidated | Two distinct customer facts combined without evidence |
| DS-06 | Sales dates | 61 ambiguous numeric-date candidates flagged; no locale assumption | A candidate silently converted to one unapproved date |
| DS-07 | Orders dates | 24 ambiguous numeric-date candidates flagged; parsed unambiguous dates traceable | Silent month/day swap |
| DS-08 | Sales invalid quantities | 51 nonpositive numeric + 25 word + 30 blank quantities classified; no imputation | `five` or negative value guessed/removed automatically |
| DS-09 | Sales numeric/currency parsing | Authorized price strings parsed with exact decimals; 148/148 existing populated totals independently rechecked ≤$0.01 | Floating-point drift or changed valid total |
| DS-10 | Sales absent totals | 106 missing totals accounted for; none blindly manufactured without valid quantity and approved policy | Missing total invented or silently left unreported |
| DS-11 | Orders amounts | 33 missing/N/A and 23 parenthesized amounts counted; parentheses sign policy explicitly approved before numeric conversion | `($1,592.44)` silently treated as positive or negative without policy |
| DS-12 | Safe transformations and export | Names, IDs, phone and emails retained as text; XLSX/CSV round-trip independently verified; formula-injection cases get a separate synthetic safety test | Loss of leading zeros, changed PII, corrupted export or unsafe cell formula |
| DS-13 | Professional service delivery | Client output reconciles source→cleaned→exceptions, 0 unexplained rows, verified output SHA, accurate professional report with limitations and no internal GPOS theatrics | Report says PASS without checks, leaks contact data or counts don't reconcile |

**Test maturity:** Input inspection complete. **Cleaning engine not built or executed in this slice; all DS-01…DS-13 engineering tests remain NOT RUN.** Source data contains no formulas in inspected areas, so formula-preservation and formula-injection protection need independent synthetic fixtures, not fabricated workbook evidence.

## 5. Production gates and next action

- **P0 / source:** Complete for the uploaded input fixtures and inspected design checkpoint; original exact C LIGHT source bytes and historical RC04 source are still unavailable.
- **Marge:** Service-first product intent and frozen design direction identified. No new Final Cut or thaw of C LIGHT.
- **Jenny:** This contract is prepared. Engine-to-native-GUI integration brief will follow only after a separately approved isolated engine candidate and evidence.
- **Donkey / Mayya:** Test plan authored; **not executed**. Farnsworth must challenge false confidence; Kolobok/Jerry assess frozen UI and professional PDF later.
- **Karren / Spike:** No readiness or release finding; installation/service delivery held until real evidence exists.
- **Grandpa local Qwen:** No project writing authority established; not invoked.

**Single recommended next production slice:** On explicit GO, build a minimal **isolated, local-only, disposable cleaning engine candidate** implementing this contract against copies of the two fixtures and prove DS-01…DS-11 first. Do not touch protected C LIGHT/UI, old artifacts or client originals. Only then qualify export/report and native integration behind additional gates.

## 📝 MARUSYA — HANDOFF

**KEEP:** service-not-software commercial definition; two fixture hashes; input facts; C LIGHT LIQUID NITROGEN; surviving Barrymore design candidate; unresolved DS letter refinement. **NEW:** bounded cleaning rules and NOT-RUN acceptance matrix, produced in this isolated chat artifact. **OPEN:** cleaning policy for date locale, negative quantities/parenthesized amounts, category alias dictionary, native C LIGHT exact bytes. **HOLD:** engine build until separate slice GO, native integration, Grandpa install, signer, customer delivery. **Note:** This file is not automatically synchronized into the existing GPOS authoritative Library.

## 🦴 BONE WATCH / MINING FINDINGS

Candidate to deduplicate with existing AntiSKID/7%GR: correctness of a data-cleaning service depends on source-level row conservation, explicit exception policy and independent client-delivery reconciliation, not only parser green tests. **No Bone/XP awarded.**
