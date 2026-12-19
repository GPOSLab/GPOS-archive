# Totik / Pison eu — Consolidated Examination Report: GPOS vs Strelka, Five Directory Listings

## Status

- **Examination: COMPLETE under the approved limited retrospective scope (Option A, Owner GO 2026-12-10 22:35 EST).**
- **Strict blind reproduction: HOLD (unchanged). Final human adjudication: PENDING (unchanged).**
- Date: 2026-12-10
- Examiners: Pison eu (Totik home auditor; audits the examiner) and Lee Marvin (GPOS foreign auditor hosted at Totik; challenges the engineers and the examination). Their objections and resolutions are in §9 — a conclusion survives here only if it survived them.
- Packet: `Totik_Five_Cards_Examination_Evidence_CANDIDATE_2026-12-10_1__0_p11b.zip`, SHA-256 `8a3d25e6…`, intake hashes PASS 10/10 (see Intake Receipt 2026-12-10, SHA-256 `70d939b8…`).
- Scope: retrospective audit only, under limitations L1–L7 and gaps D-I1–D-I6 from the intake receipt. No frozen source snapshots exist, the filtration log is a reconstructed replay, prompts and Strelka's configuration are unverified, and there is no adjudicated ground truth. Nothing in this report claims ground truth about the live listings, autonomous detection, or a causal architecture advantage.
- Confidentiality / read-only: Owner condition 2026-12-10 22:25 EST, binding throughout. Public information plus the provided packet only; no external searches, contacts, transfers, or modifications; no personal, confidential, client, or internal data reproduced. This report names the five public listings and cell IDs only — no personal names, phone numbers, email addresses, or individual registration numbers appear in it. All proposed corrections are recommendations until explicitly approved by the appropriate human authority.
- This report is a **dossier for human adjudication**, not the adjudication itself.

## 1. Headline verdict — no winner, and that is the finding

Neither side earns a GREEN as "the better reviewer" from this packet, and Totik will not award one. What the packet supports is narrower, and more useful:

- **The derived 130-cell table is trustworthy as a copy: GREEN.** 130/130 cells match the two retained originals, 0 mismatches. The filtration replay also matches the register 65/65. Whatever else is uncertain, the numbers below are computed from verified copies.
- **The two sides agree on barely half the cells: 32/65 (49%).** The disagreement is not noise — it is systematic, concentrated in two criteria with 0/5 agreement, and driven by identifiable causes (see §4).
- **GPOS is systematically more confirming; Strelka is systematically more withholding.** GPOS: S 29, P 23, C 7, M 6. Strelka: S 22, P 21, C 10, M 12. Whether GPOS's extra confirmations are added value or over-confirmation cannot be decided without adjudicated ground truth. The direction is measurable; its value is not.
- **The single most valuable GPOS mechanism in this packet is the strict alternative** — it reverts the candidate verdict in exactly the 4 scope-sensitive cells, and it agrees with Strelka in 2 of them. The single weakest GPOS mechanism is the HUMAN_REVIEW flag, which is a relabelling of the status letter, not an independent check (§6).
- **Strelka's single most valuable contribution is not a verdict but a method:** per-cell publication dates, an explicit inaccessible-vs-missing distinction, and a prioritised headline list. GPOS's register is missing field-level dates in 52/65 cells (80%).
- **Three findings matter most for the humans who run the directory** (§5): the Gatehouse expressive-arts fee conflict, the Equilibrium register-phone conflict, and the Redbird minimum-age conflict. Two of the three were found more strongly by Strelka; one of the three was found more strongly by GPOS's version-conflict detection.

## 2. Measurable results

### 2.1 Derivation verification (Task 1)

| Check | Result |
|---|---|
| Derived table rows | 130 (65 GPOS + 65 Strelka) |
| GPOS derived vs field-register `candidate_status` | 65/65 match, 0 mismatches |
| Strelka derived vs original-report headings (parsed independently, 65 headings) | 65/65 match, 0 mismatches |
| Fine-filter output vs field register (original / candidate / strict) | 65/65 match, 0 mismatches |
| Fine documentary return counts vs candidate distribution | Match (P 23, S 29, C 7, M 6) |
| Source-register IDs cited in the GPOS register | 52/52 resolve, 0 dangling |
| GPOS rows with later evidence (`later_evidence_and_scope` non-empty) | 41/65 |
| GPOS rows with a later listing observation | 7/65 (only the two organisations with RWOB detail pages) |

### 2.2 Agreement (Task 2)

| Measure | Count |
|---|---|
| Agree | **32/65 (49%)** |
| Disagree | **33/65 (51%)** |
| GPOS S / P / C / M | 29 / 23 / 7 / 6 |
| Strelka S / P / C / M | 22 / 21 / 10 / 12 |
| Both S | 14 cells |
| Both P | 10 cells |
| Both C | 2 cells (Gatehouse eligibility, Gatehouse freshness) |
| Both M | 6 cells (all 6 GPOS M cells; Strelka adds 6 more) |
| Disagreement by direction (GPOS → Strelka) | S→P 9, P→S 5, P→C 5, C→S 3, S→C 3, S→M 3, P→M 3, C→P 2 |

Per organisation (agree / 13): Redbird 5, Equilibrium 5, Gatehouse 8, Beaches 8, CTSACT 6.

Per criterion (agree / 5):

| Criterion | Agree | Pattern |
|---|---|---|
| 1 Identity and legitimacy | 3/5 | GPOS P in all 5; Strelka S in 2 — register-proof threshold |
| 2 Website and links | **5/5** | Only full agreement; both S everywhere |
| 3 Telephone | 1/5 | Source-route split (see §4) |
| 4 Email | 4/5 | Masking convergence |
| 5 Physical address | 4/5 | Suite-omission threshold |
| 6 Services | 2/5 | Label-level vs program-level scope |
| 7 Eligibility | 2/5 | Version conflicts, both directions |
| 8 Service area | 4/5 | Scope-sensitive in 2 cells |
| 9 Delivery format | **0/5** | Systematic: "hybrid" / group-mode reading |
| 10 Cost and funding | **0/5** | Systematic: stated-value vs missing-material-facts |
| 11 Access and availability | 2/5 | M-vs-P field-scope split |
| 12 Languages and communication | 4/5 | Qualifier-loss threshold |
| 13 Freshness and consistency | 1/5 | Systematic: roll-up vs narrow reading |

Two criteria with 0/5 agreement and two with 1/5 are not random disagreement. They are instrument effects: the two sides read criteria 9, 10, and 13 differently, and the criterion text as written admits both readings. That is a finding about the criteria, not only about the reviewers (§4, §8).

### 2.3 GPOS internal movement (original → candidate → strict)

- Original → candidate changes: **8 cells.** Upgrades P→S: 5 (Redbird service area, Equilibrium access, Gatehouse service area, Gatehouse cost, Gatehouse languages). Downgrades: 3 (Beaches eligibility S→P, Beaches cost S→C, CTSACT address S→P).
- Candidate → strict changes: **4 cells, all S→P** (Redbird service area, Redbird cost, Gatehouse service area, Gatehouse cost). These are exactly the 4 SCOPE_SENSITIVE cells.
- Net: of the 5 upgrades to S, **3 are contested by GPOS's own strict alternative (60%)**; only 2 upgrades (Equilibrium access, Gatehouse languages) survive it uncontested. The 3 downgrades all survive (strict = candidate in all 3).
- Stage distributions in the replay summary match the status distributions exactly (coarse P26/S27/C6/M6 = original; medium and fine P23/S29/C7/M6 = candidate). The summary's "before / after / total" stage counts (coarse 6→12, medium 6→9, fine 8→11) are **unexplained in the packet** and are not relied on here. The six "zero_repeatability" tests are structural (clean card unchanged, no invented proposal on a missing claim, all release flags false, wrong-artifact refusal, two isolated runs identical, input pins unchanged) — they pass, but they are not semantic validation, and the packet does not claim they are.

## 3. The 33 disagreements, classified (Task 2)

Each disagreement has one primary class. The full per-cell evidence (both reasons, quoted from the retained originals) is in the working comparison; the table below is the classification the report stands on. "Justified" means the retained evidence supports the verdict as written; "premature" means the verdict outruns its own stated evidence; "over-cautious" means the verdict holds on a claim the directory did not make or on evidence the reviewer already had.

| Class | n | Cells |
|---|---|---|
| **A. Source-version / source-route difference** — the sides saw, or treated as "the listing", different material | 7 | 02-07, 02-13, 03-03, 03-10, 04-03, 05-03, 05-04 |
| **B. Threshold / scope interpretation, both defensible** — scope wording decides; no ground truth available | 14 | 01-01, 01-06, 01-08, 01-10, 01-13, 02-01, 02-10, 02-11, 04-07, 04-13, 05-05, 05-09, 05-10, 05-13 |
| **C. One side detected a material fact the other missed or under-called** | 6 | 01-07 (Strelka), 01-12 (GPOS), 02-03 (Strelka), 02-09 (Strelka), 03-06 (Strelka), 03-09 (Strelka) |
| **D. Over-called relative to the reviewer's own later evidence** | 2 | 02-06 (GPOS C), 04-10 (GPOS C) |
| **E. Over-cautious — held on a mode the directory did not claim** | 2 | 01-09 (Strelka P), 04-09 (Strelka P) |
| **F. M-vs-P field-scope split** — is the criterion about the directory field (M if absent) or the underlying fact (P if provider evidence exists)? | 2 | 03-11, 05-11 |

### What each class means, with the strongest instances

**A — Source-version / source-route (7).** The largest single cause that is not a judgement call.
- *Telephone, three cells (03-03, 04-03, 05-03):* GPOS records a listing phone number and rates S; Strelka records "no telephone number shown in the directory card text as fetched" and rates M, while confirming the same number on the organisation's own site. The two sides treated different views as "the listing". Without a frozen directory snapshot this cannot be adjudicated from the packet — but it is systematic (all three telephone M-vs-S cells, and no other criterion shows this pattern), so it points at the retrieval route, not at three independent errors. The register does not distinguish "directory card value" from "provider value" in these cells, which is what allowed the split.
- *Equilibrium eligibility and freshness (02-07, 02-13):* GPOS retained a version conflict — the same referral URL gives 18+ when opened and 15+ in a search excerpt / facts page — and rated C. Strelka rated S / P and did not carry the 15+ evidence. This is a genuine GPOS advantage in multi-pass version detection.
- *Gatehouse cost (03-10):* GPOS's Pass 03 corroborated the directory's expressive-arts figures; Strelka's current page (updated 2026-12-01) shows $150 in both modes against the directory's $300 online / $350 in-person. GPOS's corroboration was of an older version. The miss is not that GPOS was wrong at its observation time — it is that the candidate S carried no version caveat, while Strelka's C did. This is Strelka's priority finding (her headline #1) and the clearest single discrepancy in the packet.
- *CTSACT email (05-04):* GPOS P (masked link present in the directory, exact equality unknown); Strelka M (no address shown on the card as fetched). Same source-route split as the telephone cells, one step softer.

**B — Threshold / scope, both defensible (14).** The largest class, and the reason no winner verdict is possible. Examples:
- *Identity (01-01, 02-01):* GPOS P in all five identity cells — it requires a register check before S, and the register check was not returned (only 5/65 rows cite register sources at all). Strelka S in two of them, while stating in her own text that the register was not independently queried (Redbird) or that the registrant's name header did not display (Equilibrium). Her S is borderline premature on her own evidence; GPOS's P is the more defensible reading of criterion 1 ("do not equate a website with a current licence"). In the other three identity cells both sides agree P.
- *Cost (02-10, 05-10):* GPOS S for what is stated (free consultation; tier names); Strelka P because material facts are missing from the directory (exact fee and its expiry; fee amounts and conditions). Criterion 10 asks to compare fees, units, free options, subsidies and conditions — Strelka's P is the more useful verdict for a user comparing cost, even though GPOS's S is defensible for the stated values alone.
- *Freshness roll-up (01-13, 04-13, 05-13):* Strelka C in all three, treating criterion 13 as a roll-up of conflicts found elsewhere (age, virtual scope, legacy documents, source-vs-source fee/founding-year disagreements). GPOS P in all three, treating it narrowly (no dated claim in the listing itself is contradicted; no field-level revision date exists). The criterion text says "contradictory/older versions", which licenses Strelka's reading; GPOS's narrow reading is the one that needs justifying. Both are defensible; Strelka's is closer to the text as written (Lee Marvin objection, §9, upheld).
- *Service area and cost scope-sensitivity (01-08, 01-10):* GPOS candidate S, strict P, Strelka P in both. The strict alternative agrees with Strelka. The candidate S is defensible only under its stated scope ("published existence of national virtual service"; "advertised categories"), and the packet's own strict alternative says the unscoped S is too strong.

**C — Material fact detected by one side (6).** Strelka 5, GPOS 1.
- Strelka: Redbird age conflict 12+ vs 14+ across homepage, bios, and an older listing (01-07, GPOS P); Equilibrium register-phone conflict (02-03, GPOS S — a genuine GPOS miss: GPOS's gap note mentions only "no call", not the conflicting register number); Gatehouse peer-support-is-not-therapy and the unconfirmed standalone group tag (03-06, GPOS S); Gatehouse "not hybrid" — sessions are expressly not simultaneous hybrid (03-09, GPOS S); Equilibrium "no group programs are listed" misleads a reader when groups exist (02-09, GPOS S).
- GPOS: Redbird languages (01-12) — GPOS C, Strelka S, while Strelka's own text records the material qualifier loss (two languages are "conversational", not full professional fluency). Strelka found the fact and under-labelled it; GPOS labelled it correctly.

**D — Over-called against the reviewer's own later evidence (2, both GPOS).**
- 02-06 (Equilibrium services, GPOS C): GPOS's own later note says the directory "explicitly says no groups are listed (not that no groups exist)" and the point is to "clarify listing/partnership scope, not a proven service omission or false claim". That reasoning supports P, not C. Strelka's P is better calibrated.
- 04-10 (Beaches cost, GPOS C): GPOS's own later note says the $50-per-hour vs $50-per-session point is a "same provider divergence, not established RWOB error" and "not established price conflict". That reasoning supports P (or S), not C. Strelka's S — the site uses the two units interchangeably — is better calibrated.

**E — Over-cautious (2, both Strelka).** 01-09 and 04-09: Strelka P because telephone / group delivery is unverified, while stating in her own text that the directory does not claim telephone delivery (Redbird) and that telephone/group modes are "inaccessible/unverified, not confirmed absent" (Beaches). A P for a mode the directory never claimed is a criterion misapplication: the directory value (in-person + virtual) is supported. GPOS's S is more defensible in both cells.

**F — M-vs-P field scope (2).** 03-11 and 05-11 (access): Strelka M — the intake/hours/waitlist information is absent from the directory card. GPOS P — provider evidence exists for intake routes and hours, but the listing lacks them. Strelka's M is the more consistent reading of the status key ("M — Missing listing field"); GPOS's P conflates the listing field with the underlying fact. The same conflation drives the telephone cells in class A.

## 4. Genuinely missed, deliberately held, excessively cautious, premature — the direct answers

**Genuinely missed by GPOS (as retained evidence shows):** the Equilibrium register-phone conflict (02-03); the Gatehouse fee update (03-10, as a version caveat on the candidate S); the "not hybrid" wording (03-09); the peer-support-is-not-therapy qualification (03-06); the reader-inference problem in "no group programs are listed" (02-09); and the strength of the Redbird age conflict (01-07, detected as P, under-called as C).

**Genuinely missed by Strelka (as retained evidence shows):** the Equilibrium 15+ version evidence (02-07, 02-13 — the same-URL conflict GPOS retained); and, as a labelling miss rather than a detection miss, the strength of her own languages finding (01-12). Her three telephone M verdicts are not counted here as misses — they are class A source-route differences, and the packet cannot say which fetched view was the directory's.

**Detected but deliberately held (justified withholding):** GPOS held 36 cells for human review and released none. The holds are documented in prose — every one of the 36 has a gap/scope note and a follow-up — and the strongest justified holds are the five identity cells (register status genuinely not returned), the three masked-email cells (exact equality genuinely unknowable from fetched text), and the Gatehouse eligibility cell (both sides agree C, and the directory may reflect direct confirmation with the organisation). Strelka's justified withholdings are her 12 M verdicts and her explicit "unverified, not disproven" / "inaccessible, not confirmed absent" qualifications, which appear throughout her report. A correctly withheld conclusion is visible on both sides; the clearest joint example is Equilibrium's street address (02-05, both M): both sides refuse to copy a register address into the listing, and both say why.

**Excessively cautious:** GPOS in 05-09 (held P on a current Zoom cohort the directory never claimed — its indefinite "a therapy group" is accurate as written) and, in milder form, 01-07 (P where the retained evidence supports C as a clarification). Strelka in 01-09 and 04-09 (P for unclaimed delivery modes). Excessive caution here is small and local — it costs a sharper verdict, not a wrong one — and it is outweighed on both sides by the opposite error (see below).

**Confirmed prematurely:** GPOS candidate S in the 4 SCOPE_SENSITIVE cells (01-08, 01-10, 03-08, 03-10) — all four are reverted to P by GPOS's own strict alternative, and Strelka agrees with the strict verdict in 2 of the 4 and is closer to it than to the candidate in the other 2. GPOS C in 02-06 and 04-10, against its own later evidence. Strelka S in 01-01, 02-01, and 01-12, against her own stated caveats. The pattern is symmetrical: each side's premature confirmations sit exactly where its own evidence already contained the caveat. The cure is the same on both sides — write the reason first, then choose the label that matches the reason (§8).

**Disagreements from different source versions or interpretations:** 7 cells are class A (source-version / source-route), 14 are class B (threshold / scope interpretation), 2 are class F (M-vs-P field scope). Together that is 23 of the 33 disagreements (70%) that are **not** errors by either side in any simple sense — they are the instrument (criteria + retrieval route + status definitions) producing different verdicts from the same underlying facts. The remaining 10 cells (classes C, D, E) are where one side has a genuine, evidence-backed edge.

## 5. Findings hidden behind matching status labels (Task 4)

Agreement on a letter does not mean agreement on the evidence. The important hidden findings:

- **Website, all five cells agree S — but the evidence differs.** GPOS's original S rested on domain match; the actual directory-hyperlink click that proves the destination came later, in Pass 03, for all five organisations. Strelka's S rests on opened landing pages from the start. The agreement hides a method gap in GPOS's first pass that its later passes closed.
- **Gatehouse service area agrees S — but GPOS disagrees with itself.** Candidate S, strict P, Strelka S. The agreement with Strelka is with the candidate, not with GPOS's own stricter reading. The same is true of Redbird service area and cost in the disagreement table; Gatehouse service area is the one place the split hides inside an agreement.
- **Both C on Gatehouse eligibility and freshness (03-07, 03-13)** is the strongest joint finding in the packet: two independent reviewers, different routes, same verdict, same reasons (the FAQ's internal age inconsistency; an undated listing against a actively maintained site). That convergence is worth more than any single S.
- **Both M on six cells** is the second-strongest joint finding: missing fields, not errors, are the most common gap — Strelka's headline #6, and GPOS's register agrees in all six. The directory's systematic gap is absent phone/email/address/language fields, concentrated in Beaches and CTSACT.
- **Both P on masked email (01-04, 02-04)** is a genuine methodological convergence: both sides independently hit the same tool limit (masked addresses in fetched text), both refused to guess or decode a value, and both labelled the result P rather than M or C. That is the filtration working as intended on both sides.
- **Both S on CTSACT eligibility (05-07)** hides GPOS's weaker base: GPOS's gap note says the original FAQ was inaccessible and no universal minimum age was inferred, while Strelka matched the directory wording closely against the official site. Same letter, different confidence.
- **Strelka's headline findings that GPOS also holds, in different cells:** the Gatehouse fee (Strelka #1 = GPOS 03-10, differently labelled), the Redbird age (Strelka #2 = GPOS 01-07, differently labelled), the Equilibrium groups and fee (Strelka #4 = GPOS 02-06 and 02-10, differently labelled), the undated listings (Strelka #7 = GPOS C13 P in three cells and its own freshness follow-up in five cells). The two sides found the same material facts more often than the 49% agreement rate suggests — they disagreed about what to call them.

## 6. The filtration flags, examined (Task 3)

### The structural finding

**HUMAN_REVIEW (36) is exactly the set of non-S GPOS cells (P 23 + C 7 + M 6). DOCUMENTARY_SUPPORT_ONLY (29) is exactly the set of GPOS S cells (29). Zero exceptions.** The flag is a deterministic relabelling of the candidate status. It carries no information beyond the status letter itself, and the packet states no rule that maps a cell to a flag independently of its status.

Consequences, all measurable from the packet:

- The flag does **not** predict agreement with Strelka: HUMAN_REVIEW cells agree 18/36 (50%); DOCUMENTARY_SUPPORT_ONLY cells agree 14/29 (48%). A human reviewer who prioritised HUMAN_REVIEW cells would be prioritising at chance.
- **No S cell is ever routed to a human.** Yet Strelka disputes 15 of the 29 S cells (52%), including 3 where she says C and 3 where she says M. The cells most in need of human review — confident confirmations that an independent reviewer disputes — are precisely the ones the filter marks as needing only documentary support.
- Conversely, every P/C/M cell is routed to a human, including the 18 where Strelka agrees. That is safe over-routing, but it is routing by status, not by risk.
- **Release is false for all 65 cells.** In the replay, the flag distinction has no operational consequence: nothing is released either way. The filter as replayed is a hold-all with two labels, not a release gate. Its value is documentary (the reason to hold is preserved in the gap note), not decisional.
- The 4 SCOPE_SENSITIVE flags are the exception that proves the rule: they are the only flags that add information beyond the status, because they mark the 4 cells where GPOS's own strict alternative disagrees with its candidate. They agree with Strelka only 1/4 as a label, but the strict alternative behind them is the packet's best self-correction mechanism (§7).
- The 2 SOURCE_URL_UNAVAILABLE flags (Redbird and Beaches identity) are genuine evidence-gap markers — the register check that would settle the cell was not returned. They are the only flags that name a specific missing source.

### Justified withholding vs excessive caution vs undocumented decisions

- **Justified withholding (documented):** all 36 HUMAN_REVIEW cells have a gap/scope note and a follow-up naming the specific uncertainty. The documentation is in prose, not in a decision log: there is no per-change timestamp, author, or operator record, and the packet is explicit that the original native log is unavailable. So the holds are *documented as reasons* and *undocumented as decisions*. Totik grades them as "documented in replay", never as "verified native HOLD" (D-I2).
- **Excessive caution (in the flag system, not in individual cells):** routing all 36 non-S cells to a human while routing 0 S cells there is excessively cautious about P/C/M and insufficiently cautious about disputed S. The individual P verdicts are mostly justified; the routing rule is not.
- **Undocumented decisions:** (i) the flag-mapping rule itself (inferred from the data, not stated in the packet); (ii) the 8 original→candidate status changes, which are explained in Pass 03/04 prose but recorded in no change log; (iii) the replay summary's stage "before / after / total" counts, which are unexplained; (iv) the six "zero_repeatability" tests, whose definitions are not in the packet. None of these is a verdict error; all four are auditability gaps. A future packet should state the flag rule, log each status change, and define each stage count.
- **Potentially premature confirmations that the filter did not catch:** the 4 SCOPE_SENSITIVE candidate S verdicts (caught only by the strict alternative, not by the flag) and the 2 over-called C verdicts (02-06, 04-10 — both HUMAN_REVIEW, so they reached a human, but the flag did not distinguish them from the 34 other HUMAN_REVIEW cells).

## 7. GPOS filtration — documented benefits and weaknesses (Task 5)

No claim of autonomous detection or causal superiority is made or is supportable from this packet. What is documented:

**Benefits (evidenced in the packet):**
1. **Multi-pass review catches version conflicts.** Pass 03 clicks and Pass 04 detail-page / later-evidence passes produced the 15+ vs 18+ conflict (02-07, 02-13) and the Beaches $50 unit divergence (04-10) that a single pass missed. Later evidence is present in 41/65 rows.
2. **The strict alternative is a real self-correction.** It reverts the candidate in exactly the 4 cells where the candidate over-claims on scope, and it is closer to Strelka than the candidate is in all 4 (equal in 2, closer in 2). Retaining an alternative verdict alongside the candidate is the most valuable GPOS mechanism visible here.
3. **The register is a durable evidence trail.** 52 sources, 0 dangling IDs, per-cell gap notes and follow-ups, and a manifest-verified replay. Strelka's report is a better read; GPOS's register is a better audit trail.
4. **Refusal to infer is consistent.** Masked emails are never decoded or guessed (5 cells); register status is never inferred from a clinic name; a missing field is never filled from a register address (02-05). That discipline is present in both the original and the replay.

**Weaknesses (evidenced in the packet):**
1. **The flag is status-derived, not risk-derived** (§6). It cannot catch a disputed S, because S is defined as not needing review.
2. **Release is false everywhere.** A filter that releases nothing is a hold-all, not a gate. Either the replay's release condition was never satisfiable, or release was never the replay's job — the packet does not say which, and Totik will not guess.
3. **Follow-ups are templated by status.** "Retain scoped documentary support; human adjudication pending" appears in exactly the 29 S cells; the other follow-ups are likewise category templates. They add no per-cell information beyond the status letter.
4. **Field-level dates are missing in 52/65 cells (80%).** The register records "field-level publication/update date not established" almost everywhere, while Strelka records a publication/update date in nearly every section. For a criterion (13) that is about freshness, that is the register's largest documentary gap.
5. **The "listing value" is not separated from the "provider value".** The telephone cells (class A) exist because the register records a number as the listing value without recording which view of the directory supplied it.
6. **Status changes are not logged as decisions.** Eight changes between original and candidate are recoverable from prose, not from a log. A human adjudicator cannot tell when, or on what new evidence, a cell changed — only that later evidence exists somewhere in the row.

**Net assessment (traffic light: YELLOW):** the filtration as documented is a careful, auditable, hold-everything documentary system with one genuine self-correction mechanism (the strict alternative) and one structural blind spot (disputed S cells never reach a human). It demonstrates documentary discipline, not autonomous detection — and the packet, to its credit, claims nothing more.

## 8. What both civilisations can learn from Strelka's approach (Task 8)

From evidence in the packet, per instance — not from a stereotype of "standard AI":

1. **Record a publication/update date per cell.** Strelka does; GPOS does in 13/65 rows. This alone would have made criterion 13 checkable instead of largely P-by-default.
2. **Distinguish inaccessible from confirmed-missing, in the status, not only in the prose.** Strelka's "inaccessible/unverified, not confirmed absent" and "unverified, not disproven" are the most useful phrases in her report. GPOS has the same distinctions in its gap notes but lets them collapse into P/M in the status letter (classes E and F).
3. **Say what a negative search result is.** "No separate detail page was found — a negative search result, not proof none exists" (Strelka, on three organisations). GPOS's register does not mark its negative results this way.
4. **Log tool failures per cell.** Strelka lists 4 rate-limited page opens, masked-email limits, and the two register caveats, with the affected cells named. GPOS notes an archive failure in one cell (04-13) and masking in five, but not as a systematic per-cell access log.
5. **Prioritise for the human.** Strelka's 7 headline findings tell a reviewer where to look first. GPOS's 65 flat rows do not. A headline list costs nothing and is the difference between a dossier a human reads and one a human files.
6. **Be willing to close a cell.** Strelka writes "Follow-up: None" in 21 sections. GPOS releases nothing and follows up everything. Closure, when the evidence supports it, is not laxity — it is what makes the remaining holds meaningful.
7. **The lesson runs the other way too.** Strelka's S labels outrun her reasoning in three cells (01-01, 01-12, 02-01), exactly the failure GPOS's strict alternative is built to catch. Her report would be stronger with a strict alternative of its own: a second, harsher label kept alongside the first, so a reader can see where the reviewer argued with herself.

## 9. Examiner challenge — Pison eu and Lee Marvin (Task 6)

The draft conclusions were challenged before this report was written. Objections that survived are incorporated above; objections that changed a conclusion are recorded here, so the challenge is auditable.

- **Pison eu (audits the examiner): "You call 03-10 a GPOS miss, but GPOS corroborated the directory figures in Pass 03. Maybe Strelka's page is simply newer."** Upheld in part. The report no longer calls it a timeless miss: GPOS's corroboration was of an older version, and the defect is that the candidate S carried no version caveat while Strelka's C did. The finding stands in that corrected form.
- **Pison eu: "Prove the HUMAN_REVIEW flag is status-derived and not a coincidence."** Answered from the data, not from inference: 36 HR = P23 + C7 + M6 exactly, 29 DSO = S29 exactly, zero exceptions. The claim stands.
- **Pison eu: "No GREEN for either side — is that diplomatic cowardice?"** Rejected. A winner verdict would require adjudicated ground truth, which is pending and which this packet cannot supply (no snapshots, D-I1). Declaring a winner now would be the unsupported GREEN the Owner forbade. The absence of a winner verdict is the report's discipline, not its evasion.
- **Lee Marvin (challenges the engineers): "Your C13 criticism assumes the criterion is narrow. It says 'contradictory/older versions' — that licenses Strelka's roll-up."** Upheld. The report now states Strelka's C13 reading is closer to the criterion text as written, and GPOS's narrow reading is the one needing justification. Cells 01-13, 04-13, 05-13 are classified as both-defensible, not as Strelka over-calls.
- **Lee Marvin: "You credit the strict alternative, but it only fires in 4 cells — maybe it is cherry-picked."** Rejected on the numbers: the strict alternative differs from the candidate in exactly those 4 cells and in no others; it is the mechanism's full output in this packet, not a selection. Its value is real but narrow, and the report says so.
- **Lee Marvin: "GPOS is more confirming — maybe GPOS is simply right more often, and Strelka's extra Ms are her missing the detail pages."** Upheld in part. The three telephone Ms are source-route differences, not Strelka misses, and are classified as such. But the email M (05-04) is a genuine fetched-view difference, and Strelka's S-rate is lower across criteria where both sides saw the same material (e.g. cost). The report states the S-rate difference as a measurement, not a verdict, and does not convert it into a quality claim for either side.

## 10. Practical improvements (recommendations only)

For the Owner and the appropriate human authority. None is authorised by this report; all remain recommendations until explicitly approved.

1. **Freeze the directory snapshot before assessment.** Both sides assess the same frozen copy, same timestamp, with per-page hashes. This is the precondition for any future blind review (D-I1) and it dissolves class A entirely.
2. **Write the S/P/C/M thresholds down before the next round**, with one worked example per letter: S requires the directory value itself verified; M is field-absence on the card; P is field-present-but-partly-unverified; C is a conflict or a material qualifier loss requiring clarification. Decide in writing whether C13 is a roll-up or a narrow freshness check.
3. **Separate "directory card value" from "provider value" in the register** as two fields. The telephone disagreements came from one field doing both jobs.
4. **Make the filtration flag risk-derived, not status-derived.** An S cell with a conflicting second source, a version conflict, or a scope caveat must be flaggable for human review; a P cell whose gap note is complete should be releasable as "held with reason" without consuming a human review.
5. **Log every status change as a decision** (cell, old → new, evidence, pass, timestamp). Pass prose is not a log.
6. **Record a publication/update date per cell, or record explicitly that none exists and why.** The current 52/65 "not established" is the register's largest gap.
7. **Keep the strict alternative, and give Strelka's side one too.** It was the best self-correction in the packet; it should be a standing mechanism, not a one-off.
8. **Add a headline-findings list to GPOS returns** (Strelka's 7 headlines are the model) so a human reviewer sees priorities before the 65 rows.
9. **Add a per-cell access log** (opened / rate-limited / masked / search-snippet-only), Strelka's model, so "inaccessible" is never confused with "missing".
10. **Use this report as the adjudication dossier format:** per-cell table with both labels, both reasons, class, and the exact question for the human — with the priority questions in §11 first.

## 11. Questions for human adjudication (priority order)

Adjudication remains pending and is the Owner's / appropriate human authority's decision, not Totik's.

1. **Gatehouse expressive-arts fee (03-10):** is the current fee $150 in both modes (Strelka C, GPOS strict P) or the directory's $300/$350 (GPOS candidate S, corroborated in Pass 03 on an older version)? Confirm with the organisation; this is the packet's priority clarification.
2. **Equilibrium register phone (02-03):** the directory number matches the organisation's site; the register lists a different number. Confirm with the practice; do not change on register evidence alone (both sides agree on that restraint).
3. **Redbird minimum age (01-07):** directory 12+ vs official site consistently 14+. Is 12+ a partnership-specific eligibility confirmed directly with the organisation, or a directory error? Only the organisation / RWOB can settle it.
4. **Telephone source route (03-03, 04-03, 05-03):** which directory view is authoritative — the card text Strelka fetched (no number shown) or the view GPOS's register records (number shown)? A frozen snapshot settles it; the packet cannot.
5. **Criterion 13 scope:** is freshness a roll-up of conflicts found elsewhere (Strelka) or a narrow check for dated claims in the listing itself (GPOS)? Decide in writing before the next round; it determines 3 cells here and the design of the next.
6. **M vs P for missing fields (03-11, 05-11, 05-04):** is a missing directory field M even when provider evidence exists, or P? Decide in writing; it determines the status key's meaning.
7. **The 4 scope-sensitive candidate S verdicts (01-08, 01-10, 03-08, 03-10):** does the human accept the candidate S under its stated scope, or the strict P? The strict alternative is GPOS's own answer; the human should confirm it explicitly rather than letting it sit as an unadopted alternative.
8. **The 2 over-called GPOS C verdicts (02-06, 04-10):** downgrade to P (Strelka's verdict, and GPOS's own later reasoning) or sustain C? The later evidence in the register already argues for P.

## 12. Reusable learning candidates (Bones — candidates only, promotion after actual use)

- **B-S1 — Strict-alternative retention.** Keep a stricter verdict alongside the candidate; it caught 4/4 scope-sensitive over-claims here.
- **B-S2 — Multi-pass version-conflict detection.** Same URL, different retrieval route (opened page vs search excerpt) as a deliberate check; it found the Equilibrium age conflict.
- **B-S3 — Inaccessible-vs-missing distinction.** Status-level, not prose-level: inaccessible evidence must not become M, and missing evidence must not become P.
- **B-S4 — Per-cell publication-date field.** Freshness becomes checkable only when the date (or its absence) is recorded per cell.
- **B-S5 — Headline-findings prioritisation.** Seven prioritised findings for the human before the full table.
- **B-S6 — Source-route labelling.** Directory card / detail page / provider page recorded separately per cell, so retrieval-route disagreements are visible instead of looking like judgement disagreements.
- **B-S7 — Reason-first labelling.** Write the reason, then choose the label that matches it; both sides' premature confirmations in this packet sit exactly where the reason already contained the caveat.

## 13. Traffic-light summary

| Item | Verdict |
|---|---|
| Derived 130-cell table vs originals | **GREEN** — 130/130, 0 mismatches |
| Filtration replay vs register | **GREEN** — 65/65, 0 mismatches |
| Retrospective audit (this report) | **GREEN** — within L1–L7, D-I1–D-I6 |
| Strict blind reproduction | **RED / HOLD** — no frozen snapshots (D-I1) |
| Human adjudication | **PURPLE** — pending, Owner / human authority |
| GPOS filtration as a system | **YELLOW** — careful and auditable; flag is status-derived; disputed S never reaches a human; release false everywhere |
| Strict alternative mechanism | **GREEN** — best self-correction in the packet, narrow but real |
| GPOS candidate S claims | **YELLOW** — 15/29 disputed by Strelka; 4 reverted by strict alternative |
| Strelka's method (dates, inaccessible-vs-missing, headlines) | **GREEN** — adoptable as-is, see §8 |
| Either side as overall "winner" | **HOLD** — no adjudicated ground truth; declaring one would be an unsupported GREEN |
| Experiment design fairness (as documented) | **YELLOW** — same retained criteria wording, independence as reported; prompts, source versions, and Strelka's configuration unverified; n = 5 listings |

## 14. Limitations restated (so the report cannot be misread without them)

- No frozen snapshots of the original public pages: all source-version conclusions are about the retained records, not the live listings (L2 / D-I1).
- Filtration is a reconstructed replay, not the original native log: holds are "documented in replay", never "verified native HOLD" (L4 / D-I2).
- Delivered prompts, session telemetry, and Strelka's configuration are unverified: fairness is judged "as documented" only (L1, L5 / D-I3, D-I4).
- No human adjudication: every "who was right" statement in this report is a classification of the retained evidence for adjudication, not a final truth (L5 / D-I5).
- 65 paired criterion instances (130 reviewer judgements), not 130 independent specimens; n = 5 listings. No general claim about "standard AI" or about GPOS architecture in general follows from this packet.
- The stage "before / after / total" counts and the six "zero_repeatability" tests in the replay summary are unexplained / undefined in the packet and were not relied on.
- If any public professional detail in the retained packet is out of scope under Owner policy, STOP and request a separately redacted derivative; this report reproduces none of it.
