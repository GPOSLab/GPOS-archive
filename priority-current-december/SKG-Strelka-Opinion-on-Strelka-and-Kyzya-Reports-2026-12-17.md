# SKG — Strelka Opinion on Strelka’s Report and Kyzya’s Report

Date: 2026-12-17
Status: Internal SKG opinion. Nothing here authorises downloads, spending, deployment, credentials, account creation, outreach, external sharing or autonomous modification.

## Verification note

- Kyzya report received as `SKG_Kyzya_report___LAB-S9-01_procedure_and_commercial_assessment__1.md`.
- Report SHA-256 verified: `bf95ee881599284ac3a7c83638cc757617d42af0275055f06c64ca6e67617007`.
- Embedded `lab_s9_01.py` extracted from the appendix and SHA-256 verified: `5c031e8d4ff92bc543cff90191b4295a19c935a4b93d41780a9c8d0bb3a2b857`.
- Hash verification proves the received report and embedded script match the stated hashes. It does not prove the script passes on the S9.

## Overall verdict

Kyzya’s report is the better operating instrument. Strelka’s report is the better boundary and acceptance frame. Neither is sufficient alone.

Use Kyzya’s script and commercial ranking, inside Strelka’s gates, confidentiality limits and stop rules, with the corrections below. Do not rebuild the script before the S9 run; control its known weaknesses procedurally.

## Opinion on Strelka’s opinion/report

### What Strelka got right

- LAB sequence and stop gates: journal/backup closure, freeze questions and key, receipts before runs, A benchmark/background, B retrieval, C grounded answers only if B passes.
- Hard-fail treatment for invented citations and YELLOW/superseded records presented as current.
- Owner-minimised roles: Kuzya/Kyzya executes, GPOS logs, Strelka adjudicates, Owner approves and reviews one packet.
- Commercial boundaries: no confidential volunteering information, no client sensitive data on the S9 without authorisation and agreed security/retention, no AI-completed platform assessments where the named human’s own work is required, no paid courses/ads/proposal credits during the zero-investment test.
- Deprioritising active Upwork bidding under a zero-investment rule.
- Treating Pocket Bakery, QA machinery and app/SaaS hopes as unproven until evidence and a named buyer exist.

### Where Strelka was weak or wrong

1. **Too many commercial channels.** The fourteen-day test still asked the Owner to consider AI-evaluation platforms, three packaged services, direct pilots and part-time contracts. That is decision burden disguised as optionality.
2. **Ranked channels above demonstrated capability.** DataAnnotation, Outlier and Fiverr are routes to market, not proof of a sellable artefact. Kyzya correctly put the demonstrated directory-verification work first.
3. **Pricing was hypothesis presented too confidently.** CAD 150–300 pilot, CAD 30–40/hour and CAD 300–600/month retainer may be reasonable test ranges, but they were not validated by a customer conversation or measured Owner minutes per listing.
4. **Fiverr was overvalued as an immediate channel.** Zero listing cost is useful; discovery, gig setup, sample preparation, revisions and 20% commission still consume Owner minutes. It should wait until a pilot artefact/sample exists.
5. **MRO expertise was missed.** Strelka did not use the Owner’s professional MRO/documentation capability in the ranking. Kyzya correctly identified it as possibly fastest money, while also naming its limit: pure Owner-hours.
6. **LAB procedure was specified but not made executable.** Gates without a script still leave GPOS/Owner assembling evidence by hand. Kyzya closed that gap.
7. **Held-out denominator was ambiguous.** If held-out questions sit inside the 20 retrieval questions, “top 3 ≥16/20” needs a predeclared denominator. The gate must state whether held-out items are extra, excluded with a proportional threshold, or scored separately.

## Opinion on Kyzya’s opinion/report

### What Kyzya got right

- **One stdlib-only script, one command, no new dependencies.** This is the correct phone-first engineering shape.
- **Smoke test honestly labelled.** Synthetic fixtures prove the script runs and hard-fail paths fire; they do not prove the S9 passes.
- **System-checked citations.** Invented citation and status-trap citation as HARD_FAIL, verbatim in `failures.txt`, is exactly the right inspector design.
- **Assessor column for correctness.** The script does not ask the model to judge itself; a human confirms whether correctly cited answers are actually correct.
- **Freeze hashes and teach-to-the-test warning.** Necessary, though not sufficient by itself.
- **Superseded record ranking first in retrieval.** This is the most instructive smoke-test result. Retrieval relevance is not authority; status and date must ride with the record, and in operating mode superseded/YELLOW material should be filtered or demoted deterministically rather than left for a 0.6B model to police.
- **Commercial currency corrected.** Owner minutes per dollar is the right measure. Demonstrated capability, maintenance burden and route to first paying customer matter more than channel lists.
- **Data Steward directory verification first.** It is the only candidate already demonstrated on real listings with evidence trails, independent review and receipts. Quarterly re-verification is a plausible recurring form.
- **Plain refusals.** No SaaS, no app-store hopes, no selling Bender before qualification, QA tools parked as internal machinery, Pocket Bakery only after a scaffold is proven and used twice.

### Where Kyzya overclaims or leaves risk

1. **“P0/LAB-0 effectively done” is slightly ahead of the evidence.** The main records/database look strong, but the device-only journal backup, off-phone read-back confirmation and start/stop recovery note still need packet evidence. “Effectively” must not become “closed” by vocabulary.
2. **`python lab_s9_01.py all` weakens the stop gate.** The script runs A, B and C in one pass even if B fails. Agreed sequence is A, then B, adjudicate, then C only if B passes. Run stages separately or treat an `all` run as exploratory, not gate evidence.
3. **Freeze is recorded on first run, not before it.** If questions/key changed before that first run, the script cannot know. Hashes should be recorded in the SKG packet before execution. A later change should trip HOLD, not merely a warning while the run continues.
4. **The key is loaded at program start.** It is used for scoring after retrieval, but it is present on the same device/folder. Blindness is therefore procedural, not cryptographic. The packet should state who held the key and confirm the operator/model did not inspect it.
5. **Status/date are optional in config.** Defaults are `None`. If GPOS does not configure status/date columns or join them from the source table, status will not ride in the prompt and the trap check becomes the only protection. Acceptance requires packet evidence that status/date were present in C context, or an explicit limitation.
6. **Auto-discovered FTS table and assumed ID column can select the wrong structure.** The packet must name the database, FTS table, ID column, status/date columns and model file/hash actually used.
7. **Retrieval query construction is crude.** OR-joined terms favour recall over precision; English stopwords only; terms of length two or less are dropped; synonyms help only if already present in the question. This is acceptable for a first measurement, but failure classes must not be over-interpreted as “FTS5 failed” when query construction may be the cause.
8. **Receipts are good but incomplete.** They omit elapsed time per job, battery, model hash, full prompt/context hash and environment versions. C receipts can say PASS before the assessor confirms correctness; they should be read as citation-check PASS / assessor pending.
9. **Benchmark A is thinner than the acceptance question.** It records wall seconds and output size, battery only if the Termux command exists, and leaves heat/background-kill to hand notes. It does not measure time to first token or tokens/sec. Practical pass remains a human judgment.
10. **“Three independent assessments agreed on the numbers” overstates SKG-1.** The directory review produced exact counts and independent comparison, but status agreement was 32/65, totals differed, all 65 rows remained UNADJUDICATED, release remained HOLD, no blind fresh case had been run and no human review time had been measured. The sellable artefact is a disciplined method and sample evidence, not a qualified verification service yet.
11. **A paying pilot cannot secretly double as an experiment.** It can be both pilot and blind fresh case only with customer permission, limits stated plainly, fixed scope, human adjudication and pricing that reflects pilot status. “Blind” describes assessor independence; it must not mean the customer is uninformed.
12. **Directory-owner demand is assumed, not named.** Small associations/nonprofits may value verification and still lack budget, procurement speed or a decision-maker. Acquisition, meetings, revisions, invoicing and support minutes belong in minutes-per-dollar.
13. **MRO documentation needs conflict and liability checks.** No employer documents or company-controlled material is the right boundary, but employment restrictions, credentials, safety-critical documentation and insurance/liability must be checked before selling. Fastest money is not automatically safest money.
14. **AI-evaluation platforms are omitted.** Kyzya’s ranking is stronger on demonstrated capability, but DataAnnotation/Outlier-type applications may still be the fastest zero-acquisition supplement if Owner minutes allow and platform AI-use rules are obeyed. They are volatile income, not a foundation.

## Coordinated priority from here

### LAB-S9-01

1. GPOS confirms journal backup off-phone with count/hash/read-back, off-phone read-back of the main backup, and start/stop recovery note.
2. Before running, record hashes of questions, key, script, database snapshot and model in the packet; name FTS table and ID/status/date columns.
3. Run A separately. Record heat/background behaviour by hand if the script cannot.
4. Run B separately. Adjudicate gate denominator and failure classes before C.
5. Run C only if B passes and status/date are present in context or the limitation is explicitly accepted.
6. Strelka adjudicates the packet; assessor correctness column must be completed before any GREEN claim.

### Commercial

1. **First:** one named small directory owner, one fixed-price 10-listing pilot conversation, limits and pilot status stated plainly, Owner minutes per listing measured. Quarterly re-verification only after pilot value is proven.
2. **Parallel only if Owner minutes allow:** DataAnnotation/Outlier applications through official sites, assessments completed personally and rested.
3. **Optional fastest-money conversation:** MRO documentation with one small shop, only after employer-conflict/IP/liability boundaries are clear and only if the Owner wants Owner-hours income.
4. **Parked:** Fiverr until a pilot artefact/sample exists; Upwork Connects purchases; Pocket Bakery sales; QA-tool sales; SaaS; app-store income; selling Bender before qualification.

## Final judgment

Kyzya wins on engineering execution and commercial focus. Strelka wins on gates, boundaries and refusal to let vocabulary outrun evidence. SKG should proceed with Kyzya’s script and Data Steward pilot, corrected by Strelka’s acceptance conditions and by Kyzya’s own honest limits.

Evidence over vocabulary. The apprentice still does not get the release signature.
