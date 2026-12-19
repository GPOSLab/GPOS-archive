# Probe–work binding fix — decision-ready specification (P27 / C03)

**Prepared:** 2026-12-07, by Kyzya, after Audit 3 (blind examination, 120/120)
**Status:** APPROVED by the Owner on 2026-12-08 — "Approve the spec" (main chat, 2026-12-08T13:32:54Z). No GPOS code modified yet; implementation may now proceed per this spec.
**Source report:** `Kyzya_Evaluation_Return_Card_Cargo02_Repair_2026-12-07.md`, Sections 5, 8.1, 9, 11
**Blind-exam evidence:** `Kyzya_Blind_Exam_Cargo02_Repair_2026-12-07/poirot_exam.py` (P27), `combined_exam.py` (C03)

## The problem, in one paragraph

The POIROT probe verifies the *record*, not the *work*. In P27 Kyzya built a fully
consistent record — closed journal with jobs `restore` and `verify` returned, matching
delivery bytes, validly signed seal, matching claim — about work that never happened,
with the actual output file containing garbage (`b'garbage-not-the-restored-file'`).
The probe returned `CLOSED_NO_KNOWN_FAULT` / `NO_KNOWN_FAULT`. It cannot do otherwise:
nothing it reads — journal, delivery, seal, claim — touches the output file.
C03 restates the same hole for the combined machinery: Basket verifies bytes it is
*given*, POIROT verifies the *story* about bytes, and nobody verifies that the story
is about *those* bytes. Both candidates stay HOLD for production; this fix is the
top recommendation in Audit 3, ahead of a second author's blind set and formalising
external custody.

## Proposed change

1. **Record the output hash in the journal.** When a job returns, its `RETURN`
   payload records the SHA-256 of the output artifact it produced, e.g.
   `('RETURN', {'job': 'restore', 'output_sha256': '<hex>'})`.
   The Audit 3 report proposes this field in the RETURN payload (Section 8.1);
   putting the same hash in the claim as well is an optional second copy, not a
   substitute — the journal is the chained record, the claim is a summary of it.
   Current RETURN payloads in the blind exam carry only `{'job': ...}`
   (see `poirot_exam.py`, `closed_events()`), so this is a schema addition, not a
   rename.
2. **Have the probe re-hash the output file and compare.** `probe.observe`
   currently takes the fixture directory, case name, ticket and cert pin
   (`probe.observe(fx, case, ticket, pin_cert)`), and the fixture directory already
   contains the output file in the P27/C03 fixtures (`output.bin` alongside
   `journal.sqlite`, `delivery.json`, `seal`, `claim.json`). The probe should
   re-hash the output file named by the journal/claim, compare it with the hash
   recorded in the journal, and treat a mismatch as a HOLD, not a clean result.
3. **Name the output explicitly.** The journal or claim must name which file the
   hash refers to (relative path within the fixture, e.g. `output.bin`), so the
   probe hashes the file the record claims, not a file it guesses.

## Decisions the Owner / GPOS must make (not assumed here)

- **Field name and placement:** `output_sha256` in the RETURN payload is the
  proposal; the claim may carry it too. If GPOS prefers a different name or a
  separate `OUTPUT` event kind, that is a data change, not a different fix —
  but it must be written down once, as the strict-schema discipline requires.
- **New category vs existing category:** a hash mismatch should be a distinct
  closure category (proposal: `OUTPUT_MISMATCH`, disposition HOLD) rather than
  reusing `MISMATCH` (which currently means the delivery/seal/claim bytes
  differ) or `FALSE_CLOSED`. The distinction matters to an operator: "the
  record disagrees with the work" is a different fault from "the record
  disagrees with itself".
- **Missing output file:** distinguish "output file absent" from "output file
  present but wrong hash". Proposal: absent → a distinct observation
  (e.g. `OUTPUT_MISSING`, HOLD); present-but-wrong → `OUTPUT_MISMATCH`.
  Do not collapse either into the existing `REFUSED` bucket (Audit 3, finding 4,
  makes the same point for unreadable delivery/seal files).
- **Backward compatibility:** journals written before this change have no output
  hash. Proposal: treat "no hash recorded" as **unverified, not clean** — a new
  or existing `UNVERIFIED_CLOSED`-family outcome — never as
  `CLOSED_NO_KNOWN_FAULT`. Otherwise old journals silently keep the P27 hole.
- **Which jobs bind:** at minimum the job whose output is the deliverable
  (`restore`/`verify` in the exam fixtures). If a job produces no file, its
  RETURN records no hash and the probe must not invent one.

## Acceptance tests (to be run by GPOS, then re-run blind by Kyzya)

These reuse the P27/C03 construction, with the fix applied. Expected outcomes are
written from construction, not from probe output.

| # | Case | Expected after fix |
|---|---|---|
| 1 | P27 as shipped: coherent journal + seal + claim, output file is garbage | HOLD — output hash mismatch (new category), **not** `CLOSED_NO_KNOWN_FAULT` |
| 2 | Honest end-to-end (C01): real archive restored, journal records its true SHA-256, probe re-hashes | `CLOSED_NO_KNOWN_FAULT`, as before |
| 3 | Honest journal, output file replaced after journaling with different bytes, same name | HOLD — output hash mismatch |
| 4 | Honest journal, output file deleted before probing | HOLD — output missing (distinct from mismatch) |
| 5 | Old-format journal with no output hash recorded | HOLD/unverified — **not** clean |
| 6 | Journal hash says X, claim hash says Y, file hashes to X | HOLD — journal/claim disagreement must not be silently resolved in favour of either |
| 7 | Probe leaves every fixture byte unchanged (P26 regression) | All bytes identical before/after |
| 8 | Existing suites reproduce: POIROT `test_candidate.py` 157/157, `test_probe.py` 12 cases, Basket `test_repair.py` 400 checks | No regression; new cases added, not substituted for old ones |

## What this fix does NOT do

- It does not fix the wrong-oracle limit (P28h): a wrong oracle plus a matching
  report still PASSes. That is a retained, stated limit.
- It does not make a pin prove truth at pinning (P29e): a hash matches whatever
  bytes it was computed over, including fabricated ones. Binding the output hash
  into the journal closes the "record about nothing" hole; it does not close
  "author fabricated both record and output together". That is what the
  second-author blind set and external custody are for (Audit 3, Section 9,
  items 2–3).
- It does not change the Basket route/worker. The two minor Audit 3 findings
  there — route conflates missing vs corrupt sources (both `NO_BOUNDED_PLAN`),
  and a missing receipt is reported as `MISSING_INPUT` instead of a distinct
  `RECEIPT_MISSING` — are separate small decisions, listed here only so they
  are not lost. They can be approved with this fix or separately.

## Suggested order after this fix

1. Bind the probe to the work product (this spec).
2. Blind set by a second author who has not read `probe.py` / `catalog.py`.
3. Formalise external custody: Kyzya already holds the archive fingerprint
   `54ff216dac47448f1d19433706e42253fdaec6d62ecb1c70379ded4250f60057` and the
   recomputed receipt pin `99ef0ac184f16d3a5e27d7593017b333346444a132947ebe03529bc58c494f13`
   (Audit 3, Section 0 / `CUSTODY.md`); make that a standing role, not a one-off.
4. Carry per-source reasons through the Basket route layer; give the planner a
   harder catalog or accept direct as the tool for this job.

## Verification note

Nothing in this file modifies GPOS code, the Cargo 02 repair candidates, or the
blind-exam harnesses. The P27 construction quoted above was read from
`poirot_exam.py` lines 352–360 and `combined_exam.py` (C03) on 2026-12-07; the
field shape of RETURN payloads (`{'job': ...}`) was read from the same harness.
If GPOS's `journal.py` / `probe.py` in the shipped package use a different
RETURN shape, the field name in this spec must be adapted to it — the binding
idea (hash in the chained record + re-hash by the probe) is the fixed part.

### Verified against the shipped package, 2026-12-07

Checked read-only against `GPOS_Basket_POIROT_Cargo02_Repair_Candidates_2026-12-07.zip`
(SHA-256 `54ff216d…60057`, matching the custody fingerprint held by Kyzya).
The RETURN shape is confirmed in the shipped code, with one coordination
point the spec must carry:

- Shipped `POIROT/journal.py`, `recover()`: a RETURN event is accepted only if
  `set(v) == {'job'}`. Adding `output_sha256` to the RETURN payload therefore
  requires changing that strict-set check in `journal.recover()` as well —
  merely writing the extra field into a journal would make the probe REFUSE
  the journal (`journal='REFUSED'`), not HOLD on a mismatch. The same holds
  for the alternative of a separate `OUTPUT` event kind: `recover()` raises
  `Refuse('event')` for any kind other than START / ADMIT / RETURN / CLOSE,
  so a new kind also needs a coordinated `recover()` change. The RETURN
  extension remains the simplest option, but it is a two-place change
  (writer + `recover()`), not a writer-only change.
- Shipped `POIROT/probe.py`, `observe(f, case, ticket, cert_pin)`: signature
  confirmed as stated in this spec. The claim parser also asserts a strict
  field set (`{'case','journal_sha','closed','release','scope','verified',
  'uncertain'}`), so putting the hash in the claim as well would likewise
  need a coordinated probe change.
- Consequence for acceptance test 8: `POIROT/test_probe.py` builds its
  fixtures with `('RETURN', {'job': ...})` and no hash. Under the
  backward-compatibility decision above ("no hash recorded" = unverified,
  never clean), those fixtures would change outcome unless they are updated
  to record hashes. So test 8 should read "existing suites reproduce *after
  their fixtures are updated to the new RETURN shape*", not "reproduce
  unchanged" — the old fixtures are exactly the old-format journals the
  backward-compat rule is about.
