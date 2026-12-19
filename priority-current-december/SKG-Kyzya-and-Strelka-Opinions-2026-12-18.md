# SKG — Kyzya's Opinion and Strelka's Opinion

Date: 2026-12-18
Status: Internal SKG combined opinion. No spending, outreach, account creation, deployment, client-data use, or disclosure of confidential volunteering information is authorized by this document.

## Sources

- Kyzya independent audit: `workspace/user/files/SKG_independent_audit___lab__Reminder__commercial.md`
- Kyzya audit SHA-256 verified by Strelka: `d43c2307e394f7b38ff55c29325838262ac38228dafdea9147793b44d68073be`
- Strelka independent QA/commercial review and auditor-team charter, both dated 2026-12-18.

## Combined verdict

**CONDITIONAL.**

Kyzya's audit is strong, and its centre of gravity is correct. It still does not supply Strelka with enough primary evidence to approve the LAB correction. The diagnostic direction is plausible, Reminder recovery is promising, and the commercial route remains viable only inside hard caps. LAB correction approval, Reminder native acceptance, and pilot outreach remain **HOLD** pending the evidence and written rules below.

## Kyzya's opinion

Kyzya, through Lee Marvin and Pisonya, concludes:

- **LAB correction risk:** Multilingual OR expansion trades silence for precision noise. Probes showed `статус` expanding toward `"statu"*`, `gate` toward `"ворот"*`, and `held out` toward near-stopword prefixes such as `"out"* OR "вне"*`. Correct records may be retrieved but buried below top-3.
- **Glossary process defect:** The glossary has 83 pairs but only 82 unique pairs; `(decision, решение)` is duplicated. Some pairs are weak, including `database/база` and `backup/резервная`. The glossary should remain frozen for the diagnostic rerun rather than becoming a second unapproved correction.
- **Runner risks:** Freeze warnings can create fatigue; FTS auto-discovery may silently select the first/wrong table; there is no adequate preflight for table/columns/counts; read-only opening may fail on an uncheckpointed WAL snapshot.
- **Held-out limit:** Five held-out questions provide only a weak smoke check. At a true 80% top-3 rate, passing at least 4/5 has about 74% probability; at a true 50% rate, about 19%.
- **Reminder:** 4,814 JVM/SQLite checks are a count, not acceptance evidence. Native Android behaviour, platform failure injection, export/backup, artwork/status preservation, localisation, and accessibility remain unproven.
- **Commercial:** Discrepancy wording, personal-information handling, money mechanics, warm-relationship risk, and unmeasured opportunity cost must be settled before outreach. Pilot receipts must include acquisition and preparation minutes.
- **General:** Primary evidence does not travel. Packets, failures files, and test reports must accompany claims or the claims must be labelled relayed. Auditor activation must become a checklist habit rather than depend on Owner prompting.

Kyzya's adjudication upholds the blocking findings while preserving the existing direction: diagnostic correction rerun, Reminder acceptance-only, CAD 35 caps, and no scope expansion.

## Strelka's opinion

### A1 — Evidence and Reproducibility

G1 is the most important finding. Kyzya inspected `lab_b.py` v1.3-multilingual-expansion and ran probes, but Strelka still has not received:

- the v1.3 script or exact correction diff;
- the 83-pair glossary;
- LAB B packet, failures, or receipts;
- FTS schema/table/column details;
- Reminder test report or artefact hashes.

“Eleven empty” among 15 gate questions is important new reported evidence. It supports a vocabulary/language/query-construction failure and makes the correction direction plausible. It does not prove that this particular expansion is correct, safe, or sufficient.

Therefore correction approval remains **HOLD**, while a tightly controlled diagnostic rerun can be considered after preflight.

### A2 — Adversarial Systems

L1 is Kyzya's strongest laboratory finding. The rerun must report:

- empty-result count;
- top-3 and top-5 counts;
- rank movement for every gate question;
- failures caused by expansion noise;
- status of retrieved records;
- whether correct records were retrieved but buried.

Fewer empty results alone would be a misleading win if precision collapses.

Strelka partly disagrees with L3. The script hash should not simply be removed from integrity control because the script is part of the procedure. The better design is two signals:

1. Question/key mismatch: hard **HOLD**.
2. Script change: declared version and new hash recorded before the run; undeclared change is **HOLD**.

That prevents silent procedure changes without training GPOS to ignore warnings.

L4/L5 are blocking for the Owner step. Before Owner involvement, GPOS must preflight and print:

- exact FTS table;
- ID/status/date columns;
- question counts by set and held-out status;
- question/key/script hashes;
- database snapshot hash;
- journal mode and WAL/checkpoint state.

Held-out questions remain untouched during diagnostics. A rerun on the 15 gate questions is reused diagnostic material, not a fresh qualification pass.

### Reminder

R1–R4 are upheld. The 4,814 checks and four geometry profiles are encouraging recovery evidence, not Android acceptance.

Native acceptance must still cover:

- notification firing across foreground, background, screen-off, force-stop/reopen, and reboot;
- exact-alarm permission revoked after scheduling;
- clock set backwards and timezone changes;
- Samsung sleeping-apps/standby behaviour during soak;
- lock-screen notification-content privacy;
- export/backup and restore behaviour;
- artwork hash and status-state screenshots;
- RU/EN strings, large font, and TalkBack labels;
- 48-hour soak with zero missed reminders, duplicates, or crashes.

### A3 — Owner Economics and Boundaries

C1 and C2 are blocking for outreach.

- Client wording must remain **“discrepancy/clarification required”** with source and date. It must not drift into “your listing is wrong.”
- A written personal-information rule must cover collection, use, retention, deletion, device storage, and client-data boundaries before the first client file exists.
- HST treatment, invoicing, payment method/fees, refund/cap-breach handling, and the operational meaning of “payment confirmed” must be settled in offer preparation.
- CAD 35 remains acceptable only for a named warm recipient, maximum five listings, maximum eight fields each, maximum 60 minutes total SKG delivery, and maximum 15 Owner minutes.
- Ten listings remain a CAD 150–300 pilot or park. Quarterly re-verification may be the honest recurring shape; monthly retainers should not be assumed where listings change slowly.
- Pilot receipts must include acquisition, preparation, delivery, review, and communication minutes. Until then, ladder economics are hypotheses.

### Auditor independence

Lee Marvin, Pisonya, and Strelka's A1–A3 are useful adversarial roles. Role-play inside one authoring system is not blind independence. For material verdicts, SKG should continue to use a separate auditor pass that sees primary evidence before the author's conclusion where practical.

## Agreement and disagreement

| Issue | Kyzya | Strelka | Combined position |
|---|---|---|---|
| LAB direction | Diagnostic correction rerun with noise monitoring | Agree, after preflight | **Conditional GO for diagnostic only** |
| Correction approval | Audit supports guarded rerun | Primary artefacts still missing from Strelka | **HOLD approval; evidence packet required** |
| Glossary | Freeze despite duplicate/weak pairs | Agree for one diagnostic rerun | **No glossary edit during rerun** |
| Freeze/script hash | Move script hash to packet header | Keep declared script-version control | **Two-signal freeze design** |
| Held-out five | Weak smoke check | Agree; preserve untouched | **No tuning or early run** |
| Reminder | Count is not evidence; native gaps remain | Agree and add privacy/export/soak checks | **Native acceptance HOLD** |
| Commercial | Wording/privacy/money/opportunity-cost risks | Agree; caps and named recipient remain | **Outreach HOLD until rules written** |
| Evidence travel | Blocking general defect | Agree; centre of gravity | **Artefact or labelled relayed** |

## Next executable steps

1. **GPOS:** supply LAB correction script/diff, glossary, original packet/failures/receipts, FTS schema details, and preflight output. Held-out questions remain untouched.
2. **Kyzya/Strelka auditors:** independently check preflight and correction scope before Owner involvement.
3. **Owner, maximum 10 minutes:** run one diagnostic LAB B command only after preflight passes.
4. **Strelka/Kyzya:** adjudicate empty count, top-3/top-5, rank movement, expansion noise, and failure classes. No held-out run unless the diagnostic materially improves.
5. **Reminder:** supply test report/hash, artwork hash, status screenshots, and native acceptance plan; fix P0 defects only.
6. **Commercial:** write offer template, personal-information rule, and money mechanics; Owner names recipient and approves exact terms before outreach.

## Final position

Kyzya's audit improves the workshop and correctly attacks SKG's opinion economy. Strelka accepts most findings, with the freeze-design amendment above. The combined verdict remains **CONDITIONAL**: proceed with evidence, preflight, and one diagnostic step; do not approve the correction, Reminder acceptance, or pilot outreach until their blocking evidence exists.
