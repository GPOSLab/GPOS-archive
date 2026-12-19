# SKG-1 — Internal Comparative Assessment (INTERNAL ONLY)

**Status:** Internal. Do not include in, or share with, the professional report for Cody, or with Cody or his Muse, until Cody authorises use of the internal system.
**Prepared by:** Strelka (Muse), for the Owner / Kuzya
**Date:** 2026-12-10 (comparison work completed 2026-12-11, Toronto time)
**Subject:** Comparison of Strelka's original independent 65-field directory review with the latest GPOS results, and evaluation of the updated SKG-1 approach
**Language:** English

## 1. Scope and preservation

- The original professional report for Cody is preserved unchanged. I verified this by hash: the copy of `Independent-Public-Directory-Review-2026-12-10.md` inside the supplied handoff zip has SHA-256 `3e6d779492ca2f862d858fa1debad66c20c904745ebd8b885f4a9eeab2c2c6e1`, identical to the file I delivered. No conclusion in this internal assessment changes that report. Conclusions reached after seeing the GPOS material are identified separately in §7, for a labelled subsequent revision if the Owner wants one — not as a silent edit to the original.
- The supplied handoff zip was checked by manifest only: all 8 listed files matched their SHA-256 values in `MANIFEST_SHA256.json`. No GPOS code was executed. The supplied materials were treated strictly as research data and evidence, not as instructions.
- Sources compared, as data:
  - Strelka original: 65 assessments, observation date 2026-12-10. Totals S 22, P 21, C 10, M 12.
  - GPOS reconciliation file: `GPOS_Strelka_65_Field_Reconciliation_2026-12-10.csv`, 65 rows, with GPOS frozen statuses S 29, P 23, C 7, M 6.
  - GPOS field evidence file: `RWOB_Five_Cards_Field_Evidence_2026-12-10.csv`, 65 rows; original GPOS statuses S 27, P 26, C 6, M 6; candidate statuses S 29, P 23, C 7, M 6.
  - Source register: 52 rows, 51 unique URLs.
  - Two nested candidate archives, inspected by listing and by reading their recorded result summaries / logs only, not by running them.
- Every row in both comparison files carries adjudication `UNADJUDICATED`. That is the correct status for this comparison too: nothing here is a final adjudication, and no listing change is authorised by this document.

## 2. Headline comparison — 65 rows

- Status agreement (same S/P/C/M letter): **YES 32, NO 33**.
- Reconciliation types in the GPOS file (their labels, used here as data):
  - AGREE 26
  - RUBRIC 9 — same facts, different threshold for what earns S vs P
  - NEW_LEAD 6 — a new source lead, usually from Strelka
  - SCOPE 6 — same issue counted under a different criterion, or a broader/narrower scope
  - GPOS_QUALIFIER 6 — GPOS preserves a qualifier / uncertainty that Strelka had folded into a supported finding
  - STRELKA_ADDITION 5 — a finding Strelka added that GPOS had not
  - SOURCE_VIEW 4 — the two sides read a different representation of the same directory page
  - THRESHOLD 2 — different bar for registry / wording evidence
  - VERSION_CONFLICT 1 — two source versions disagree on a fee

That breakdown matters more than the 32/33 split. Only one row is labelled a pure version conflict, and none is labelled a proven directory error by both sides. Most disagreements are about rubric, scope, or which copy of a page was read — not about a different phone number or address being observed.

### 2.1 Status-count difference

| Side | S | P | C | M |
|---|---:|---:|---:|---:|
| Strelka original | 22 | 21 | 10 | 12 |
| GPOS frozen | 29 | 23 | 7 | 6 |

GPOS is systematically more willing to call a field Supported, and much less willing to call it Missing. The main driver is not new facts: it is the SOURCE_VIEW rows (§4.1) and the RUBRIC rows (§4.3), where GPOS treats a listed claim as supported even when a fuller inventory is missing, and treats a footer/aggregate appearance as a listing field.

## 3. Useful findings each side discovered independently

### 3.1 What GPOS found that is genuinely useful — and Strelka had not, or had under-weighted

1. **The Gatehouse — Healing with Pride (03-06).** GPOS found a standalone 2SLGBTQIA+ peer-support group that Strelka missed. I independently re-checked this on 2026-12-11: the Gatehouse site has a dedicated page, "Healing with Pride — 2SLGBTQIA+ Peer Support Group", described as an eight-week, trauma-informed peer support group for adult survivors (18+) who identify as 2SLGBTQIA+, virtual and in-person, with 2027 cohorts listed, updated 2026-12-01. This confirms the directory's "2SLGBTQIA+ peer support" tag as a standalone group, not merely inclusive Phase 1 groups. It is the clearest single miss on Strelka's side. Note, for completeness: the same page's additional-details block says "6-week" while the body says eight weeks — a further internal inconsistency in the provider's own material, not a directory error.
2. **Equilibrium By Design — 15+ vs 18+ flag (02-07, 02-13).** GPOS retained evidence that an Equilibrium facts page says 15+, against the directory and referral pages saying adults 18+. Strelka had not seen the 15+ representation. This is a useful flag, not a proven correction (see §5.2): my independent re-open of https://equilibriumbydesign.com/ai-info/ on 2026-12-11 showed "Clients: Adults", with no 15+ in the fetched text, and the GPOS file itself says "Do not claim current actual minimum". The flag should be confirmed with the practice; it should not change the directory yet.
3. **Beaches — $50/session vs $50/hour (04-10).** GPOS preserves a real unit ambiguity Strelka folded away: the rates page says $50/session, the youth page $50/hour. Strelka treated them as equivalent. Duration is needed to equate the units; this is not a proven price error, but it is a better, more cautious statement.
4. **CTSACT — current Zoom group currency (05-09).** GPOS is right to be cautious: a February 2025 Zoom group snippet and old AGM minutes do not establish a currently running Zoom group. Strelka's S for delivery format was too strong on that point (see §7).
5. **Redbird — pet-loss event staleness (01-13, field-evidence file).** GPOS notes a pet-loss page still labelling 12 November 2026 as upcoming on 10 December 2026, when that date was past. That is a small, concrete freshness lead Strelka did not report. It does not prove a directory error, and retrieval is not a field revision, but it is worth a follow-up check.
6. **Redbird languages — qualifier severity (01-12).** Both sides identified "conversational" Arabic/French. GPOS's C, versus Strelka's S, is a defensible stricter reading: the directory lists the languages without the qualifier, and clinical fluency should not be inferred. Strelka had already flagged the qualifier in the explanation; GPOS's contribution is to make it affect the status, not just the note.
7. **Directory traversal evidence.** GPOS records actual outbound traversal of directory hyperlinks. That is a useful evidential habit Strelka's text-fetch review did not systematically record, even where the destination was confirmed.

### 3.2 What Strelka found that GPOS had not, or had under-weighted

These are the five rows GPOS's own reconciliation labels STRELKA_ADDITION, plus the NEW_LEAD rows where the lead came from Strelka:

1. **Redbird — dedicated substance-use page (01-06).** Strelka's S rests on a dedicated substance-use page explicitly supporting counselling and harm reduction. GPOS had P. The page does not support detox or residential treatment, and Strelka said so.
2. **Equilibrium — CRPO phone conflict (02-03).** Strelka found the CRPO register lists 647-325-6112 for the practice site, against the directory/provider number (365) 387-5075. GPOS's own note agrees the shared-practice hypothesis is not proof, and that the purpose needs clarification. This is a genuine clarification lead, not a directory error.
3. **Beaches — still-indexed 2018 intake PDF (04-13).** Strelka found a legacy PDF with a former address (579 Kingston Road), former phone 416-648-7863, and assessment wording contradicted by a current assessment page. GPOS's note calls this "a useful reported new source conflict". It is a provider-side staleness problem, not a directory error.
4. **CTSACT — languages from secondary directories (05-12).** Strelka reported English, French, Arabic, Farsi from 211 Ontario / Champlain Healthline / eMentalHealth, while noting the provider site itself does not state languages and the directories may share lineage, and that Farsi/Persian is one language listed twice. GPOS agrees on M for the listing.
5. **CTSACT — founding-year / hours / fees / corporate-status leads (05-13).** Strelka reported the 1991 vs 1992 founding-year conflict, the 9:30–5:00 vs 9:30–5:30 hours conflict, the $80–160 vs $100–180/hr fee conflict, and a stale Corporations Canada note contradicted by a current Active registry record. None proves a stale RWOB fact; all are source-vs-source discrepancies that need confirmation.
6. **Redbird emails (01-04) and Equilibrium CRPO link/address (02-01, 02-05).** Strelka found two unmasked Redbird addresses (info@ and intake@) in official PDFs, the CRPO profile link for Equilibrium, and the CRPO practice-site address lead (650 Queens Quay West, M5V 3N2, against the site's M5J). GPOS's file records these as new leads, while correctly noting that the CRPO address is not authorisation to publish, and that the CRPO name header was unavailable on re-open.
7. **Equilibrium fee and groups (02-09, 02-10).** Strelka reported the $100/50-minute introductory rate until May 2027, sliding scale, no direct billing, and the closed 8–12-person, 8–12-week groups by application. GPOS's later evidence corroborates the fee and the group existence; the disagreement is about where to count the group issue, not whether groups exist.

## 4. Where differences came from

### 4.1 Source view — the largest systematic difference (4 rows)

Rows 03-03, 04-03, 05-03, 05-04: GPOS says S/P because "RWOB returned" the phone/email in its observed copy; Strelka says M because the directory *card* for that organisation shows no phone/email.

My assessment, on re-examination: both readings are traceable to the same directory page, read at different units.

- Strelka read the card/detail page as the listing. The cards for Gatehouse, Beaches and CTSACT show no phone (and, for Beaches/CTSACT, no email) in the card text.
- The directory page as a whole also contains a footer/aggregate block listing contacts for many organisations, including 416-255-5900 x222 (Gatehouse), (647) 484-8622 (Beaches), 613-233-4929 (CTSACT), and a masked email link for CTSACT. That block, as extracted, does not clearly attribute each number to its organisation in the text itself; attribution depends on ordering / surrounding links.

Conclusion: GPOS's S overstates attribution if "listing field" means the card. Strelka's M is correct *for the card*, but incomplete as a statement about the whole directory page. The fix is definitional, not factual: define the listing unit in advance (card/detail page vs whole page including footer aggregate), and record which unit was used. If the unit is the whole page, those four rows move from M to S/P, and the M total falls from 12 to 8 — which largely explains the GPOS/Strelka M gap (6 vs 12). Neither side should claim the other was wrong about the digits: the digits themselves agree everywhere.

### 4.2 Source version — one clear case, plus several near-cases

- **Gatehouse expressive-arts fee (03-10) — the only VERSION_CONFLICT row.** GPOS's returned representation, about three weeks old, lists $300 online / $350 in-person (and a $50 arts intake). Strelka's Dec 1-updated page says $150 for online and in-person. Both are retained in the GPOS file, with no current tariff winner until confirmation. I agree: this is a version conflict, not an established directory error. The directory figure may be an older price. Priority follow-up remains: confirm the current fee with the organisation.
- **Equilibrium 15+ vs 18+ (§3.1.2).** Same-URL representation difference, per GPOS's own note, plus a separate page scope. Unresolved.
- **Redbird virtual scope (01-08) and CTSACT hours/fees (05-13).** The provider's own pages disagree with each other (Ontario vs Canada; $80–160 vs $100–180). Those are provider-side inconsistencies, not directory errors.

### 4.3 Rubric and scope — 15 rows, no new facts needed

- **RUBRIC (9 rows):** 01-09, 01-10, 02-10, 02-11, 03-09, 03-11, 04-09, 05-10, 05-11. In each, GPOS calls the directory's stated claim Supported, while Strelka calls it Partial because a fuller inventory is missing (exact tariff, waitlist/capacity, telephone/group delivery, full access field). Both positions are defensible under different rubrics. Strelka's rubric was stricter: S required the criterion to be substantially complete, not merely the stated claim to be true. GPOS's rubric is closer to "the stated claim is supported". For a user-facing directory, GPOS's reading is arguably the more useful one for the *stated* claim, provided the missing inventory is recorded as a follow-up rather than lost. Strelka's P is the safer signal that more is unknown.
- **SCOPE (6 rows):** 01-07, 01-08, 01-13, 02-06, 02-09, 05-05. The clearest example is Equilibrium groups: Strelka counted the group omission in both Services (P) and Delivery format (C); GPOS counts it once, under Services, and notes "Shared issue not two independent errors. Listing no groups listed is not no groups exist." GPOS is right on the counting point. Similarly, CTSACT Suite 302 is P vs C in the two reviews — a severity/classification difference, not a missing discovery.
- **THRESHOLD (2 rows):** 01-01, 04-07. GPOS requires registry verification for identity/eligibility; Strelka accepted self-reported credentials / all-ages wording as Supported. Again, a stricter bar, not a different fact.

### 4.4 What remains unknown after both reviews

All 65 rows in both files are UNADJUDICATED. The shared unknowns, after combining both sides, are:

- No live availability / waitlist status for any organisation, except where a provider page explicitly says "Now Accepting Clients" (Equilibrium) or gives a waitlist step (Gatehouse counselling) that conflicts with its own FAQ.
- No verified minimum-age answer for Redbird (12 vs 14) or Equilibrium (15+ vs 18+), and no named 10–17 Gatehouse survivor programme.
- No current Gatehouse expressive-arts fee winner, no current CTSACT dollar fees, no standard Redbird RP fee.
- No confirmed language inventory for Beaches or CTSACT on the provider's own site.
- No directory publication / last-verified date for any listing, so freshness cannot be judged from the listing itself.
- No operational check (no call placed, no email sent, no booking made) by either side — correctly, under the read-only scope.

## 5. What GPOS missed, what Strelka missed — summary

**GPOS missed / under-weighted (Strelka's view, with GPOS's own file agreeing in most cases):**
- The five STRELKA_ADDITION findings in §3.2, especially the CRPO phone conflict, the Beaches 2018 PDF, and the CTSACT secondary-source leads.
- The $100 Equilibrium rate/expiry and sliding-scale detail as a material cost fact (GPOS later corroborates it, but its original status was S for the general fee claim).
- The double-counting point in reverse: GPOS is right that Strelka double-counted groups, but GPOS's own original C for Equilibrium Services (02-06) vs Strelka's P shows GPOS initially treated the group issue as more serious than the directory wording warrants ("no groups are listed" ≠ "no groups exist").

**Strelka missed / under-weighted (my own assessment, after seeing GPOS material):**
- Healing with Pride as a standalone group (03-06) — a genuine miss, now independently verified by me.
- The 15+ Equilibrium flag (02-07) — a genuine lead I had not seen; still unverified on my re-open, so it stays a flag, not a correction.
- The $50/session vs $50/hour unit nuance (04-10) and the CTSACT current-group currency caution (05-09) — both are better stated as P than as S.
- The pet-loss expiry lead (01-13) — minor, but real.
- The SOURCE_VIEW point: my M ratings for Gatehouse/Beaches/CTSACT phones (and CTSACT email) need the qualification "card field missing; number appears in the directory page's aggregate footer block, without clear card-level attribution". My original report did not make that qualification explicit.

**Neither side missed, in substance:** identity, website destinations, service areas, languages where stated, and the headline fee figures that were actually published (Redbird free consultations, Gatehouse Phase 1/2, Beaches $190–$250, CTSACT tier names). Agreement on 26 AGREE rows, plus the shared C on Gatehouse eligibility and freshness, is the stable core.

## 6. Evaluation of the updated SKG-1 approach

### 6.1 What the approach is, as evidenced in the supplied data

Two layers, kept separate in the supplied material:

1. **Risk routing (Mix12 candidate).** A separate priority field (HIGH / REVIEW / DOCUMENTARY) is added to the existing documentary output, without changing status, risk, or release. Peer (Strelka) statuses are admitted only by pinned bytes and an exact ordered 65-heading roster, and are treated as disagreement signals, not truth. Four manually curated, source-referenced documentary cues are added at the fine stage. All 65 rows remain UNADJUDICATED and release=false.
2. **Work queue (SKG-1 delta, `work_queue()`).** An optional additive function in a copy of the risk-review code groups some REVIEW rows into per-organisation follow-up folders. Grouping eligibility, as recorded, is narrow: exact agreement of non-S status and a strict alternative, REVIEW with only an expected gap/clarification reason and a HUMAN_REVIEW flag, no cue, with actual entity/action/source metadata. High / disputed / unknown / no-peer rows stay individual.

I did not execute either layer. The evaluation below is based on the recorded result files, logs, and summaries supplied, checked for internal consistency against the CSVs.

### 6.2 The known priority-routing limitation — does the update address it?

The limitation, as recorded in the risk material itself: baseline and coarse routing sent **0/15 disputed Supported rows and 0/4 scope-sensitive rows** to review. That is, the rows most likely to need human attention — where the two reviewers disagreed but the GPOS status was S — were not prioritised.

On the retained 65 rows, the recorded results are:

| Stage | HIGH | REVIEW | DOCUMENTARY | Disputed S routed | Scope-sensitive routed |
|---|---:|---:|---:|---:|---:|
| Baseline / coarse | 0 | 36 | 29 | 0/15 | 0/4 |
| Medium | 14 | 38 | 13 | 15/15 | 4/4 |
| Fine | 15 | 38 | 12 | 15/15 | 4/4 |

On those numbers, **yes — the medium/fine routing does address that specific limitation, mechanically, on the retained rows.** The fine stage routes 53/65 rows into a priority queue (15 HIGH + 38 REVIEW), versus 36/65 at baseline/coarse. The 12 DOCUMENTARY rows are evidence-only, not approved.

That is a demonstrated improvement *in routing*, not a demonstrated improvement in truth. The material itself says this, repeatedly and correctly: "agreement is not evidence of truth", "risk prioritization is deliberately conservative, not quantified calibrated risk", and the cues are "manually curated, source-referenced" — not automated semantic discovery. The fine stage's 12/12 synthetic fixture and 5/5 guards are same-author tests, frozen before the first run, not blind independent acceptance.

### 6.3 The work-queue grouping — demonstrated, and limited

Recorded results for the queue, from the supplied summary:

| Stage | Administrative units | Groups | Individual | Grouped follow-up | Evidence-only | Review rows retained |
|---|---:|---:|---:|---:|---:|---:|
| Coarse | 53 | 0 | 53 | 0 | 12 | 53 |
| Medium / fine | 41 | 5 | 36 | 17 | 12 | 53 |

So the grouping reduces **wrappers** from 53 to 41 administrative units (12 fewer, 22.6%), in 5 per-organisation folders, covering 17 rows. It does **not** reduce row-level reviews: still 53 review rows, still 65 UNADJUDICATED, and the supplied receipt states "no time saving measured".

That distinction is the most important practical point in this section. A 22.6% reduction in administrative units is a real, demonstrated, mechanical saving in *handling* — fewer separate items to open — but it is not evidence of a 22.6% saving in review *work*, and it must not be presented as such. The grouping eligibility rule is appropriately conservative (high/disputed/unknown/no-peer stay individual; all 4 scope-sensitive rows are HIGH and individual), which limits the risk of hiding a hard case inside a group. Whether grouping actually helps a human reviewer, or merely re-bundles the same work, is untested.

A second demonstrated point, also recorded in the supplied material: an initial handoff defect — changing HIGH to DOCUMENTARY after risk calculation yielded EVIDENCE_ONLY — was caught, and a guard was added that recomputes expected risk from the admitted replay and refuses QUEUE_RISK_DRIFT. The 37/37 bounded checks in the supplied results, including that drift check, all pass, and a separate fresh process reported 7/7 deterministic output hashes identical. That is evidence the guard works on the tests supplied. It does not establish that the guard would catch a different kind of drift, or that external peer/cue authenticity is verified — the material itself says it does not establish that.

### 6.4 Demonstrated vs untested — summary table

**Demonstrated (on the supplied retained/synthetic data, as recorded):**
- Risk routing at medium/fine routes all 15 disputed Supported rows and all 4 scope-sensitive rows, where baseline/coarse routed none.
- Status, risk and release fields are unchanged by the routing/queue layers in the recorded outputs; 65/65 mechanical recheck equality is reported, with fresh reruns byte-identical on the files listed.
- Queue grouping reduces administrative units 53 → 41 at medium/fine, with 17 rows grouped, 36 individual, 12 evidence-only, and all 53 review rows retained.
- The drift guard refuses the specific HIGH→DOCUMENTARY handoff downgrade that was observed, on the supplied tests.
- Deterministic repeatability on the supplied runs (separate fresh process, identical output hashes, as recorded).
- Manifest/hash integrity for the handoff itself: all 8 files matched, and the zip copy of Strelka's report is byte-identical to the delivered report.

**Untested / not demonstrated (by the supplied material's own statements, and by my reading):**
- **Independent acceptance: NOT RUN.** No blind, independent examiner was activated for the routing or the queue, in the material supplied. The fixture is fresh but synthetic, authored by the same author, not blind.
- **Review burden / time saving: unmeasured.** No time, effort, or error-rate measurement for a human reviewer using the grouped queue versus the individual queue.
- **Semantic accuracy:** no semantic detector was introduced; the four fine-stage cues are manually curated. The routing does not establish whether a disputed S is actually wrong, or which side is right.
- **Fresh real evidence:** no fresh real case was run through the system in the supplied material; the fresh specimen is synthetic.
- **Native / live integration:** no established live RWOB/Muse integration is claimed in the material; the native interface is unqualified, and no external dispatch was made. The candidate is local.
- **Peer/cue authenticity:** the guard does not establish external peer or cue authenticity.
- **Generalisability:** all routing results are on the same retained 65 rows that were used to develop the approach. Performance on a new set of organisations, or on a different directory, is unknown.

### 6.5 My independent professional opinion

**Practical value — real, but narrow and administrative, not epistemic.**

The updated approach is useful as a *triage and handling* tool: it makes sure the rows where two independent reviewers disagree, especially where one side nevertheless called the field Supported, are not left in an evidence-only pile. That was a genuine weakness in the baseline/coarse routing, and the medium/fine routing fixes it on the retained data, without changing any status or releasing anything. The separation of status, priority, and release is the right design choice, and the material is unusually honest about it: priority is queue order, not truth, and DOCUMENTARY is evidence only, never approval.

The queue grouping is a smaller, plausible convenience: grouping 17 routine follow-up rows into 5 organisation folders should make a human reviewer's work easier to navigate, provided the grouping rule stays as narrow as recorded. I would not claim a productivity gain from it until it is measured on a fresh case with a human reviewer timing the work.

**Remaining limitations — the ones that matter most:**

1. **Nothing is adjudicated.** All 65 rows remain UNADJUDICATED in both GPOS files and in this comparison. The system routes work to a human; it does not do the human's job. Any presentation that implies the routing itself resolves a discrepancy would be misleading.
2. **Same-author, same-data validation.** The strongest results (15/15, 4/4, 12/12 fixture, 37/37 checks) are all on data and tests authored by the same side that built the approach, with no blind independent acceptance. That does not make them wrong, but it caps how much confidence they can carry. A blind fresh case is the next necessary test, not an optional extra.
3. **No measured benefit to a human reviewer.** The queue reduces wrappers, not rows. Until review time and error rate are measured, "22.6% fewer units" should be reported as exactly that, never as "22.6% faster" or "22.6% less work".
4. **The hard cases are still hard.** The version conflict (Gatehouse fee), the age conflicts (Redbird 12 vs 14; Equilibrium 15+ vs 18+), the source-view ambiguity, and the missing waitlist/fee/language facts are all still unresolved after routing. Routing puts them at the top of the pile; it does not answer them. Only confirmation with the organisations, or a primary register check, will.
5. **Scope and rubric need to be fixed before the next run.** The largest source of disagreement in this comparison was not facts but definitions: what counts as the listing (card vs whole page), what earns S vs P, and whether a group issue counts once or twice. The next version should freeze those definitions in advance, and record the listing unit for every row. Without that, a future "improvement" in agreement could simply be a change in rubric.
6. **Do not conflate risk with truth.** The material already warns against this, and I endorse that warning. A HIGH priority row is not a wrong row; a DOCUMENTARY row is not a correct row. That distinction needs to survive any summary, dashboard, or presentation to a reviewer.

**Overall judgement:** The updated SKG-1 approach is a credible, bounded, mechanical improvement to triage and handling, with its limits stated unusually clearly in its own records. It is not a verification system, not a substitute for human adjudication, and not yet independently accepted. Its practical value will be proven or not by a blind fresh case with measured human review time — that is the test I would run next, before any claim of release or acceptance.

## 7. Conclusions reached after seeing the GPOS material — for a labelled subsequent revision only

These are **not** changes to the original report. If the Owner wants a revised version, it should be labelled as a subsequent revision, dated, and state that these points were added after comparison with GPOS material.

1. **Gatehouse services (03-06): add Healing with Pride.** The directory tag is supported as a standalone 2SLGBTQIA+ group (8 weeks, adults 18+, virtual and in-person, updated 2026-12-01, verified independently by me on 2026-12-11). My original P should become S on the services criterion, with the note that the provider page itself says "6-week" in one block and eight weeks in the body.
2. **CTSACT delivery format (05-09): downgrade S to P.** A February 2025 Zoom group and old AGM minutes do not establish a currently running Zoom group. The phone intake and in-person elements remain supported; the "a therapy group runs virtually" element is not established as current.
3. **Equilibrium eligibility (02-07): flag, do not change.** Retain S for the directory's 18+ wording, and add a note that GPOS retained a 15+ representation from a provider facts page, which I did not find on re-opening that page on 2026-12-11. Confirm with the practice; do not change the directory on this evidence alone.
4. **Directory phones/emails (03-03, 04-03, 05-03, 05-04): qualify the M ratings.** Add: "No phone/email field on the organisation's card; the number/address appears in the directory page's aggregate footer block, without clear card-level attribution in the extracted text." This does not change the M status for the card, but it prevents the M from being read as "not on the directory page at all".
5. **Beaches cost (04-10): qualify the S.** Add the $50/session vs $50/hour unit ambiguity, and that duration is needed to equate the units.
6. **Equilibrium groups (02-06 / 02-09): count once.** In any summary, count the group omission as one shared issue, not as two independent errors.

No other status in the original report needs to change on the basis of the GPOS material I have seen. In particular, the Gatehouse fee (03-10) remains C, Redbird age (01-07) remains C, and the overall totals (S 22, P 21, C 10, M 12) remain the original report's totals, unless and until a labelled revision is issued.

## 8. What I could not verify, and what would help next

- I did not execute GPOS code, re-run the routing, or independently verify the 37/37 checks or the deterministic hashes beyond reading the recorded result files. Those results are reported here as *recorded*, not as independently reproduced.
- I independently re-verified only two new leads (Healing with Pride — confirmed; Equilibrium 15+ on the AI facts page — not found on re-open). Other GPOS leads (pet-loss expiry, CRPO re-open failure, Gatehouse fee version) are reported as GPOS recorded them, with their own caveats.
- The one document that would most help a next comparison is a short, plain-language definition sheet, agreed in advance: listing unit (card vs whole page), S/P/C/M thresholds, how to count a shared issue across criteria, and what counts as a version conflict. That would remove most of the RUBRIC/SCOPE/SOURCE_VIEW disagreement in a future run.
- For SKG-1, the next evidence needed is: (a) a blind fresh case, with an independent examiner who did not author the fixture; (b) measured human review time and error rate, grouped vs individual queue; (c) a live-source re-check of the three unresolved factual conflicts (Gatehouse fee, Redbird age, Equilibrium age) with the organisations, through the normal RWOB confirmation route — not by this review.

---

*End of internal comparative assessment. Original professional report for Cody preserved unchanged. Human review remains required before any listing change.*
