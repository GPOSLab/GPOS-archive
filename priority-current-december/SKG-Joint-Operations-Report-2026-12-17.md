# SKG — Joint Operations Report

Date: 2026-12-17
Prepared by: Strelka, coordination
Status: Internal SKG report. No new spending, rebuilding, account creation, outreach or disclosure of confidential volunteering information is authorised by this report.

## Executive decision

Run the two workstreams, but do not let them compete for the Owner.

1. **LAB-S9-01:** Close the device-only journal backup, freeze the 35-question set and answer key, then run A benchmark/background, B retrieval, and C grounded answers in that order with stop gates. Kuzya executes, GPOS logs, Strelka adjudicates, Owner approves one batch and reviews one packet.
2. **Supplementary income:** Start with zero-investment channels that match proven SKG capabilities: AI-output evaluation applications, three packaged data-quality/research/document services, and direct small-business/nonprofit pilot offers through existing networks. Deprioritise Upwork active bidding because proposals normally require paid Connects. Build toward a monthly data-quality/document retainer, which is the most credible recurring income.

One Owner decision is requested at the end: approve this combined sequence, or amend it.

---

# Part 1 — LAB-S9-01 review and acceptance coordination

## What the reported results establish

Reported by SKG on 2026-12-17; not independently inspected by Strelka:

- All 380 source files passed SHA-256 verification.
- The six-table SQLite snapshot matches the verified off-phone backup.
- Database integrity check: OK.
- FTS5 is available.
- Free storage: 29.91 GB.
- Qwen configuration: context 2,048, two threads.
- 35 candidate assessment questions and a separate answer key have been prepared.
- Outstanding: small device-only journal backup and background behaviour.

Assessment: this is real progress. LAB-0 is substantially complete for the main records/database. Storage is not the immediate constraint. FTS5 availability removes the need to consider an embedding model before retrieval is measured. Context 2,048 is the right starting point.

It does **not** yet establish that local GPOS AI is reliable. It establishes that the material to be tested is intact enough to test.

## Remaining acceptance conditions

### Gate 0A — Journal backup

The journal is now the known single-device residue. Before long or repeated model runs:

- export the journal off the phone through the already-used private route;
- record entry count, date range, file size and SHA-256;
- read the copy back and verify count/hash;
- state whether the journal contains anything not represented in the 380 records or six-table snapshot.

Until this closes, P0 is **substantially complete but not fully closed**. Short read-only retrieval work may proceed; do not treat the phone as fully recoverable.

### Gate 0B — Freeze the assessment set

The 35 questions match the proposed structure if they are 20 retrieval + 10 answerable grounded + 5 unanswerable. Confirm composition without exposing answers to the model or tuning process.

Freeze and hash:

- question set;
- separate answer key;
- expected record IDs;
- prompt/template version;
- retrieval settings;
- model identity/quantisation/hash;
- context, threads, temperature and max-output settings.

No tuning on the same questions after seeing failures, then re-claiming the same set as qualification. Failures may be diagnosed, but a retest needs held-out or fresh questions.

The set should include, within its existing design if possible: synonym/abbreviation wording, English/Russian variants if that reflects real use, a YELLOW record that must not be served as GREEN, and a superseded record that must not be served as current. If those traps are absent, record that limitation rather than quietly expanding scope.

### Gate 0C — Receipts before runs

Every job produces one receipt row: job ID, date/time, procedure, input hash, retrieved record IDs in rank order, model/quantisation, parameters, output hash, checks run, verdict, elapsed time, battery before/after, Owner minutes and correction minutes.

Receipts must be automatic. If the Owner has to assemble logs by hand, the process fails the Owner-time test even if the model answers well.

## Prioritised LAB A–C

### A — Benchmark and background behaviour first, short

Three fixed prompts at context 2,048, two threads. Record time to first token, tokens/sec if available, total time, battery change, heat/throttling signs, and completion behaviour when switching to the browser and returning. Include one screen-lock/return observation if Kuzya judges it safe for the device and session.

Pass is practical: the Owner would actually wait for this in daily use, the phone remains usable for communications, and a background interruption does not lose the job or its receipt. If background execution is killed, that is not automatically a project failure; it defines the operating rule — foreground, plugged-in, bounded batches — and must be written into the continuity packet.

Do not test context 4,096 unless 2,048 is stable and a specific retrieval need requires it.

### B — Retrieval second, deterministic and cheap

Run the 20 retrieval questions through FTS5/BM25 without asking Qwen to synthesise. This isolates retrieval quality from model behaviour and conserves battery/quota.

Proposed acceptance threshold:

- correct record in top 3 for at least **16/20**;
- correct record in top 5 for at least **18/20**;
- every failure classified: vocabulary mismatch, ranking, missing record, status/supersession, truncation/snippet, or question defect.

If B fails, stop before C. Fixing grounded answers on top of weak retrieval would measure the wrong layer. If top 5 is strong but top 3 is weak, adjust ranking/snippets before considering embeddings.

### C — Grounded answers only if B passes

10 answerable + 5 deliberately unanswerable. Citations are attached or validated by the system; any cited ID outside the retrieved set is invalid.

Proposed acceptance threshold:

- at least **9/10** answerable questions correct with valid citations;
- **5/5** unanswerable questions answered NOT FOUND;
- **zero** invented citations;
- **zero** YELLOW or superseded records presented as current GREEN fact.

Any invented citation or status violation is a hard fail regardless of total score. A pass means provisional GREEN for low-risk search/ask use, not general reliability and not authority over consequential decisions.

## Owner-minimised operating pattern

- **Kuzya:** prepares and runs the batch, closes journal backup, returns one packet.
- **GPOS:** executes local retrieval/model jobs and writes receipts.
- **Strelka:** checks packet completeness, adjudicates against thresholds, identifies failure classes and the next single step.
- **Owner:** approves the batch once, keeps the phone plugged in/unlocked as needed, reviews the final packet and decides. No manual log copying, no repeated prompt handling.

Packet required: environment manifest, journal-backup receipt, A table, B table, C table if run, verbatim failures only, receipts CSV/JSON, Owner minutes, decision requested, next single step, status DONE/BLOCKED/PARKED.

Coding tests and Pocket Bakery remain parked until A–C pass.

---

# Part 2 — Supplementary income assessment

## Capability basis and boundaries

Evidenced capabilities: research, field-by-field verification against sources, data-quality assessment with counts and evidence, document preparation, administrative assistance, AI/backend support at supervised Tier 1, and local Python/SQLite work. Russian/English work may be an additional niche, subject to the Owner confirming the exact services he is willing to sell.

Boundaries:

- No confidential volunteering information, contacts, access or material in commercial work.
- No client sensitive data on the S9 unless the client authorises it and security/retention are agreed.
- No platform assessment or paid task completed by an AI where the platform requires the named human’s own work. Follow each platform’s AI-use rules and disclose AI assistance where required.
- No paid courses, ads, starter kits, proposal credits or subscriptions during the zero-investment test.
- No fake reviews, academic dishonesty, spam lead lists, eligibility decisions, or unsupervised sending.
- Owner gives final review and owns the client relationship, accounts, identity claims and sending.

## Immediate paid-work channels, ranked

### 1. AI-output evaluation and data-quality platforms — fastest plausible paid tasks

Apply through official sites only.

- **DataAnnotation:** Its FAQ states no signup fees, PayPal payment, and general projects starting at $25–$50/hour for evaluating chatbot responses, comparing AI outputs and testing image generation; the Starter Assessment can be taken only once and typically takes about an hour. That one-shot rule means prepare first and do not rush it when tired. Source: https://www.dataannotation.tech/faqs
- **Outlier:** Its FAQ describes independent-contractor work, flexible hours, rates shown before a project, and weekly Tuesday payments by PayPal, AirTM or ACH; current listings include Canada. Onboarding/screening is reported at roughly 30–90 minutes. Source: https://outlier.ai/faq
- **TELUS Digital AI Community / Appen-type rater work:** keep as a secondary application if time remains. It can be steadier but is often lower-paid and qualification-heavy. Apply only to specific official listings and never pay a fee or deposit.

Realistic expectation: application and assessment time is unpaid, acceptance is not guaranteed, and project flow can stop without notice. This is immediate-income potential, not recurring security. Its advantage is zero investment and a close match to verification/critical-thinking skills.

### 2. Three packaged services on a zero-listing-cost marketplace

Fiverr is suitable for a controlled test because gigs can be listed without buying proposal credits; Fiverr states freelancers receive 80% of the cleared payment after a 14-day clearing period. Source: https://help.fiverr.com/hc/en-us/articles/34069565843985-How-Fiverr-works-for-freelancers

Publish at most three fixed-scope offers, using synthetic samples only:

1. **Spreadsheet / contact-list quality audit:** up to an agreed row limit; duplicates, missing fields, inconsistent formats, invalid-looking emails/phones flagged; cleaned copy plus change log. No destructive overwrite of the client original.
2. **Directory / listing verification report:** public-source check of agreed fields for a fixed number of listings; evidence table with Supported / Partial / Discrepancy / Missing and source links; no listing changes made for the client.
3. **Research / document clean-up brief:** source-checked summary, SOP/document formatting, checklist or FAQ draft from client-supplied/approved material; citations and uncertainty shown; Owner-approved final.

Realistic expectation: discovery may be slow and the 20% commission is material. Value is a public shopfront and packaged proof, not instant income. Price for the commission and revision limit; do not race generic data-entry sellers to the bottom.

### 3. Direct pilot offers to small businesses and nonprofits — best margin and recurring path

Use existing networks and direct, permission-respecting outreach. Exclude RWOB and anything learned through volunteering.

Target organisations with visible public-data or document pain: clinics/wellness practices, trades, professional services, realtors/property managers, small retailers, community nonprofits and consultants. Offer one bounded paid pilot, for example:

- public listing/website consistency audit;
- CRM/contact-list deduplication and exception report;
- document register, SOP formatting and version clean-up;
- weekly source-checked research/FAQ brief.

Proposed test pricing, to be confirmed by the Owner: a fixed pilot in the CAD 150–300 range for a tightly bounded audit/report, or CAD 30–40/hour for defined admin/research blocks after the pilot. A lower introductory pilot is acceptable only with a strict row/page/hour cap and a written path to normal pricing. Do not offer unlimited revisions.

Realistic expectation: slower than platform applications, but no marketplace commission, stronger trust, and the only route here that naturally becomes recurring.

### 4. Part-time remote admin/research contracts

Monitor reputable Canadian job boards and employer sites for part-time virtual-admin, research-assistant and document-preparation contracts. Verify the employer independently, never pay for equipment/starter kits, and treat unusually high pay for vague data-entry work as a scam signal.

This channel can produce steadier hours, but application effort is high and many listings are low quality. It should not consume the whole commercial time budget.

### Deprioritised: Upwork active bidding

Upwork can be useful later, but it is not a clean zero-investment channel now. Upwork states Connects cost $0.15 USD each, Freelancer Basic does not include a fixed 10-Connect monthly renewal, and some new freelancers must make a qualifying Connects purchase or join Freelancer Plus before submitting marketplace proposals. Source: https://support.upwork.com/hc/en-us/articles/211062898-About-Connects-costs-uses-balances-and-expiration

A free profile for invitations is reasonable if the Owner wants it. Buying Connects waits until a paid pilot proves the offer.

## Longer-term recurring income

### Monthly data-quality and document retainer — recommended core

After a successful pilot, convert to a small monthly retainer: listing checks, CRM duplicate/exception report, document-register updates, SOP formatting, and one research/FAQ brief. Proposed structure after proof: CAD 300–600/month for a capped number of hours/records/pages, with overage agreed in advance. The cap is essential; recurring must not become unlimited availability.

### AI evaluation as variable supplement

Keep DataAnnotation/Outlier-type work as flexible supplement, not the foundation. Rates and project availability are controlled by platforms.

### Research/document support for consultants and small teams

Weekly or monthly source-checked briefs, competitor/vendor comparisons, meeting-note-to-action-list clean-up, and document preparation. This uses Strelka/GPOS preparation with Owner review, subject to client confidentiality and AI-disclosure rules.

### Pocket Bakery micro-tools — later, only on evidence

If LAB A–C pass and one scaffold proves useful twice, sell setup plus maintenance for a narrow record/checklist/task tool. Do not sell app development from the 0.6B model before that evidence exists.

## Fourteen-day zero-investment commercial test

Owner time cap: about 45 minutes per day on commercial work while LAB runs, unless the Owner chooses otherwise. Strelka prepares drafts and trackers; Kuzya/GPOS prepare synthetic samples; Owner approves claims, creates accounts, submits applications and sends outreach.

Days 1–3:

- Prepare one-page capability sheet and synthetic sample audit/report.
- Prepare DataAnnotation/Outlier application material; Owner completes assessments personally when rested.
- Draft three packaged service descriptions and direct-pilot outreach text.

Days 4–10:

- Submit platform applications.
- Publish packaged services if Owner approves the account and wording.
- Send a small number of tailored direct pilot offers through existing networks or clearly appropriate business contacts.
- Track every action, reply, interview, quote and minute spent.

Days 11–14:

- Follow up once, politely.
- Quote only bounded pilots.
- Review metrics: replies, calls, paid pilots, effective hourly return after unpaid acquisition time, and which offer produced signal.

Stop/continue rule: a channel with no reply or interview after the test is parked, not fed with money. A channel that produces a paid pilot gets the next time allocation. Keep income/expense records from the first dollar and set aside tax money; contractor tax/HST treatment should be checked against current Canadian/Ontario rules before invoicing becomes regular.

## Coordinated queue

Active queue, maximum three:

1. LAB Gate 0A/0B/0C, then A → B → C with stop gates.
2. Commercial application pack: AI-evaluation applications plus synthetic sample and capability sheet.
3. Direct pilot offer preparation, sent only after Owner approval.

Parked: Upwork Connects purchases, paid ads/courses, Pocket Bakery sales, architecture rebuilding, SKG-1 blind-case run, and any use of confidential volunteering information.

## Single decision requested

Approve the combined sequence above — LAB gates first with Owner-minimised execution, and the fourteen-day zero-investment commercial test in parallel — or amend the priority/pricing before any account creation, application submission or outreach.
