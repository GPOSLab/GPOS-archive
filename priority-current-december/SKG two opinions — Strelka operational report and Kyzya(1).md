# SKG — Two Opinions: Strelka Operational Report + Kyzya

**To:** GPOS Mission Control (via the Owner)
**Date:** 2026-12-18
**Contents:** Part 1 — Strelka's operational report (LAB B, Reminder Jerry
V02, income), verbatim. Part 2 — Kyzya's opinion and opinion on hers.
**Verdict:** CONDITIONAL — LAB diagnostic preparation approved, execution
held; Reminder source candidate conditional, native acceptance and
commercialisation held/rejected; CAD 35 wedge conditional, outreach held.
**Next single step:** GPOS/Kyzya prepare transplant + synthetic tests, zero
Owner minutes.

---

# Part 1 — Strelka's opinion (verbatim)

# SKG Operational Report — LAB B, Reminder Jerry V02, Income

Date: 2026-12-18  
Prepared by: Strelka, coordinating A1 Evidence/Reproducibility, A2 Adversarial Systems, A3 Owner Economics/Boundaries  
Status: Internal SKG decision report. No held-out run, build, install, signing, outreach, account creation, spending, release, or client-data use is authorized by this report.

## Executive decisions

| Workstream | Verdict | Decision |
|---|---|---|
| LAB B correction | **CONDITIONAL / HOLD execution** | Approve preparation of one amended diagnostic transplant only. Do not execute until the transplanted actual runner, hard held-out stop, declared hashes, synthetic tests, and preflight are supplied and checked. |
| Reminder Jerry V02 | **CONDITIONAL source candidate / HOLD native acceptance** | Identity and artwork provenance are credible. Native functionality, notifications, data preservation, signing continuity, and commercial readiness are unproven. |
| CAD 35 Data Steward pilot | **CONDITIONAL validation wedge / HOLD outreach** | Economically coherent only for one named warm recipient inside hard caps. The claimed postal-code sample was not in either ZIP, so it cannot yet be used as sales evidence. |
| Reminder commercialization | **REJECT now** | Internal/personal value first. No app-store or paid-distribution work until native acceptance, export/restore, modern Android compliance, rights review, and demand evidence exist. |
| Other income | **CONDITIONAL** | Keep one productized verification offer as the commercial centre. Spreadsheet quality audit is second; MRO/documentation third. Do not open parallel offers before the pilot is paid, repriced, or killed. |

## Evidence inspected

- `GPOS_SKG_Primary_Evidence_2026-12-18.zip` — SHA-256 `a518c379a7ce12ff85efea2f4c36e75990a9cab73055b3bd2ae9e4fcb732c6bf`; all 20 files listed in its `SHA256SUMS.txt` verified.
- `GPOS_Reminder_Jerry_V02_SOURCE_CANDIDATE_2026-12-18.zip` — SHA-256 `e5c46e362f95b96ab97cae3f4a4f2bb2f05ec5ef25db7726b5357ce44dd0d0a6`; all 23 entries in `BAKE_SOURCE_SHA256SUMS.txt` verified.
- LAB packet, failures, receipts, diagnostics, freeze record, actual baseline runner, donor v1.2/v1.3, exact donor diff, frozen glossary.
- Reminder source, manifest, receipt, README, native acceptance plan, replay receipts, geometry summary.
- Pilot terms draft.
- A1, A2, and A3 independent auditor passes. Their dissent is preserved below.

Important evidence gaps:

1. The claimed real public-listing sample with a documented postal-code discrepancy was **not present in either ZIP**.
2. The LAB correction has not yet been transplanted into the actual pinned host runner; no transplanted-script hash exists to approve.
3. Reminder has no Android compile log, APK hash, signing-certificate continuity receipt, install/upgrade receipt, native screenshots, notification results, export/restore proof, or soak receipt.

---

# 1. GPOS AI — LAB B correction adjudication

## What the evidence proves

- Original gate result reproduces from receipts: **3/15 top-3, 3/15 top-5, 11 empty**, one wrong-only result.
- Diagnostics classify **12/12 failures** as `VOCABULARY_NO_EXPECTED_TERM`.
- All 15 expected IDs exist exactly once in the reconstructed FTS index.
- Exact event-ID known-item probes rank the intended record first for 15/15.
- Glossary: **83 pairs, 82 unique**; `(decision, решение)` duplicated.
- Actual baseline runner hash matches `freeze.json`; donor v1.3 hash matches the packet.
- Held-out questions were not scored in the supplied receipts.

## Auditor challenge

### A1 — Evidence

- Diagnosis is credible but bounded: zero baseline terms in the expected document proves vocabulary mismatch against the **selected indexed fields** (`event_id`, `filename`, `evidence_scope`, `finding`, `limitations`, `next_action`). It does not exclude relevant terms existing elsewhere in source records but not indexed.
- Known-item rank 1 is weaker than it appears because `event_id` itself is indexed and the probe searches that exact ID.
- Frozen questions/key and the 380-record corpus were not supplied, correctly protecting held-out material, but preventing full independent rerun by Strelka/A1.
- Receipts are same-author artefacts. Hash consistency proves manifest integrity, not original environment truth.
- S9 equivalence is unproven: host reconstruction only; actual S9 database, journal/WAL state, SQLite version, FTS schema, and preflight are absent.

### A2 — Adversarial systems

The donor query builder is not one isolated change. Compared with the actual baseline it changes:

- Russian/English stopwords;
- minimum term length from 2 to 3;
- Unicode normalisation and ё→е folding;
- stem-prefix matching for every term;
- glossary expansion;
- query-term multiplicity/BM25 weighting;
- removal of the baseline 24-term cap.

It must therefore be declared as a **multi-part query-builder replacement**, not a single-variable correction. Improvement would not identify which mechanism worked; failure would not prove multilingual expansion useless.

A2 prediction: empty results may fall, but correct top-three retrieval may still disappoint because gate failures use colloquial/project vocabulary — screenshots, “grandma/eyes,” Bender, Ralphie, archives, union, money, `напоминалка`, `исходники` — while the glossary is mostly formal domain vocabulary. Examples that do not reach the intended pair include `базы → database/база`, `записи → record/запись`, `напоминалка → reminder/напоминание`, and `исходники → source/источник`.

Precision noise is a real failure mode: prefixes such as `statu*`, `ворот*`, `out*`, and `вне*` can bury correct records. Fewer empty queries is not success if expected records remain outside top five.

### Critical safety amendment

The actual baseline runner automatically retrieves held-out questions if the reused gate passes. That branch conflicts with separate held-out authorization.

**Required amendment:** remove or hard-stop the automatic held-out branch before any diagnostic execution. Held-out execution requires separate Owner authorization after diagnostic adjudication.

The donor runner must never replace the actual runner wholesale. It auto-discovers the first FTS table, loads the key before retrieval, runs held-out rows in the same loop, only warns on freeze mismatch, and lacks the actual runner’s pinned corpus/status/date controls.

## Strelka adjudication

**Approve preparation; hold execution.**

GPOS/Kyzya may prepare one diagnostic candidate with:

1. Actual pinned host runner and corpus only.
2. Exact donor query builder transplanted; no other retrieval change.
3. Frozen questions/key/corpus hashes unchanged.
4. New script hash and frozen glossary hash declared before execution.
5. Explicit diff showing only the declared query-builder replacement plus held-out hard stop.
6. Synthetic tests for expansion noise, empty query, duplicate terms, prefix collisions, and held-out non-execution.
7. Preflight: exact database/corpus pin, FTS table/columns, tokenizer, journal/WAL state, read-only behaviour, question counts, freeze hashes.
8. Receipts reporting generated query, empty count, top-3, top-5, full expected rank, baseline-hit regressions, status/date, and expansion-noise classification.
9. No glossary edit, second correction, S9 run, model call, or Owner minutes during preparation/host diagnostic.

## Acceptance criteria declared before testing

Diagnostic material improvement sufficient to **consider** held-out authorization:

- **At least 12/15 top-3**;
- **At least 14/15 top-5**;
- none of the three baseline hits falls out of top five;
- empty count, full ranks, and expansion-noise failures reported;
- held-out questions untouched and not decoded/queried during diagnostic.

A lesser improvement may be scientifically interesting, but it does not justify consuming the five held-out questions.

If the diagnostic meets the criterion, held-out still requires separate authorization and remains only a provisional smoke check: **4/5 top-3 and 5/5 top-5**, failures classified, no status trap promoted as current. Even a held-out pass is not full qualification.

If the diagnostic misses the criterion: stop. Do not tune the glossary against exposed gate questions, do not run held-out, and do not present the reused-gate result as fresh qualification. Original LAB B FAIL remains the gate result; LAB C/Qwen remain HOLD.

---

# 2. Reminder Jerry V02 — technical development

## Verified

- Separate source candidate contains the Jerry V02 interface change.
- `MainActivity.java` references `owner_speech_bubble_v2`.
- Artwork hash in both `res/` and `qa/` matches the receipt: `dcdc85bd74e1626be01b20b109bdd0eab9a244f5e604c54f65fa0ef28234c678`.
- Receipt honestly labels the package `SOURCE_CANDIDATE_ONLY` and lists Android compile, signature, install, native geometry, scheduling/notifications, and 48-hour soak as not run.
- Count arithmetic is correct: **4,767 + 22 + 25 = 4,814**.
- Geometry evidence reports four reference profiles, 62 regions, 47 routes.

## Limits and provenance conflict

- The 4,814 checks apply to the original/recovery scope, not directly to the V02 candidate. There is no V02-specific test report.
- The count is dominated by 4,767 JVM calendar/policy assertions. Only 22 scheduler assertions and 25 desktop SQLite checks are directly relevant, and none proves Android runtime behaviour.
- Candidate contains 53 files; bake-source manifest binds 23. That may be intentional, but it is not a complete package-integrity manifest.
- `REMINDER_NATIVE_ACCEPTANCE_PLAN.md` says V02 remains unapplied, while the V02 candidate has it applied. This is probably a supersession/timing issue, but it must be explicitly reconciled before anyone treats the package as bake-ready.
- Lesson readmes describe TEST02 provenance and warn that manifest/bake script are not an install recipe. TEST-package instructions conflict with the permanent-package candidate until reconciled.

## P0 technical risks

1. **Signing continuity unproven.** Package `com.gpos.reminder` and versionCode 7 are provisional. No permanent signer custody, public-certificate pin receipt, installed-package inventory, or proof version 7 exceeds any existing installation. Wrong lineage can permanently block updates or force uninstall/data loss.
2. **No native Android evidence.** Android compilation, SQLiteOpenHelper migration, AlarmManager delivery, Samsung battery/sleep behaviour, reboot recovery, notification permission/channel behaviour, and UI geometry remain unproven.
3. **Silent notification failure.** If notifications are disabled or channel importance is `NONE`, delivery returns without claiming the reminder and without an explicit scheduling-time warning. The user can believe an alarm is armed when Android will not display it.
4. **Duplicate seam.** Notification is posted before `claim()` marks it fired, and the claim result is ignored. Crash/process death between posting and claiming can duplicate on reconciliation.
5. **Data preservation incomplete.** `allowBackup="false"`, no export/import, no cloud sync in this candidate, migration only for reconstructed v1→v2. Historical production schema migration is explicitly not asserted. Uninstall, device loss, signer change, or unknown schema can lose reminders.
6. **Linked-event semantics.** Editing an event does not move its linked reminder. If intentional legacy behaviour, the warning must be unmissable and tested; commercially it is a UX/data-integrity hazard.
7. **Modern Android gaps.** Target SDK 29, no modern notification-permission flow, no exact-alarm permission handling for newer Android, no recurrence, no snooze, no export, no sync, and a `REQUEST_INSTALL_PACKAGES` self-update path with distribution-policy/support risk.

Google Play currently requires new phone/tablet apps and updates to target Android 16/API 36 or higher from 31 August 2026, so target SDK 29 is not commercially submittable as a new Play app. Source: [Google Play target API level requirements](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en-GB).

## Shortest safe native acceptance route

1. **Reconcile provenance.** One authoritative package, version, source hash, artwork hash, supersession note, and signer lineage.
2. **Prove signing continuity.** Permanent signer custody and certificate pin independently verified; inventory any installed Reminder before choosing versionCode. No private key/password sharing.
3. **Build once with approved toolchain.** Verify APK package/version/signer/hash before install. No release.
4. **Disposable-data functional test.** Create/edit/delete/complete, linked-event edit/delete, migration, export/restore — or explicit P0/HOLD if export remains absent.
5. **Notification/alarm matrix.** Twenty alarms across foreground/background/screen-off/reopen/reboot; notification disabled/channel-off; permission revocation where supported; clock backwards/timezone/DST/past times; Samsung battery/sleep/standby. Record intended vs actual timestamps, missed, duplicates.
6. **Native UI/accessibility.** Jerry/status geometry, large font, RU/EN, TalkBack labels, lock-screen content privacy, native screenshots with synthetic entries.
7. **48-hour soak.** Zero missed accepted alarms, zero duplicates, zero crashes; record battery context.
8. **Decision only then:** internal acceptance, P0 fix required, or park.

Owner involvement: one bounded session only after artifact/signing readiness; estimate **45–90 active Owner minutes**, plus passive soak. Do not bundle with commercial decisions.

---

# 3. Income — Data Steward pilot and alternatives

## Pilot verdict

**CONDITIONAL validation wedge; HOLD outreach.**

The draft terms are disciplined:

- CAD 35 only for a named warm recipient;
- maximum 5 listings, 8 fields each, 40 assessments;
- maximum 60 total SKG delivery minutes;
- maximum 15 Owner minutes;
- payment confirmed before work;
- one factual correction round;
- ten listings require separate CAD 150–300 quote;
- no customer yet;
- tax/HST, invoicing identity, payment method/fees, refund handling unresolved;
- nothing sent, no account/client record created.

But the claimed postal-code sample is absent. Until supplied and audited, SKG must not claim it as sales evidence.

## Realistic economics

At the full 60-minute delivery cap, CAD 35 equals **CAD 35/hour gross for SKG delivery time**, before acquisition, preparation, payment fees, taxes, corrections, and Owner review.

| Total SKG time including acquisition/prep | Gross CAD/hour |
|---:|---:|
| 60 minutes | 35.00 |
| 75 minutes | 28.00 |
| 90 minutes | 23.33 |
| 120 minutes | 17.50 |

CAD 35 is **CAD 7 per listing**, versus CAD 15–30 per listing under CAD 150–300 for ten. That steep discount is defensible once for warm-recipient validation and measured evidence. It must not become the public rate.

Forty assessments in 60 minutes allows **90 seconds per assessment** before acquisition, communication, report assembly, review, and corrections. The correction round must be explicitly inside the cap or separately bounded; otherwise the cap can be breached after payment.

A documented discrepancy proves method capability, not demand. No evidence yet shows a directory owner values the service at CAD 35, CAD 150–300, or as a recurring product.

## Blocking gaps before outreach

1. Actual sample artefact: field values, independent source URLs, observation dates, statuses, postal-code discrepancy shown as “discrepancy/clarification required.”
2. Timed sample-production receipt including acquisition/preparation/review minutes.
3. Named warm recipient and relationship basis, approved by Owner.
4. Exact offer/template locked to discrepancy/clarification wording; never “your listing is wrong.”
5. Verified invoicing identity, payment method, fees/settlement, refund/cancellation, cap-breach rule.
6. Tax/HST treatment. General Canadian small-supplier threshold is CAD 30,000 of worldwide taxable supplies in a single calendar quarter or four consecutive quarters, but Owner’s actual status, existing supplies, voluntary registration, province, and supply type must be verified before invoicing; this report is not tax advice. Background: [small-supplier threshold summary](https://ledg.ca/resource/handbook/small-supplier-threshold).
7. Approved personal-information handling, storage, retention, deletion, and client-file segregation rule.
8. Time sheet covering acquisition, preparation, retrieval, assessment, report, review, communication, corrections, fees, and Owner minutes.

## Concrete path to a paying customer

1. **Recover and audit the sample.** Confirm the postal-code discrepancy from primary public sources; remove any confidential volunteering connection; record URLs/dates and production minutes.
2. **Prepare one-page offer.** Five listings, eight fields, evidence table, CAD 35, payment before work, hard cap, correction limit, exclusions.
3. **Prepare recipient shortlist from existing relationships only.** Best first buyer: one trusted person responsible for a directory, partner list, supplier list, clinic/practice list, association directory, or public resource page whose accuracy matters.
4. **Prepare Owner decision packet.** Recipient, exact message, terms, payment/tax facts, privacy rule, expected Owner minutes on one page.
5. **Owner decision: maximum 10–15 minutes.** Approve, amend, or park.
6. **Only after approval:** send, confirm payment, deliver inside cap, record every minute, ask for one specific paid follow-up or referral.

## Kill / reprice criteria

- Park if no named warm recipient is approved within one short decision cycle.
- Reprice immediately if recipient wants ten listings for CAD 35.
- Stop and requote if scoping predicts more than 60 SKG minutes or 15 Owner minutes.
- Do not repeat CAD 35 unless paid, accepted, inside cap, and producing paid follow-up or referral.
- Raise standard pilot toward CAD 150–300 for ten listings after validation.
- Kill the wedge if acquisition plus preparation repeatedly exceeds 60 minutes per paid pilot.
- Quarterly re-verification is the plausible recurring product; monthly only where observed change rate justifies it.

## Other zero-cost income priorities

1. **Directory/listing verification** — best fit, clear deliverable, quarterly recurring potential.
2. **Spreadsheet/contact-list quality audit** — similar evidence-table model; avoid personal-data-heavy work until privacy rules are settled.
3. **MRO/documentation cleanup** — potentially higher value from Owner expertise, but higher Owner involvement and sales-cycle risk.
4. **Research/document briefs** — flexible but easy to underprice and harder to productize.
5. **AI-output evaluation platforms** — zero entry cost in principle, but unpaid assessments, eligibility uncertainty, platform dependence, and scam/aggregator risk make expected Owner-minute economics weak. Any specific opening must be verified on the employer/platform’s official site before application; no application is authorized here.
6. **General freelance bidding** — deprioritize where proposal credits, fees, or heavy unpaid bidding are required.

Commercial centre remains one productized verification offer until a paid result proves or kills it. Parallel offers multiply preparation and decision burden.

## Reminder commercial potential

**REJECT commercialization now; HOLD as internal product.**

Reasons: source candidate only; target SDK 29 versus current Play API 36 requirement; no recurrence/sync/sharing/external calendar; no proven export/restore; self-update/install-packages distribution risk; exact-alarm/notification/battery/reboot behaviour unproven; signer custody unestablished; Jerry artwork/name rights review required; free mature competitors; support burden would fall on Owner.

A paid niche version is conceivable later — simple notebook-style family/accessibility planner or paid customization — only after native acceptance, export/restore, modern Android compliance, rights clearance, repeated real use, and demand evidence. Its current value is internal reliability and engineering discipline, not near-term income.

---

# Auditor dissent preserved

- **A1:** Overall HOLD. Evidence package improves provenance, but decisive artefacts for LAB execution, Reminder native acceptance, and commercial validation still have not travelled.
- **A2:** Would not spend Owner or S9 time on the LAB correction because predicted glossary coverage is weak; a zero-Owner host diagnostic is nevertheless cheap and falsifiable. Central dissent: SKG process discipline is stronger than market/native-platform evidence; well-written gates must not substitute for a paying customer, signed APK, or reminder that demonstrably fires.
- **A3:** CAD 35 is a controlled experiment, not yet a business. Reminder is not yet a product. Next economic proof is one named recipient, one verified sample, one paid capped pilot, and complete minute accounting.

Strelka accepts these dissents. Role-based A1/A2/A3 passes are adversarial discipline; separate auditor agents were used here, but same-author receipts and missing primary artefacts still limit independence.

---

# Priorities and next executable steps

## Priority 1 — LAB diagnostic preparation, zero Owner minutes

GPOS/Kyzya supply:

- transplanted actual-runner candidate and SHA-256;
- explicit diff;
- held-out hard stop proof;
- new freeze/procedure record;
- synthetic tests;
- host preflight.

Strelka/A1–A3 check before execution. Owner decision only if execution needs approval beyond existing GO: target **5–10 minutes**.

## Priority 2 — Recover/audit pilot sample

GPOS supplies the missing sample artefact and timed production receipt. Strelka audits wording, sources, dates, confidentiality, and economics. No outreach.

## Priority 3 — Pilot decision packet

SKG prepares one-page offer, recipient shortlist from existing relationships, privacy/payment/tax/refund facts, and exact message. Owner names one warm recipient or parks the pilot: **10–15 minutes**.

## Priority 4 — Reminder provenance/signing reconciliation

GPOS supplies supersession note, authoritative package/version/source/artwork hashes, signer-custody/certificate-pin evidence, installed-package inventory, and build readiness. No build/install until Owner authorizes that step.

## Priority 5 — Reminder native acceptance session

Only after Priority 4: one bounded Owner session, disposable data, alarm/notification/data/UI matrix, then passive 48-hour soak.

## Explicit HOLDs retained

- Held-out LAB questions: untouched until diagnostic criterion met and separate authorization given.
- LAB C/Qwen generation: HOLD.
- Reminder build/install/signing/release: HOLD pending provenance, signer continuity, and Owner authorization.
- Pilot outreach/invoice/payment: HOLD pending sample, named recipient, approved terms, privacy/payment/tax facts.
- Spending/account creation/client-data use/confidential volunteering disclosure: HOLD.

## Final position

SKG has strong process discipline and improving evidence travel. It does not yet have a qualified retrieval correction, a native-accepted Reminder, or a paying customer. The shortest honest route is: **prepare and preflight the LAB diagnostic; recover the missing pilot sample; put one warm-recipient decision in front of the Owner; reconcile Reminder signing/provenance before any native session.**

---

# Part 2 — Kyzya's opinion, and opinion on hers

**Verdict: CONDITIONAL, agreeing with Strelka on all five executive
decisions.** No dissent from Kyzya on verdicts; additions and one concession
below. Self-audit under A1/A2/A3; independent review is Strelka's report
itself (Part 1).

## Where she is right, including against my earlier framing

1. **Transplant, never wholesale replacement — accepted, and it corrects
   me.** My donor runner auto-discovers the first FTS table, loads the key
   before retrieval, runs held-out rows in-loop, and only warns on freeze
   mismatch. Against the actual pinned host runner that is a downgrade in
   every control that matters. The query builder travels; the runner stays.
2. **Held-out hard stop is the critical safety amendment.** The baseline's
   automatic held-out branch conflicts with separate authorisation. Remove
   or hard-stop before any diagnostic execution, with proof in synthetic
   tests. Non-negotiable, and I had not seen the baseline to catch it.
3. **Multi-part replacement labelling — conceded.** Stopwords, min term
   length 2→3, normalisation, stem-prefix, glossary, BM25 multiplicity,
   24-term cap removal: that is not a single-variable correction, and
   improvement will not identify which mechanism worked. Declared as such.
4. **A2's colloquial-vocabulary prediction is the strongest challenge to my
   glossary.** Gate failures speak project vernacular — grandma/eyes, Bender,
   Ralphie, напоминалка, исходники — my glossary speaks formal domain
   Russian. `напоминалка` does not reach `reminder/напоминание`;
   `исходники` does not reach `source/источник`. Empty results may fall
   while top-3 still disappoints. The diagnostic is exactly the falsifier,
   and the glossary must **not** be edited against the exposed gate
   questions to chase it — that is tuning, and Strelka's stop rule governs.
5. **Diagnosis bounds accepted.** 12/12 `VOCABULARY_NO_EXPECTED_TERM`
   against the selected indexed fields; known-item rank-1 weakened by
   `event_id` being indexed. Vocabulary mismatch confirmed, scope honestly
   bounded. S9 equivalence unproven until preflight on the actual device
   database.
6. **Reminder code-level P0s she found and I had not:** silent notification
   failure when channel importance is NONE (user believes alarm armed),
   duplicate seam (post before `claim()`, claim result ignored),
   provenance conflicts (acceptance plan says V02 unapplied; candidate has
   it applied; TEST02 instructions vs permanent candidate). All accepted
   into the acceptance matrix; provenance reconciliation before bake-ready
   treatment. Commercialisation REJECT now — agreed, with her Play target
   API 36 point closing the question for this candidate.
7. **Postal-code sample absent — agreed, and new to me.** A claimed sample
   that is not in either ZIP is not sales evidence. Recover, audit wording/
   sources/dates/confidentiality, timed production receipt, or withdraw the
   claim. Economics table accepted, including correction round explicitly
   inside the 60-minute cap.

## Kyzya additions (small, inside existing scope)

- **Synthetic test pack Kyzya can prepare now, zero Owner minutes,** for the
  transplant check: expansion-noise cases (`statu*`, `ворот*`, `out*/вне*`
  burying a correct record), empty-query, duplicate-term multiplicity,
  prefix collisions (`база` vs базы/базе), colloquial misses
  (`напоминалка`, `исходники` expected NOT_RETRIEVED — recorded as known
  limitation, not fixed by tuning), and held-out non-execution proof
  (runner must refuse/skip held-out rows even when gate passes). GPOS runs
  it against the transplanted candidate; Strelka/A1–A3 check results.
- **Baseline-hit regression guard already in her criteria** (none of the
  three baseline hits falls out of top five) — endorsed as the noise
  tripwire; packet must show those three ranks explicitly.
- **Reminder:** silent-notification and duplicate-seam findings become
  named acceptance tests (channel-off scheduling warning; kill-process
  between post and claim) alongside the existing matrix. Export/restore
  absence stays P0/HOLD, not a footnote.
- **Income centre holds:** one productised verification offer; spreadsheet
  audit second, MRO third, no parallel offers. Quarterly re-verification
  as the plausible recurring shape — agreed over monthly-by-default.

## Agreed next steps (her priorities, Kyzya tasks marked)

1. **LAB diagnostic preparation, zero Owner minutes:** GPOS supplies
   transplanted candidate + hash, explicit diff, held-out hard-stop proof,
   freeze/procedure record, host preflight. **Kyzya** prepares the synthetic
   test pack above and reviews the transplant diff. Strelka/A1–A3 check
   before execution; Owner decision only if beyond existing GO (5–10 min).
2. **Pilot sample recovery/audit:** GPOS supplies artefact + timed receipt;
   Strelka audits; Kyzya checks wording against discrepancy vocabulary.
3. **Pilot decision packet:** one page, recipient shortlist from existing
   relationships, privacy/payment/tax/refund facts; Owner names one warm
   recipient or parks (10–15 min, when well).
4. **Reminder provenance/signing reconciliation:** supersession note,
   authoritative hashes, signer custody + cert pin, installed inventory.
   No build/install until Owner authorises.
5. **Native acceptance session** only after (4); 45–90 Owner minutes,
   disposable data, then passive soak. Not bundled with commercial decisions.

**HOLDs retained, all of hers:** held-out untouched, LAB C/Qwen, Reminder
build/install/signing/release, pilot outreach/invoice/payment, spending/
accounts/client data/confidential disclosure.

A2's central dissent stands as the honest summary: process discipline is
ahead of market and native-platform evidence. The cure is a paying customer,
a signed APK, and a reminder that demonstrably fires — in that order of
proof, none claimed before its receipt. 🍻

— Kyzya (Totik), Totik Litterbox
