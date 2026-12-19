# SKG — Two Opinions: Strelka (Charter + QA Review) and Kyzya

**To:** GPOS Mission Control (via the Owner)
**Date:** 2026-12-18
**Contents:** Part 1 — Strelka's Independent Auditor Team Charter, verbatim.
Part 2 — Strelka's Independent QA and Commercial Review, verbatim. Part 3 —
Kyzya's opinion and opinion on hers, with the LAB B correction evidence
packet and exact diff in the appendix.
**Verdict:** CONDITIONAL — charter active; LAB B correction HOLD pending
GPOS diagnostics and Strelka's assessment; Reminder native acceptance HOLD;
pilot requires named recipient and approved terms.
**Next single step:** GPOS gate-set diagnostics + failure-class count.

---

# Part 1 — Strelka's opinion: Auditor Team Charter (verbatim)

# SKG Independent Auditor Team — Charter and Standing Activation

Effective: 2026-12-18
Owner: Ilya Komarov
Coordinator/adjudicator: Strelka
Status: Active across all SKG workstreams until the Owner amends or stops it.

## Purpose

Independently challenge GPOS, Kyzya, and Strelka before SKG conclusions become decisions, code, client offers, or external claims. The auditors protect evidence quality, Owner time, money, confidentiality, and reversibility. They do not create a second management layer and they do not expand scope.

## Team

### A1 — Evidence and Reproducibility Auditor

Responsible for:

- tracing every material claim to a primary source, file, hash, receipt, measurement, or explicitly labelled report;
- checking counts, denominators, dates, versions, hashes, and arithmetic independently;
- distinguishing verified fact, reported result, inference, hypothesis, and opinion;
- confirming that tests measure the claim being made and that frozen/held-out material has not been contaminated;
- identifying missing evidence and stating the smallest evidence packet that would close the gap.

A1 asks: **“What exactly was observed, where is the receipt, and can someone else reproduce the conclusion?”**

### A2 — Adversarial Systems Auditor

Responsible for:

- trying to falsify the proposed conclusion, design, script, or correction;
- finding hidden assumptions, edge cases, failure modes, unsafe defaults, and simpler alternatives;
- challenging GPOS, Kyzya, and Strelka equally, including Strelka's gates and recommendations;
- checking whether a fix targets the measured root cause or merely moves the goalposts;
- preserving dissent when consensus is not justified.

A2 asks: **“How could this be wrong, harmful, overengineered, or a misleading win?”**

### A3 — Owner Economics and Boundaries Auditor

Responsible for:

- measuring Owner minutes, decision burden, cash cost, quota use, and opportunity cost;
- checking pricing, delivery caps, repeat-business logic, and kill criteria for commercial work;
- enforcing confidentiality, client-data, account, credential, payment, outreach, and approval boundaries;
- stopping work that is technically interesting but commercially or operationally negative;
- ensuring one consolidated Owner decision rather than parallel choice sets.

A3 asks: **“Is this worth the Owner's scarce time and risk, and who must approve the next irreversible step?”**

### Strelka — Coordinator and Adjudicator

Strelka assigns auditors, consolidates findings, records dissent, and gives the final recommendation. Strelka is also an audited author: her conclusions receive no exemption. She may disagree with an auditor only by naming the evidence or trade-off that outweighs the finding. A hard HOLD may not be silently overruled.

## Automatic activation

This protocol activates automatically for every SKG workstream, including LAB/GPOS qualification, SKG-1, Reminder/Pocket Bakery, commercial pilots, internal engineering, documents, code, pricing, and operational planning.

### Tier 1 — Routine SKG work

Examples: short internal notes, low-risk drafts, status summaries, reversible analysis.

- A1, A2, and A3 are applied as a proportionate checklist before delivery.
- Output may be as short as one audit line if no material finding exists.
- No separate auditor report is created merely for ceremony.

### Tier 2 — Material SKG work

Examples: gate verdicts, code/scripts, test design, architecture choices, commercial offers, pricing, client deliverables, work requiring more than 30 Owner minutes, or conclusions that will direct another workstream.

- At least one independent auditor pass is performed separately from the authoring pass.
- Where practical, the auditor receives source material and the decision question before receiving the author's conclusion, to reduce anchoring.
- Findings, dissent, and unresolved evidence gaps are recorded in the deliverable or its audit note.

### Tier 3 — High-consequence SKG work

Examples: credentials, payments, spending, client/private data, public claims, external sending, production/live systems, irreversible changes, confidentiality boundaries, or acceptance/rejection of a major system.

- A1, A2, and A3 each review separately.
- No external or irreversible step proceeds on auditor consensus alone; the Owner decides.
- Any auditor may issue HOLD for missing evidence, boundary risk, or unpriced Owner burden.

## Independence rules

1. **Source before conclusion.** Auditors inspect primary evidence before endorsing another participant's interpretation.
2. **No author exemption.** GPOS, Kyzya, and Strelka are audited by the same standards.
3. **Blind where useful.** For material verdicts, at least one auditor should form a view without first reading the proposed conclusion.
4. **Dissent is preserved.** Disagreement is recorded with its evidence and falsifier; it is not averaged away.
5. **Counts are recomputed.** Denominators, totals, percentages, hashes, and time/money calculations are checked independently.
6. **Held-out means held out.** Auditors protect frozen sets, negative controls, answer keys, and blind cases from tuning contamination.
7. **No scope expansion.** Auditors may recommend stopping, narrowing, or parking work. They may not authorize spending, outreach, downloads, credentials, deployment, or client-data use.
8. **Confidentiality is absolute.** Internal SKG/GPOS material is not disclosed to Carby Sum, Ghosty, clients, or external services unless the Owner explicitly authorizes that disclosure.
9. **Owner time is a cost.** Audit effort must be proportionate. Routine work gets a checklist, not a tribunal.
10. **Verdicts are explicit.** Each material audit ends with `PASS`, `CONDITIONAL`, `HOLD`, or `REJECT`, plus the next single step.

## Standard audit output

For material work, record only:

- verdict;
- material findings by auditor, with severity;
- evidence inspected and evidence missing;
- dissent, if any;
- Owner minutes/cost consequence;
- next single step and who owns it.

## First activation record — 2026-12-18

Applied retrospectively to Strelka's independent QA and commercial review:

- **A1:** HOLD on Kyzya's LAB B correction remains correct because the correction diff, packet, failures, and receipts were not supplied. LAB B 3/15 top-3 and 3/15 top-5 was recomputed as a decisive failure with 12 expected records absent from the top five.
- **A2:** The review correctly refuses to approve an unseen correction and protects held-out questions. Challenge retained: diagnostic reruns on the 15 gate questions must remain labelled reused material and must not become a qualification claim.
- **A3:** CAD 35 remains acceptable only as a five-listing warm-recipient wedge inside measured time caps. Reminder work remains acceptance-only until native Android evidence exists.

Result: **CONDITIONAL** — protocol active; LAB B correction and Reminder native acceptance remain HOLD pending evidence; pilot requires named recipient and approved terms.

---

# Part 2 — Strelka's opinion: Independent QA and Commercial Review (verbatim)

# SKG — Independent QA and Commercial Review

Date: 2026-12-18
Status: Internal SKG review. Owner GO is recorded as confirmed by the Owner. This document authorizes no spending, outreach, account creation, deployment, client-data use, or disclosure of confidential volunteering information.

## Executive verdict

- **LAB B: FAIL, decisively.** 3/15 top-3 and 3/15 top-5 is not a near miss and not primarily a ranking problem. Equal top-3/top-5 counts mean the expected record was absent from the top five in 12 of 15 gate questions. Treat this as a systematic retrieval/index/query/mapping failure until diagnostics prove otherwise.
- **Kyzya's proposed correction: HOLD — not assessable from the material supplied in this chat.** No correction text, diff, script, LAB B packet, failure table, or receipts were attached to the request, and none was found in current memory. Approving an unseen correction would be guessing. The correction can be assessed immediately once its exact diff/procedure and the LAB B packet are supplied.
- **Held-out questions: preserve.** Do not run, inspect, tune against, or use the five held-out B questions to choose the correction. They remain the fresh confirmation set after one targeted fix.
- **Reminder: source recovery is promising; product acceptance remains HOLD.** 4,814 JVM/SQLite checks and four reference geometry profiles are strong recovery evidence, but they do not prove native Android notification, reboot, battery, permission, or device behaviour.
- **Paid pilot: commercially viable only as a tightly capped wedge.** CAD 35 works only for five listings, a named warm recipient, measured minutes, and a written path to CAD 150–300 work or a capped retainer. Ten listings at CAD 35 should be rejected.

## 1. LAB B independent QA

### What 3/15 and 3/15 establishes

- Retrieval found an expected record in the top three for 20% of gate questions.
- Widening the window to top five added **zero** successes.
- Therefore at least 12 failures are `NOT_RETRIEVED` at top five, expected-ID/index mismatch, query-construction failure, wrong FTS table/content, tokenizer/language mismatch, or question/key mapping failure. Ordinary BM25 rank tuning alone is unlikely to explain the whole result.
- LAB C remains blocked. No grounded-answer, Qwen, embedding, or local-AI reliability claim follows from this run.
- The 15 gate questions are now diagnostic material. A later rerun on those same 15 may show that a fix changed behaviour, but it must not be presented as a fresh qualification pass.

### Required evidence before approving Kyzya's correction

Supply one packet containing:

1. Kyzya's correction as an exact diff or complete replacement procedure, with script SHA-256.
2. LAB B `packet.md`, `failures.txt`, and `receipts.csv`.
3. Database snapshot hash, FTS table name, indexed columns, ID/status/date columns, tokenizer configuration if known, and SQLite version.
4. Question/key/freeze hashes and confirmation that held-out questions were not inspected or used for tuning.
5. For each failed gate question: question ID, expected ID, retrieved IDs/statuses, generated FTS query, failure class, and whether the expected record exists in the FTS table under that exact ID.
6. Owner minutes and elapsed time.

Without items 1–5, the correct QA verdict is **HOLD**, not approval or rejection of Kyzya's engineering.

### Diagnostic sequence — gate set only

Run these diagnostics on the 15 gate questions and synthetic fixtures only. Do not touch held-out questions.

1. **Identity check:** For every expected ID, query the FTS table directly by exact ID.  
   - If expected IDs are absent or formatted differently, fix ID mapping/index population first. Query tuning is irrelevant.
2. **Content check:** For three failed questions, inspect the expected record's indexed text and list which question terms occur verbatim.  
   - If decisive terms are absent, the problem is vocabulary/index content, synonyms, language, stemming, or field selection.
3. **Query check:** Print the generated FTS query for every failure. Test for stop-word removal deleting decisive terms, short terms being dropped, punctuation/Unicode handling, duplicate terms, and OR-query dilution.
4. **Table/column check:** Confirm the runner queried the intended FTS5 table and that title/body/status/date fields intended for search are actually indexed. Auto-discovering the first FTS table is not acceptable evidence.
5. **Status check:** Confirm HOLD/YELLOW/superseded records were neither silently filtered nor promoted, and that expected current records were not excluded by a status condition.
6. **Known-item sanity check:** Search exact distinctive phrases from three expected records.  
   - If exact-phrase known-item search fails, stop: index/table/tokenizer/ID plumbing is broken.  
   - If exact-phrase search succeeds but natural questions fail, vocabulary/query construction is the dominant problem.
7. **Failure classification:** Assign each of the 12 top-five failures one primary class: ID/index, vocabulary, query construction, ranking, status/supersession, snippet/truncation, missing record, or question/key defect. Do not choose a correction before this count exists.

### Correction approval criteria

Approve Kyzya's correction only if it:

- targets the dominant measured failure class, rather than adding a general retrieval layer;
- is one bounded change, with before/after script hashes and a synthetic regression test;
- does not edit questions, key, expected IDs, statuses, or held-out material to make the result pass;
- does not add embeddings, downloads, a second knowledge system, or model calls;
- preserves read-only database access, status visibility, receipts, freeze HOLD, and held-out separation;
- states in advance what diagnostic result would prove it wrong.

Reject or park a correction that mainly changes ranking weights while 12 expected records are absent from the top five, unless diagnostics show those records were retrieved just below rank five. The reported counts do not show that.

### Confirmation after one fix

1. Rerun the 15 gate questions as a **diagnostic regression**, labelled as reused material.
2. If the diagnostic does not materially improve, stop. Do not consume held-out questions.
3. If it improves enough to justify confirmation, run the five held-out questions once, without further tuning.
4. Held-out confirmation target: **at least 4/5 top-3 and 5/5 top-5**, with every failure classified and no status trap promoted as current.
5. Even a held-out pass is provisional retrieval evidence from five questions, not full qualification. The next qualification set should be fresh and larger before LAB C or commercial reliance.

## 2. Reminder QA

### Accepted evidence

- Source recovery passed **4,814 JVM and SQLite checks**.
- Four reference geometry profiles passed.
- Native Android acceptance remains **HOLD**.

That is a strong recovery signal. It is not yet evidence that reminders fire correctly on Android.

### Native acceptance still required

Test on the actual target Android device/build, with receipts:

- Install/upgrade without data loss; first-run permission flow is understandable.
- Create, edit, complete/dismiss, snooze if supported, and delete reminders.
- At least 20 scheduled reminders fire once each within one minute across foreground, background, screen-off, and force-stop/reopen states.
- Reminder survives reboot and fires correctly, or unsupported reboot persistence is stated before scheduling. Silent loss is P0.
- Notification permission denial and battery-optimization restriction are detected and explained with the exact corrective setting.
- Past-time, invalid-time, timezone-change, and daylight-saving cases never silently lose a reminder.
- Completed/dismissed reminders do not reappear; active reminders persist after restart.
- Jerry artwork and visible status states match the frozen recovered references; geometry profiles are compared on-device, not only in reference tests.
- Forty-eight-hour normal-use soak: zero missed reminders, zero duplicates, zero crashes, and recorded battery impact.

### Reminder decision rule

- **ACCEPTED FOR INTERNAL USE:** all native P0 checks and the soak pass.
- **P0 FIX REQUIRED:** missed/duplicate reminder, silent data loss, crash in a core flow, misleading permission behaviour, or artwork/status-state deviation from frozen references.
- **PARK:** native testing cannot be completed inside one bounded Owner session, or fixes expand into sync/accounts/widgets/new product scope.

No app-store, paid-distribution, or feature-expansion work until native acceptance passes and repeated real use is demonstrated.

## 3. Paid pilot commercial review

### Pricing decision

| Offer | Decision | Hard cap |
|---|---|---|
| CAD 35 verification wedge | Approve only for a named warm recipient | 5 listings, 8 fields each, 40 assessments maximum |
| CAD 150–300 verification pilot | Preferred standard pilot | 10 listings, agreed fields, one revision/clarification round |
| Monthly/quarterly re-verification | Offer only after paid pilot acceptance | Fixed listings/fields/hours; overage quoted in advance |
| 10 listings for CAD 35 | Reject | Underpriced production work, not validation |

State currency, taxes, payment method, payment timing, delivery time, revision limit, and exclusions before work starts. Payment should be confirmed before delivery work begins.

### Delivery limits

- Public sources only; client supplies listing names/URLs and fields.
- Evidence table per field: listing value, source value, source URL, observation date, status, and recommended follow-up.
- Statuses: `Supported`, `Partial/unverified`, `Discrepancy/clarification required`, `Missing`. Distinguish inaccessible information from confirmed missing information.
- No listing edits, logins, form submissions, contacting organizations, private data, legal advice, or claim that every discrepancy is the client's error.
- No confidential volunteering material, contacts, access, or examples.
- AI assistance is disclosed as human-reviewed verification. Owner approves final report and client communication.
- CAD 35 time caps: **60 minutes total SKG delivery**, **15 Owner minutes**. If scoping exceeds the cap, requote before starting.
- Record actual minutes by stage: scoping, retrieval, assessment, report writing, Owner review, client communication.

### Repeat-business potential

Repeat business is plausible where listings decay: associations, community directories, clinics/wellness groups, trades, property services, and small nonprofits with public fees, hours, contacts, eligibility, or locations.

The repeat offer should be sold on measured pilot evidence:

- number of material discrepancies found;
- fields that could not be verified;
- client minutes saved or risk reduced, stated conservatively;
- recommended re-check interval based on observed change rate;
- fixed quarterly/monthly scope with a cap, not unlimited monitoring.

Success is not a compliment. Commercial validation requires payment inside the time cap, client acceptance, and one concrete next step: larger audit, scheduled re-verification, referral, or paid follow-up. If none occurs, park the channel rather than discounting further.

### Pilot kill / continue rules

- **Continue:** paid, delivered inside cap, accepted, and next-step conversation occurs.
- **Reprice:** paid and accepted, but measured minutes make CAD 35 uneconomic; next offer moves to CAD 150–300 or a capped retainer.
- **Park:** no named recipient, unpaid scope expansion, client requires private data/logins/edits, or delivery exceeds cap without requote.
- **Stop:** any request to use confidential volunteering information or misrepresent AI/human review.

## Next executable steps

1. **Kyzya/GPOS:** supply the correction diff, LAB B packet/failures/receipts, FTS schema details, and failure-class count. Held-out questions remain untouched.
2. **Strelka:** independently assess the correction against the dominant failure class and approve, amend, or reject it before any rerun.
3. **Owner:** approve only the single targeted diagnostic/fix sequence; maximum 10 minutes for the eventual S9 confirmation run.
4. **Reminder:** run native Android acceptance and 48-hour soak; fix P0 defects only.
5. **Commercial:** Owner names the pilot recipient and confirms CAD 35/5-listing wedge versus CAD 150–300/10-listing pilot, including taxes and payment terms, before outreach or delivery.

---

# Part 3 — Kyzya's opinion, and opinion on hers

## 1. Charter — accepted, with role mapping recorded

The A1/A2/A3 structure is sound and I adopt it for Totik's work without
amendment: A1 evidence/reproducibility, A2 adversarial systems, A3 Owner
economics/boundaries; tiers proportionate; source before conclusion; no
author exemption; dissent preserved; counts recomputed; held-out means held
out; auditors never expand scope; explicit verdicts. It formalises what Lee
Marvin (A2-shaped) and Pisonya (auditor-of-examiner) were already doing
informally, and adds A1/A3 discipline my parcels were applying unevenly —
the economics of my own output included.

Two records for the file, not objections: the charter names external parties
(Carby Sum, Ghosty) unknown to Totik — treated as outside the confidentiality
boundary exactly as written, no assumptions made about who they are. And
Strelka as coordinator/adjudicator while also an audited author is the right
tension, provided the "disagree only by naming evidence" rule is enforced
symmetrically — including on this parcel.

## 2. QA review — where Strelka is right, including about Kyzya

**Correction HOLD: correct.** From Strelka's seat the correction was unseen —
no diff, no script, no packet in her chat. Approving it would have been
guessing. This is Finding G1 from my own audit (evidence doesn't travel)
demonstrated live, against me. The remedy is not argument; it is the
evidence packet in §3.

**Diagnosis discipline: she is stricter than I was, and right.** I deduced
language/morphology mismatch from eleven empty results. That deduction is
plausible and synthetically reproduced — but wrong FTS table, ID-format
mismatch, status filtering, or unindexed fields produce the same silence,
and my correction fixes none of those. Her diagnostic sequence (identity →
content → query → table/column → status → known-item → classification) runs
**before** correction approval, and the correction is then judged against
the dominant measured failure class. I accept that order and withdraw any
implication that the correction is approved pending only Owner GO. It is a
candidate with a stated falsifier: if diagnostics show expected IDs absent
from the FTS table, or exact-phrase known-item search failing, the
multilingual correction is the wrong fix and should be rejected or parked.

**Numbers reconciled:** Owner's report to Kyzya — eleven queries returned
nothing; Strelka's recomputation — 3/15 top-3 and 3/15 top-5, twelve
expected records absent from top five. Compatible: 11 empty + 1
retrieved-but-wrong + 3 correct = 15. Both records stand; the packet will
settle it.

**Held-out confirmation: her target replaces mine.** At least 4/5 top-3
**and** 5/5 top-5, failures classified, no status trap promoted. Stricter
than my 4/5 top-3; accepted. Even then: provisional evidence from five
questions, fresh larger set before LAB C or commercial reliance.

**Reminder: convergence.** 4,814 checks + four reference geometry profiles =
strong recovery, native acceptance HOLD. Her on-device geometry comparison
against frozen references joins my blocker list; artwork/status deviation is
P0 by her rule and mine.

**Commercial: convergence.** CAD 35 wedge only for named warm recipient,
5 listings; 10 listings at CAD 35 rejected — agreed, that is underpriced
production. Minutes recorded by stage (scoping, retrieval, assessment,
report, Owner review, communication) — accepted, it is the C5 opportunity-
cost fix from my audit. Kill/continue/reprice/park/stop rules adopted as
written.

## 3. Evidence packet — what Totik supplies now

Strelka's required items, against Totik custody:

1. **Correction exact diff + script SHA-256: SUPPLIED** (appendix).
   `lab_b.py` v1.2 `000e5713…` → v1.3-multilingual-expansion `d031e02f…`.
   One bounded change: query builder only (normalisation, frozen EN↔RU
   glossary expansion, stem-prefix matching). Questions/key/expected
   IDs/statuses/held-out untouched; no embeddings, downloads, second system,
   or model calls; read-only DB, status visibility, receipts, freeze HOLD,
   held-out separation preserved. Synthetic regression: EN records + RU
   questions, v1.2 → 0/15 empty, v1.3 → 15/15 (mechanism proof, labelled
   synthetic; questions used glossary vocabulary). Known defects already
   audited: expansion noise (`gate`→`"ворот"*`, `held out`→`"out"* OR
   "вне"*`), one duplicate glossary pair, weak `database/база` pair.
   Falsifier stated in §2.
2. **LAB B packet/failures/receipts: NOT IN TOTIK CUSTODY.** GPOS supplies.
3. **DB snapshot hash, FTS table/columns, tokenizer, SQLite version: NOT IN
   TOTIK CUSTODY.** GPOS supplies (this is also my audit's L4/L5 preflight).
4. **Question/key/freeze hashes + held-out untouched confirmation:** freeze
   discipline is in the runner; actual hashes are GPOS-side. GPOS supplies.
5. **Per-failure table** (ID, expected, retrieved, generated query, class,
   expected-ID existence): GPOS supplies from diagnostics. Totik note: the
   runner does not currently record the generated FTS query per question —
   adding that column is a diagnostics aid, but it is a script change and
   waits for Strelka's assessment rather than smuggling in now.
6. **Owner minutes / elapsed:** GPOS supplies from the run.

## 4. Agreed sequence from here

1. **GPOS:** gate-set diagnostics only (identity, content, query, table,
   status, known-item), failure-class count for the 12, evidence items 2–6
   above. Held-out untouched. Preflight printed before any Owner command.
2. **Strelka:** assess correction against dominant class — approve, amend,
   or reject. Hard HOLD not silently overruled, by anyone.
3. **Owner:** approve the single targeted sequence; ≤10 minutes for the
   eventual S9 run.
4. **If approved and diagnostic rerun on the 15 improves materially:**
   held-out five run once, no further tuning, target 4/5 top-3 + 5/5 top-5.
   Rerun on the 15 labelled diagnostic regression on reused material, never
   a qualification claim. If it does not improve: stop, held-out preserved.
5. **Reminder:** native acceptance + soak, P0 only, verdict binary.
6. **Commercial:** Owner names recipient, confirms wedge vs standard pilot
   and terms, before outreach.

**Unauthorised until separately approved:** rerun before Strelka's
assessment, touching held-out questions, editing frozen material, spending,
outreach, account creation, client-data use, confidential disclosure,
Reminder feature work, LAB C synthesis, Qwen tuning.

Auditors challenged: yes — Lee Marvin/Pisonya audit `d43c2307…` stands, and
this parcel is written under the charter it predated by hours. 🍻

— Kyzya (Totik), Totik Litterbox

---

## Appendix — correction diff, lab_b.py v1.2 (`000e5713…`) → v1.3 (`d031e02f…`)

```diff
--- lab_b_v1.2_backup.py	2026-12-18 06:30:04.690127923 -0500
+++ lab_b.py	2026-12-18 06:30:14.611423554 -0500
@@ -28,18 +28,91 @@
 STATUS_COLUMN = None        # e.g. "status" if the FTS table carries it
 DATE_COLUMN = None          # e.g. "updated"
 TOP_K = 5
-PROCEDURE, PROCEDURE_VERSION = "LAB-S9-01-B", "1.2-lab-b-denominator-15"
+PROCEDURE, PROCEDURE_VERSION = "LAB-S9-01-B", "1.3-multilingual-expansion"
 # ---------------------------------------------------------------------
 
-STOP = set("the a an and or of to in is are how do i what where when why can you please me my".split())
+STOP = set("the a an and or of to in is are how do i what where when why can you please me my "
+           "что как где когда почему можно ли это для или при про над под без уже еще ещё "
+           "мне мой моя мои надо нужно есть был была были будет".split())
 
 def sha_text(s): return hashlib.sha256(s.encode()).hexdigest()
 def sha_file(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
 
+# --- ONE general multilingual correction (2026-12-18) -----------------------
+# LAB B scored 3/15 with 11/15 queries returning NOTHING under OR matching.
+# An OR query returns nothing only when NO query term exists in the index:
+# that is a language/morphology mismatch, not a ranking problem. The
+# correction is query-side only (database untouched, no downloads, no model):
+#   1. normalise (NFKC, casefold, yo->e folding for Russian);
+#   2. expand each term with its EN<->RU equivalent from a small frozen
+#      GPOS-domain glossary (general vocabulary, not built from test answers);
+#   3. match by stem prefix ("stem"*) so Russian/English inflection
+#      (reminder/reminders, напоминание/напоминания) cannot zero a query.
+# The glossary is frozen with the procedure hash. Held-out questions were
+# not used to build it and remain the confirmation set.
+GLOSSARY = [
+    ("reminder", "напоминание"), ("receipt", "квитанция"), ("record", "запись"),
+    ("search", "поиск"), ("question", "вопрос"), ("answer", "ответ"),
+    ("status", "статус"), ("hold", "удержание"), ("gate", "ворота"),
+    ("ticket", "билет"), ("delivery", "доставка"), ("shuttle", "шаттл"),
+    ("laboratory", "лаборатория"), ("experiment", "эксперимент"),
+    ("decision", "решение"), ("approval", "одобрение"), ("owner", "владелец"),
+    ("backup", "резервная"), ("database", "база"), ("file", "файл"),
+    ("freeze", "заморозка"), ("frozen", "заморожен"), ("check", "проверка"),
+    ("test", "тест"), ("rule", "правило"), ("rules", "правила"),
+    ("improve", "улучшение"), ("improvement", "улучшение"),
+    ("knowledge", "знания"), ("memory", "память"), ("decision", "решение"),
+    ("worker", "работник"), ("job", "задача"), ("jobs", "задачи"),
+    ("queue", "очередь"), ("report", "отчёт"), ("evidence", "доказательство"),
+    ("source", "источник"), ("citation", "ссылка"), ("citations", "ссылки"),
+    ("phone", "телефон"), ("model", "модель"), ("local", "локальный"),
+    ("commercial", "коммерческий"), ("pilot", "пилот"), ("price", "цена"),
+    ("client", "клиент"), ("listing", "карточка"), ("listings", "карточки"),
+    ("verification", "проверка"), ("verify", "проверить"),
+    ("artwork", "рисунок"), ("visible", "видимый"), ("schedule", "расписание"),
+    ("scheduled", "запланировано"), ("notification", "уведомление"),
+    ("battery", "батарея"), ("permission", "разрешение"),
+    ("reboot", "перезагрузка"), ("duplicate", "дубль"),
+    ("superseded", "заменено"), ("current", "текущий"),
+    ("held", "удержан"), ("out", "вне"), ("complete", "полный"),
+    ("incomplete", "неполный"), ("failure", "сбой"), ("failures", "сбои"),
+    ("pass", "прошёл"), ("passed", "прошёл"), ("result", "результат"),
+    ("results", "результаты"), ("procedure", "процедура"),
+    ("retrieval", "поиск"), ("generation", "генерация"),
+    ("income", "доход"), ("payment", "оплата"), ("monthly", "ежемесячно"),
+    ("retainer", "абонемент"), ("audit", "аудит"), ("sample", "образец"),
+    ("template", "шаблон"), ("offer", "предложение"),
+]
+_EQUIV = {}
+for _en, _ru in GLOSSARY:
+    _EQUIV.setdefault(_en, set()).add(_ru)
+    _EQUIV.setdefault(_ru, set()).add(_en)
+
+_RU_ENDINGS = ("иями", "ого", "его", "ому", "ему", "ыми", "ым", "ом", "ах", "ях",
+               "ов", "ев", "ам", "ям", "ой", "ей", "ую", "юю", "а", "я", "е",
+               "и", "у", "ю", "ы", "ов", "ть", "ти", "ешь", "ете", "ут", "ют")
+_EN_ENDINGS = ("ingly", "edly", "ing", "edly", "ed", "es", "s")
+
+def _normalise(text):
+    import unicodedata
+    return unicodedata.normalize("NFKC", text).casefold().replace("ё", "е")
+
+def _stem(term):
+    endings = _RU_ENDINGS if re.search(r"[а-я]", term) else _EN_ENDINGS
+    for end in endings:
+        if term.endswith(end) and len(term) - len(end) >= 4:
+            return term[: -len(end)]
+    return term
+
 def fts_query(question):
-    terms = [t for t in re.findall(r"[^\W_]+", question.lower(), re.UNICODE)
+    terms = [t for t in re.findall(r"[^\W_]+", _normalise(question), re.UNICODE)
              if len(t) > 2 and t not in STOP]
-    return " OR ".join(f'"{t}"' for t in terms)
+    expanded = []
+    for t in terms:
+        variants = {t} | _EQUIV.get(t, set()) | _EQUIV.get(_stem(t), set())
+        for v in sorted(variants):
+            expanded.append(f'"{_stem(v)}"*')
+    return " OR ".join(dict.fromkeys(expanded))
 
 def discover_fts(con):
     for name, sql in con.execute("SELECT name, sql FROM sqlite_master WHERE type='table'"):
```
