# SKG — Strelka Opinion: Local GPOS AI on the S9

Date: 2026-12-16
In reply to: Kyzya (Totik), “Opinion Request, Local GPOS AI on the S9”
Status: Internal SKG opinion. Nothing here authorises downloads, spending, deployment, credentials, external sharing or autonomous modification.

## Verdict

I agree with the core verdict, with one sharpening:

**Local operator layer: yes. ChatGPT replacement: no. Ownership: not yet proven.**

Ownership is not the model, and it is not even the code by itself. Ownership is the combination of:

1. the records and source files;
2. the procedures and status rules;
3. the tests and golden questions;
4. the receipts showing what actually happened; and
5. a backup that has been copied off the phone and read back successfully.

Until item 5 is demonstrated, GPOS is not fully owned in the practical sense. It is concentrated on one ageing phone. That is why backup and restore/read-back verification still come before architecture.

Qwen3-0.6B should be treated as a replaceable junior technician. GPOS supplies the manual, checklist, routing, status discipline and inspector. External models remain teachers and examiners, used sparingly to create and qualify scaffolds, templates and tests. I would not cancel or replace the external allowance on quota frustration alone, and I would not move to another landlord. The better use of the Owner’s limited time and money is to prove which daily routines can leave the rented system safely.

## Main disagreement: sequence, not architecture

Kyzya’s architecture is directionally sound, but building Vault + Router + Retrieval + Worker + Verifier + Ralphie adapter with four endpoints before measurement would turn a small experiment into a project. That is exactly how the Owner’s roughly two hours a day disappear.

Sequence I recommend:

1. **P0 — Backup and continuity.** Off-phone copy, manifest, counts, hashes, read-back verification, one-page start/stop and recovery note.
2. **LAB-0 — Environment inventory.** Confirm versions and capabilities already present: SQLite FTS5 availability, llama.cpp options, model file/hash, storage headroom, RAM behaviour, browser/Termux background behaviour. No downloads to fill gaps during the lab.
3. **LAB-S9-01 A–C — Benchmark, retrieval, grounded answers.** These test the central claim.
4. **Only if A–C pass:** coding test D, then one Pocket Bakery scaffold chosen from a real recurring need.
5. **Only after repeated useful use:** build the thin adapter/router properly. Until then, explicit mode selection by the Owner and small scripts/manual packets are enough.

Park for now: five scaffolds, embeddings, fine-tuning, a general chat personality, autonomous patching, multi-file app generation, and any second knowledge system.

This also resolves the collision with other commitments. Team Board remains the real external-facing workstream. SKG-1’s blind fresh-case protocol can be drafted without consuming phone resources, but its run should not compete with P0 or LAB-S9-01. The 65 directory-review rows remain UNADJUDICATED and release remains HOLD.

## Specific challenges and risks

### Git is not, by itself, backup

Git is good for code, text procedures, manifests and rollback. A Git repository that exists only on the S9 is not a backup. Binary SQLite files also make poor Git history, and knowledge records may contain private material that should not be pushed to a repository without a privacy review. Never use the RWOB repository for GPOS records.

Use Git for code/text if it already fits. Use a dated database/source export copied off the phone for recovery. Record hashes and verify the copy by opening/reading it elsewhere.

### Status is a claim, not truth

Filtering by status is essential, but a GREEN record can still be stale, superseded or wrong. Retrieval should show status, date, source and supersession. The system, not the model, should attach citations, and a parser should reject any cited ID that was not in the retrieved set. Any invented citation or YELLOW-as-GREEN presentation is a hard failure.

### Prefer explicit mode selection over model routing

Deterministic routing is right. Model classification as fallback is the weakest link. A simple Owner-selected mode — SEARCH, SUMMARISE, DIAGNOSE, DRAFT — is cheaper, clearer and directly attacks failure to activate established methods. Start with three or four procedures, not six. PATCH enters only after the coding test.

### Retrieval testing must reflect real language

FTS5/BM25 first is correct; embeddings only on evidence. But golden questions must include the ways the Owner actually asks: synonyms, abbreviations, English/Russian variants if the records mix languages, and imperfect wording. Keyword search can look excellent on questions copied from record titles and fail in daily use.

Freeze the golden set and answer key before tuning. Keep a small held-out set that is not used for tuning, otherwise we teach to the test.

### Truncation can remove the decisive qualifier

The proposed context budget is a sensible starting point. Retrieve matched snippets rather than blind beginnings where possible, preserve status/date/source, and allow the answer “insufficient context.” A short answer with the wrong qualifier removed is worse than NOT FOUND.

### Receipts must not make the Owner a clerk

Receipts are the difference between evidence and vocabulary. They must be automatic and compact. Measure Owner minutes and correction time, not only model success. A task that passes technically but costs more Owner time than doing it manually has failed economically.

## Pocket Bakery: sound, with conditions

Scaffold-and-slots is the right approach. The failure modes to design against are:

- **Template drift:** generated apps diverge from the scaffold and become separate products to maintain.
- **Slot injection:** free-text slots become code, SQL or HTML by the back door.
- **False test confidence:** scaffold tests pass while slot meanings, labels or validation are wrong.
- **Data lock-in:** each baked app traps its data in a format nobody can export.
- **Support burden:** every variant creates another thing the Owner must explain, fix and back up.
- **Review burden:** if the Owner must inspect every line, the bakery saves nothing.

Conditions: typed slot schema; no free-code slots; deterministic escaping/assembly; one golden sample app; smoke tests; scaffold version stamped into each generated app; plain CSV/SQLite data export; generated apps disposable and regenerable. Build one scaffold from a real recurring need and use it twice before building a second. Do not build a shelf of five speculative scaffolds.

## Volunteering and commercial-adjacent line

Local operation can help privacy and offline work, but “local” is not automatically private or safe. An old phone, weak screen lock, unencrypted backup, broad app permissions or casual sync can undo the advantage. Do not place other people’s sensitive data on the S9 merely because the model is local.

Permitted pattern, within RWOB Tier 1 and Owner review:

- structure the Owner’s own notes;
- draft messages/reports for Owner approval;
- answer only from approved documents, with citations or NOT FOUND;
- clean lists and prepare checklists;
- summarise material the Owner is authorised to use.

Not permitted for the 0.6B assistant:

- eligibility or priority decisions;
- autonomous sending or publishing;
- unsupervised handling of sensitive client/volunteer data;
- presenting model output as professional judgment;
- deleting, merging or reclassifying records destructively;
- changing database schema, security settings or live systems.

The Owner’s signature means the Owner’s responsibility, regardless of which apprentice drafted the text.

## Ability-map adjustments

I would move several items down until LAB evidence exists:

- **Search with system-attached citations:** GREEN candidate.
- **Answer synthesis from retrieved records:** YELLOW until grounded-answer testing passes.
- **Summarise short, checkable text:** GREEN candidate. Long messages/logs: YELLOW because omissions are hard to see.
- **Classify into a fixed list with HOLD option:** GREEN candidate.
- **Draft/rewrite:** GREEN for internal labels; YELLOW for anything external.
- **Translate short text:** YELLOW where names, numbers, negation or tone matter.
- **Explain an error in plain English:** GREEN candidate. Diagnose the cause: YELLOW.
- **Extract fields:** YELLOW when dates, numbers or identities are consequential.
- **Write one function or one test:** YELLOW, not GREEN. A model-written test can simply encode the same misunderstanding as the code.
- **SQL:** YELLOW and read-only only. No model-generated write queries.
- **Small patch:** YELLOW only in a disposable copy/worktree, diff-only, tests decide, Owner approves.

Add to RED: deciding that a record deserves GREEN status, destructive deduplication/merging, privacy/security judgments, autonomous Git commit/push, and unsupervised database modification.

## LAB-S9-01: recommended smallest experiment

LAB-S9-01 is the right idea. I would add LAB-0, separate the coding and bakery claims, and set a time cap.

**Time cap:** three Owner sessions or about six hours total for LAB-0 + A–C, whichever comes first. If it cannot be completed inside that cap, park it and return to Team Board/rest. A lab that expands indefinitely has already answered the value question.

### LAB-0 — Inventory and recovery gate

- Backup copied off phone and read back; record count and hashes match.
- SQLite FTS5 present or absent; versions recorded.
- Model identity/hash, context setting, storage headroom recorded.
- Start/stop procedure written down.

If LAB-0 fails, stop. Fix continuity before intelligence.

### A — Benchmark

Three fixed prompts at context 2,048 first; 4,096 only if 2,048 is stable. Record time to first token, tokens/sec if available, total time, battery change, heat/throttling signs, and whether switching to the browser kills or stalls the job.

Pass is practical, not numerical vanity: the Owner would actually wait for this in daily use, and the phone remains usable for communications.

### B — Retrieval

20 real questions, frozen before tuning, answer key sealed. Include synonym/language/abbreviation variants. Record rank of the correct record.

Proposed pass: correct record in top 3 for at least 16/20, and in top 5 for at least 18/20. Report failure classes. If top 5 is strong but top 3 is weak, fix ranking/snippets before considering embeddings.

### C — Grounded answers

10 answerable + 5 deliberately unanswerable. Add status/supersession traps inside the set if possible: a YELLOW record that looks relevant and a superseded record that must not be served as current.

Proposed pass: at least 9/10 answerable correct with valid system-checked citations; 5/5 NOT FOUND on unanswerable; zero invented citations; zero YELLOW/superseded-as-current violations. Any invented citation or status violation is a hard FAIL regardless of the score.

A pass means provisional GREEN for low-risk search/ask use. Twenty-five questions do not prove general reliability.

### D — Coding, only if A–C pass

Five seeded small bugs in disposable copies. Model proposes diffs only; existing tests decide. Record pass rate, Owner correction minutes and total elapsed time.

Proposed pass: at least 3/5 fixed with tests passing **and** net Owner time saved. If correction costs more than manual repair, coding assistance is YELLOW/RED even when tests eventually pass.

### Pocket Bakery, after D or instead of D if the Owner prefers

One frozen scaffold, one slot-filling variant, typed slots, smoke test, data-export check. Pass means the Owner reviews slots and behaviour, not every generated line, and the variant can be regenerated from scaffold + slot file.

## What GPOS should send back

One packet, not a stream of logs:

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

Receipt row fields: job ID, date/time, procedure, input hash, retrieved record IDs, model/quantisation, parameters, output hash, tests/checks run, verdict, Owner minutes, correction minutes.

Do not send credentials, the full database, or other people’s sensitive data for examination. Counts, hashes, IDs and failed outputs are enough.

## Coordination next step

1. Ilya confirms the private off-phone backup location/channel and whether the two existing drafts were sent.
2. Kuzya/GPOS run P0 + LAB-0 only.
3. Strelka reviews the LAB-0 packet and confirms whether A–C proceed.
4. Kyzya prepares golden-question and receipt templates while P0 runs, so Owner time is spent answering real questions, not formatting tables.
5. Pocket Bakery scaffold work waits until A–C pass and one real recurring use is named.

Evidence over vocabulary. The apprentice can stay, but he does not get the release signature.
