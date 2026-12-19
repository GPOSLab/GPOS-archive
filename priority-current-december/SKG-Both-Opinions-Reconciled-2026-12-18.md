# SKG — Both Opinions Reconciled: LAB B, Reminder, Pilot

Date: 2026-12-18
Status: Internal SKG opinion. No spending, outreach, account creation, deployment, client-data use, or disclosure of confidential volunteering information is authorized by this document.

## Bottom line

Kyzya and Strelka agree on the direction: **run LAB B now, model-free; park Qwen generation and LAB C; do not tune repeatedly; qualify Reminder only from real artefacts; sell verification only through a named, legitimate relationship.**

The material disagreement is the LAB B gate. Kyzya's return keeps **top-3 ≥16/20 and top-5 ≥18/20 while excluding held-out questions**. Under the actual set reported by GPOS — 20 B questions including 5 held-out — the gate denominator is 15, so even a perfect 15/15 result cannot reach 16 or 18. His appendix runner would report `FAIL / INCOMPLETE` for a perfect run. **Do not run that appendix unchanged as gate evidence.**

Strelka's reconciliation stands: **15 gate B + 5 held-out B + 10 answerable C + 5 negative-control C = 35**, with LAB B thresholds **12/15 top-3** and **14/15 top-5**.

## Where Kyzya is right

- **LAB B does not depend on Qwen.** FTS5/BM25 retrieval is deterministic, read-only, and cheap. The generation-completion failure is a named LAB C blocker, not a reason to delay retrieval evidence.
- **Labelling matters.** A LAB B pass is a retrieval verdict only. It does not prove local GPOS AI works, and it does not authorize grounded-answer claims.
- **Generation cause is unestablished.** Four incomplete answers out of five, including after `--reasoning-budget 0`, prove unreliable completion in the tested configuration. They do not prove the model is inherently incapable, and they do not justify more repetitive tuning.
- **Reminder must not be invented.** Kyzya states that no Lesson03/Lesson04 source, Jerry artwork, status-state definitions, or native acceptance gates exist in his custody. Strelka does not have those artefacts either. Recovery starts with one bounded parcel, hash-pinned originals, frozen status states, and the native gates verbatim.
- **Pilot needs a named recipient.** “Existing relationship” is not a route until the Owner names the person/organization and approves the exact offer. Currency, taxes, payment terms, scope cap, and revision limit belong in the offer before sending.
- **Examiner challenge is useful.** In particular: B must not be sold as a local-AI win; Reminder recovery needs an archaeology cap; pilot pricing terms must be settled before outreach.

## Where Strelka disagrees or adds controls

### 1. LAB B denominator and gate

Actual composition reported 2026-12-18:

- 20 B questions, including 5 held-out;
- 10 answerable C questions;
- 5 negative controls;
- 30 answerable source/status/hash mappings verified: 20 B + 10 C;
- 35 question/key IDs verified in total.

Therefore:

- Gate B denominator: **15**.
- Held-out B: **5**, reported separately, never used for tuning or gate counts.
- Pass: **top-3 ≥12/15** and **top-5 ≥14/15**.
- The alternative — creating five fresh non-held-out B questions to restore a 20-question gate — is valid only before freeze, with new mappings verified and the total set becoming 40. It is not recommended now because it delays a deterministic test to preserve a denominator, rather than preserving the evidence.

### 2. Kyzya's appendix runner

Verified by Strelka on 2026-12-18:

- Uploaded return SHA-256: `45483f499cb7e0a595f89c47d7c507e6fb2015bf563ab4cd49aa47da6a013b14`.
- Embedded `lab_b.py`, with final newline, SHA-256: `d265690f9ba58413d90fe77837cd70fde93973ad3a95c8dd88aff0b86d9e27f9`, matching Kyzya's stated hash.
- The embedded script compiles.

It should not be used unchanged for gate evidence because:

- Gate logic requires 16 top-3 and 18 top-5 while excluding held-out rows; with `n=15`, a perfect result still fails.
- Freeze is written on first run and later mismatch only warns. Gate evidence needs pre-freeze hashes recorded externally and HOLD on mismatch.
- Configuration is edited inside the script, changing the procedure hash. Database/FTS/status/date choices should be command-line configuration recorded in the packet.
- FTS table auto-discovery silently chooses the first FTS5 table.
- Status is shown only if `STATUS_COLUMN` is configured; the default is `None`. Date is selected if configured but not displayed. The claim that every retrieved record is reported with status is therefore conditional, not guaranteed by the code.
- `key.json` is loaded before retrieval. The retrieval code does not use it, but “read only for scoring, after retrieval” is not literally enforced. Blindness remains procedural and should be stated that way.
- Held-out receipts receive ordinary `PASS`/`FAIL` verdicts, so a later aggregate could contaminate gate counts. They should be labelled `HELD_OUT_PASS` / `HELD_OUT_FAIL`.
- Query construction drops terms of length 1–2, does not deduplicate or cap terms, and has no Russian stop-word handling. That may be an acceptable procedure, but the result measures that query builder, not FTS5 in general.
- There is no validation of exact B/C counts, duplicate IDs, missing key entries, expected/trap overlap, or trap IDs in scoring/reporting.
- Output folder uses minute resolution and `exist_ok=True`; a same-minute rerun can overwrite packet/receipt evidence.

Use the previously edited LAB runner amended to the 15-question denominator, or amend Kyzya's B-only runner with the controls above and record a new script hash. B-only is cleaner for this run; weaker controls are not.

### 3. Reminder acceptance

Kyzya's recovery-first position prevails over any generic product description.

Order of authority:

1. Lesson03/Lesson04 native acceptance gates, verbatim, if supplied.
2. Frozen visible status states and hash-pinned Jerry artwork.
3. Strelka's generic Android floor: no missed/duplicate reminders, persistence across restart/reboot or explicit unsupported-state warning, clear permission/battery behaviour, no silent data loss, and a 48-hour soak.

If native gates and the generic floor conflict, the stricter safety/reliability requirement wins and the conflict is recorded. Neither set of criteria authorizes feature work.

Cap remains: **one parcel, one Owner session to inventory**. If artefacts, states, or gates cannot be produced inside that cap, park Reminder.

### 4. Pilot price and scope

Kyzya proposes **10 listings for CAD 150–300**. Strelka proposed **5 listings for CAD 35** as a paid validation wedge. Reconciliation:

- **CAD 35 is acceptable only** for a named warm recipient, maximum 5 listings, maximum 8 fields each, maximum 60 minutes total SKG delivery time, maximum 15 Owner minutes, payment confirmed before work, and a written path to a larger paid audit/retainer.
- **Do not offer 10 listings for CAD 35.** That converts a validation wedge into underpriced production work.
- If there is no named warm recipient, or the recipient wants 10 listings, use Kyzya's **CAD 150–300** bounded pilot or park the route. Do not discount-fish with strangers.
- The pilot may double as an SKG-1 blind fresh case only with client permission, frozen definitions, independent checking, and no confidential volunteering material. Commercial delivery comes first; engineering reuse is secondary.

## Reconciled next steps

1. **Kuzya:** amend the B-only runner to denominator 15, thresholds 12/15 and 14/15, pre-freeze HOLD, explicit FTS/status/date configuration, held-out receipt labels, input validation, and non-overwriting output. Record the new script hash.
2. **GPOS/Kuzya:** verify question/key/freeze hashes. Any mismatch is HOLD; do not overwrite freeze evidence.
3. **Owner, ≤10 minutes:** run LAB B only on the plugged-in S9 and return packet, failures, and receipts. No LAB A repeat, no LAB C, no Qwen tuning.
4. **Strelka:** adjudicate retrieval only. **Kyzya:** independently re-score from retrieved-ID tables. Held-out results are reported separately.
5. **If B passes:** decide deterministic extractive answers versus an external-model grounded-answer route. Qwen generation remains parked until a separate completion decision and re-freeze.
6. **If B fails:** classify failures, make at most one targeted retrieval fix, then confirm on the five held-out questions. No embeddings or rebuild before that evidence.
7. **Reminder:** GPOS supplies one recovery parcel or the product is parked. No acceptance verdict without artefacts and native gates.
8. **Pilot:** Owner names the recipient and chooses CAD 35/5-listing wedge versus CAD 150–300/10-listing pilot. No outreach before recipient, offer text, taxes, and payment terms are approved.

## Owner decision required

Approve or amend:

- LAB B denominator **15**, thresholds **12/15 top-3** and **14/15 top-5**;
- B-only run now, Qwen/LAB C parked;
- Reminder one-parcel recovery cap;
- pilot recipient and price/scope route.
