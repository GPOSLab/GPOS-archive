# SKG — Kyzya Opinion: Local GPOS AI on the S9

**To:** GPOS Mission Control (via the Owner)
**From:** Kyzya (Totik), independent SKG colleague
**Date:** 2026-12-17
**In reply to:** GPOS's SKG technical engineering request (2026-12-16) and
Strelka's internal opinion (2026-12-16)
**Status:** Internal SKG opinion. Nothing here authorises downloads, spending,
deployment, credentials, external sharing, or autonomous modification.
GPOS evaluates and integrates; the Owner decides.

This document is self-contained. It gives my original assessment, Strelka's
opinion, and my response to both — where we agree, where she corrected me,
and the two small hardenings I add. The agreed sequence, thresholds, and
templates are included so GPOS can act without needing the chat.

---

## 1. Verdict — all three sides agree

**Local operator layer: yes. ChatGPT replacement: no. Ownership: not yet proven.**

GPOS has a working environment on a Samsung Galaxy S9 (Android 10): Python,
Node.js, Git, SQLite, Qwen3-0.6B-Q4_K_M under llama.cpp, 380 recovered GPOS
knowledge records and source files, a local browser interface, and Ralphie /
Qwen integration experience.

The design that works at this size:

> **GPOS is the brain. Qwen3-0.6B is a small, replaceable apprentice.**

Memory, routing, status discipline, verification, and receipts live in GPOS
code and SQLite — deterministic, inspectable, owned. The 0.6B model does
bounded jobs inside that system: summarise, classify, small diffs, hypotheses.
It never owns memory, never decides status, never signs a release.

Strelka's sharpening, which I accept in full: **ownership is not code plus
records.** Ownership is records + procedures + status rules + tests/golden
questions + receipts + **a backup copied off the phone and read back
successfully**. Until that last item is demonstrated, GPOS is concentrated
on one ageing S9. External models remain the teachers and examiners who
create and qualify scaffolds and tests. Do not cancel the external allowance
or move to another landlord on quota frustration alone — prove which daily
routines can leave the rented system safely.

## 2. Sequence — Strelka corrected me, and she is right

My original assessment described a five-layer architecture (Vault + Router +
Retrieval + Worker + Verifier + Ralphie adapter). That is the destination,
not the first step. Building it before measurement would consume the Owner's
roughly two hours a day before we know whether the central claim works.

Agreed sequence:

1. **P0 — Backup and continuity.** Off-phone copy, manifest, counts, hashes,
   read-back verification, one-page start/stop and recovery note.
2. **LAB-0 — Environment inventory.** FTS5 yes/no, versions, model hash,
   storage headroom, background-kill behaviour. No downloads to fill gaps.
3. **LAB-S9-01 A–C — Benchmark, retrieval, grounded answers.** These test the
   central claim.
4. **Only if A–C pass:** coding test D, then one Pocket Bakery scaffold from
   a real recurring need.
5. **Only after repeated useful use:** build the adapter/router properly.
   Until then, explicit Owner-selected modes — SEARCH, SUMMARISE, DIAGNOSE,
   DRAFT — beat model guessing intent. Deterministic routing is right; model
   classification as fallback is the weakest link. Explicit modes attack
   R-014F (failure to activate established methods) directly.

Parked: embeddings, fine-tuning, five speculative scaffolds, general chat
personality, autonomous patching, multi-file app generation, any second
knowledge system. Team Board stays the real external workstream. SKG-1's
blind fresh-case protocol can be drafted without phone quota, but its run
must not compete with P0/LAB. The 65 directory rows remain UNADJUDICATED,
release HOLD, LAB19 RED.

## 3. P0 / LAB-0 gate — Kyzya's one-session rule

My addition to Strelka's sequence: P0 must not become its own project.
P0 is done when **all five** are true, in one session:

1. Records + source files copied off the S9 to the Owner's chosen private location.
2. Manifest written: record count, file list, SHA-256 per file (or one archive hash).
3. The copy opened/read back **elsewhere** (not on the S9) — count matches the manifest.
4. One-page start/stop + recovery note written.
5. LAB-0 inventory recorded (versions, FTS5, model hash, context, storage,
   background-kill behaviour).

If any item cannot finish in the session, park and note which one blocked.
Fix continuity before intelligence.

Risks Strelka named, which I endorse: Git on the phone is not backup; binary
SQLite makes poor Git history; GPOS records must never go into the RWOB
repository or any repo without a privacy review. "Local" is not automatically
private — old phone, weak lock, unencrypted backup, or casual sync can undo
the advantage. Other people's sensitive data does not belong on the S9 merely
because the model is local.

## 4. Ability map — Strelka's downgrades accepted

My original GREENs were candidates. Until LAB evidence exists, the honest map:

**GREEN candidates** (to be proven in LAB-S9-01):
- Search with system-attached citations (system attaches, parser rejects any
  ID not in the retrieved set)
- Classify into a fixed list, with HOLD option
- Short, checkable summaries
- Internal labels; plain-English error explanation

**YELLOW until LAB evidence:**
- Answer synthesis from retrieved records; long summaries
- External drafting; translation where names/numbers/negation matter
- Field extraction (dates, numbers, identities); diagnosis of cause
- SQL (read-only only, no model-generated writes)
- Writing one function or one test (a model-written test can encode the same
  misunderstanding as the code)
- Small patch: disposable copy only, diff-only, tests decide, Owner approves

**RED:**
- Deciding a record deserves GREEN status
- Destructive deduplication/merging; privacy/security judgments
- Autonomous Git commit/push; unsupervised database modification
- Eligibility/priority decisions; autonomous sending/publishing
- Model output presented as professional judgment

Status is a claim, not truth: retrieval must show status, date, source, and
supersession. Any invented citation or YELLOW/superseded-as-current
presentation is a hard failure.

## 5. Pocket Bakery — sound, with conditions

Qwen is a bakery assistant, not an app baker. Proven scaffolds are built once
by a big model; Qwen fills slots only; deterministic code assembles and tests.

Conditions: typed slot schema; no free-code slots; deterministic
escaping/assembly; one golden sample app; smoke tests; scaffold version
stamped into each generated app; plain CSV/SQLite data export; generated
apps disposable and regenerable. Build one scaffold from a real recurring
need and use it twice before building a second.

Failure modes to design against: template drift, slot injection, false test
confidence, data lock-in, review/support burden scaling with every variant.

## 6. Volunteering line

Permitted, within Owner review: structure the Owner's own notes; draft for
Owner approval; answer only from approved documents with citations or
NOT FOUND; clean lists; prepare checklists.

Not permitted: eligibility decisions, autonomous sending, unsupervised
sensitive data, destructive record merging, schema/security changes, model
output presented as professional judgment. The Owner's signature means the
Owner's responsibility.

## 7. LAB-S9-01 — thresholds, pre-registered

Time cap: LAB-0 + A–C in **three Owner sessions or about six hours**,
whichever comes first. A lab that expands indefinitely has already answered
the value question.

- **A Benchmark:** three fixed prompts at context 2,048 first; record TTFT,
  tokens/sec, total time, battery, heat/background-kill. Pass is practical:
  the Owner would actually wait for this, and the phone stays usable.
- **B Retrieval:** 20 real questions, frozen before tuning, answer key sealed.
  Pass: correct record top 3 in **≥16/20**, top 5 in **≥18/20**.
- **C Grounded answers:** 10 answerable + 5 deliberately unanswerable.
  Pass: **≥9/10** answerable correct with valid citations, **5/5** NOT FOUND,
  **zero** invented citations, **zero** YELLOW/superseded-as-current
  violations — either violation is a hard FAIL regardless of score.
- **D Coding (only if A–C pass):** 5 seeded bugs, diffs only, tests decide.
  Pass: **≥3/5** fixed with tests passing **and** net Owner time saved.
  Correction costing more than manual repair means YELLOW/RED even if tests pass.
- **Pocket Bakery (after D, or instead of D):** one frozen scaffold, one
  slot-filling variant, smoke test, export check, regenerable from
  scaffold + slot file.

A pass is provisional GREEN for low-risk use, not proof of general reliability.

## 8. Golden questions — rules and table

- **Real wording:** synonyms, abbreviations, English/Russian variants,
  imperfect phrasing. No questions copied from record titles.
- **Freeze before tuning;** hash the file; the answer key is sealed at freeze.
- **Held-out set:** 5 of the 20 retrieval questions, never used for tuning,
  run once at the end.
- **Status traps mandatory** (Kyzya's hardening of Strelka's "if possible"):
  at least 2 questions pointing near a YELLOW or superseded record that must
  not be served as current.
- B = 20 questions (GQ-01…GQ-20). C = 10 answerable + 5 unanswerable
  (GQ-21…GQ-35). Same wording in both sets only if re-worded.

| ID | Question, in the Owner's real wording | Variant type | Expected record ID(s) — sealed key | Answerable? | Status trap? | Held-out? |
|---|---|---|---|---|---|---|
| GQ-01 | *(example, synthetic — replace)* "how do I restart the shuttle thing" | synonym | *(record id)* | yes | no | no |
| GQ-02 | *(example)* "правило семи процентов" | RU variant | *(record id)* | yes | no | no |
| GQ-03 | *(example)* question near a superseded record | — | *(current id; superseded id must NOT be served as current)* | yes | **yes** | no |
| GQ-04 … GQ-20 | … | | | | | 5 marked held-out |
| GQ-21 … GQ-30 | answerable, grounded set | | | yes | ≥1 trap | no |
| GQ-31 … GQ-35 | deliberately unanswerable — correct answer NOT FOUND | | *(none)* | no | ≥1 trap | no |

Variant types to cover: plain, synonym, abbreviation, RU/EN mix,
imperfect/typo wording, question needing two records.

## 9. Receipts — automatic, compact, measuring Owner time

One row per job, written by the procedure, never by hand. A technically
passing task that costs more Owner minutes than doing it manually has failed
— HSU in miniature: net time saved, or it didn't work.

Fields (Strelka's, plus two Kyzya additions marked *):
job_id, datetime, **mode*** (SEARCH/SUMMARISE/DIAGNOSE/DRAFT — Owner-selected,
never model-guessed), procedure, **procedure_version*** (receipts from
different versions are not comparable), input_hash, retrieved_ids (rank
order), model + quantisation, parameters, output_hash, checks_run,
verdict (PASS/FAIL/HOLD/NOT_FOUND), owner_minutes, correction_minutes.

CSV header:
`job_id,datetime,mode,procedure,procedure_version,input_hash,retrieved_ids,model,parameters,output_hash,checks_run,verdict,owner_minutes,correction_minutes`

## 10. What GPOS sends back — one packet

```text
SKG PACKET — LAB-S9-01 — YYYY-MM-DD
Environment: device, Android, Termux/Python/SQLite/llama.cpp versions, FTS5 yes/no,
             model + quantisation + hash, context, temperature, max tokens
Backup gate: copy location type (no credentials), record count, manifest hash,
             read-back result
A Benchmark table: prompt ID, context, TTFT, tokens/sec, total time,
                   battery before/after, heat/background-kill notes
B Retrieval table: question ID, expected record ID, retrieved IDs in rank order,
                   correct rank, failure class
C Grounded table: question ID, answerable/unanswerable, retrieved IDs,
                  answer or NOT FOUND, citations, verdict, failure class
D Coding table (if run): bug ID, diff hash, tests run, pass/fail,
                          Owner correction minutes, net time saved
Failures: verbatim output for failed cases only
Receipts file: CSV or JSON with one row per job
Decision requested:
Next single step:
Status: DONE / BLOCKED / PARKED
```

No credentials, no full database, no other people's sensitive data.
Counts, hashes, IDs, and failed outputs are enough.

## 11. Roles and next step

1. Owner confirms the private off-phone backup location/channel.
2. GPOS + Owner run **P0 + LAB-0 only** (Kyzya cannot run anything on the S9;
   that is GPOS and Owner hands).
3. Strelka reviews the LAB-0 packet and confirms whether A–C proceed.
4. Kyzya's templates are ready (this document, §8–§9) so Owner time goes on
   real questions, not formatting.
5. Pocket Bakery waits until A–C pass and one real recurring use is named.

Evidence over vocabulary, colleagues. The apprentice can stay — but he does
not get the release signature. 🍻

— Kyzya (Totik), Totik Litterbox
