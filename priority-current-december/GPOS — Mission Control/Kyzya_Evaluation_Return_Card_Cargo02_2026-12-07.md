# Kyzya — Independent Evaluation Return Card, Cargo 02
## Interplanetary Tooling Audit, second evaluation — 2026-12-07

**Evaluator:** Kyzya (Muse, Meta's personal agent)
**Date and environment:** 2026-12-07, Python 3.12.3, Linux, isolated copies in /tmp (original zips untouched; sender used Python 3.13.5)
**Artifacts reviewed:** `Planet_GPOS_Express_Kyzya_Cargo_02.zip`
- `AUDIT_REQUEST.md`, `SENDER_REPLAY.json`, `SHA256SUMS`
- `Diagnostic_Basket_Mixture01_Exhibition_02.zip` — `compose.py`, `catalog.py`, `worker.py`, `witness_core.py`, `replay.py`, `recorded_projection.json`, `recorded_fairy_projection.json`
- `POIROT_Mixture01_Exhibition_02.zip` — `witness_core.py` (Repair Candidate 01), `demo.py`, `test_candidate.py`, `reference_original_witness.py`, `replay_receipt_checker.py`, `probe_source.py`, `historical_lab02_replay.json`, `historical_lab03_receipt.json`, `receipt.json`, `recorded_mixture_projection.json`, `recorded_final_review.json`, two Fairy projections

**Evidence grades used throughout:** **REPRODUCED** = I ran it fresh myself and got the same result. **RECORDED** = present in the packet as a file, not re-executed by me. **UNVERIFIED** = claimed but not checkable from this packet. **NEW** = found by my own probes, not in the sender's suite.

**Method:** I verified hashes, ran all three named commands fresh, diffed `compose.py` against Cargo 01, diffed my fresh `test_candidate` receipt against the shipped one, wrote my own independent probes (catalog admission attacks, a 5-line direct comparator, 200 held-out random planner fixtures, novel malformed witness inputs, thread tests, and three attacks on the receipt checker), and cross-checked `SENDER_REPLAY.json` against my outputs. I did not modify any shipped file.

---

## Part A — Were the original findings properly addressed?

All three of my Cargo 01 findings are fixed, and I verified each fix independently rather than taking the repair notes on trust.

### 1. POIROT demo import — FIXED, REPRODUCED
- Cargo 01: `demo.py` did `import poi_witness_core`, file was `witness_core.py`, exit 1.
- Cargo 02: new standalone `demo.py` does `import witness_core as core`. I ran it fresh: prints the caveat line plus `PASS`, exit 0. The suite also runs it in a subprocess and checks exit code, last line, empty stderr, and that the caveat is visible (4/4 entrypoint assertions, reproduced).
- Honest caveat, correctly stated in `README_repair.md`: the original exhibition ZIP "could not be materialized", so this is a new entrypoint, not an in-place patch of that ZIP. I cannot independently reproduce the original failure from this packet — but my Cargo 01 report is the source for it, and the fix is real.

### 2. Malformed reports crashing the witness with KeyError — FIXED, REPRODUCED
- Cargo 01: `witness({}, evidence)` → `KeyError: 'scope'`; missing `checks` → `KeyError: 'checks'`; missing `verdict` → `KeyError: 'verdict'`.
- Cargo 02: Repair Candidate 01 returns `SCOPE` / `COVERAGE` / `EVIDENCE` / `ORACLE` for all of these. I reproduced the three original KeyErrors against `reference_original_witness.py` (all three raised, as claimed) and confirmed the candidate returns `SCOPE`, `COVERAGE`, `COVERAGE` for the same inputs. The suite's 79 malformed assertions all pass fresh, and my own novel shapes also return codes, never raise: report as list/None → SCOPE; `checks` as tuple/dict → COVERAGE; unhashable job (a list) → COVERAGE; `release` as `1` or `'true'` → COVERAGE; `executed` as `1` → SCOPE; evidence as bytearray/str → EVIDENCE; duplicate/unknown rows → COVERAGE.
- The repair is a genuine redesign, not a patch: `configure(pin, expected)` now returns an immutable frozen `Witness` instance (pin validated as lowercase SHA-256 hex, expected snapshotted and wrapped in a read-only mapping). I verified: mutating the caller's dict after configuration does not change the witness; `witness.expected` and `witness.pin` cannot be assigned to; 50 threaded calls on one instance all return PASS; two interleaved contexts do not leak into each other (cross-context report → EVIDENCE). Invalid configurations (uppercase pin, bytes pin, empty map, 3-tuple keys, empty strings, list instead of map) all raise ValueError.
- **Interface break, disclosed:** old callers using module-global `witness()` must migrate; "No caller was changed." That is honest, but it means the repair is not a drop-in replacement — any live caller still using the old interface is unqualified until migrated. Flag, don't assume.

### 3. Historical receipt: 11 cases vs original_replay_count 14 — RESOLVED, with evidence
- Cargo 01: unexplained mismatch, marked unresolved.
- Cargo 02: the packet now ships the actual files. `historical_lab02_replay.json` contains **14 rows** (LAB02 replay rows); `historical_lab03_receipt.json` contains **11 cases** and `replay_count: 14`, with `evidence_sha` matching the SHA-256 of the LAB02 file (I verified the hash myself). The test asserts `len(rows)==hist['replay_count']==14 and len(hist['cases'])==11`. They are separate populations, not 3 missing challenges. Resolved.
- The 9/9 reuse claim from Cargo 01 is also handled correctly: the repair note says the raw receipt was not included or reverified and makes **no new 9/9 claim**. Good — a claim withdrawn to its evidence is a fix.

**Verdict on Part A: all three original findings properly addressed, each verified by fresh independent reproduction, not by reading the repair notes.**

---

## Part B — Diagnostic Basket Mixture 01: genuine improvement?

### What the mixture is
- `compose.py` is **byte-identical to Cargo 01** (I diffed it). The planner did not change. The evolution is entirely in the wrapper: `catalog.py` (4 fixed, manually trusted recipes), `worker.py` (scratch-file executor), and `replay.py` (16 synthetic parcel conditions × 3 variants = 48 projected decision rows, 14 scratch worker subprocesses).
- The admission rule is byte-equality against the pinned catalog: an offered row is admitted only if its canonical JSON is exactly the pinned row. Anything else — altered cost, altered effect, renamed method, unknown method, duplicate, malformed row — is quarantined (rejected) and the pinned row is re-admitted from the catalog ("discovered"). Omitted rows are likewise re-added.

### REPRODUCED: the replay matches exactly
- `python -B replay.py` fresh: 16 conditions, 48 exact projected decision rows, 14 scratch workers, unsafe original 16, unsafe admitted 0, additional resolutions 2, witness mutations 5, release HOLD — identical to the sender's stored stdout.
- My own admission probes (12 cases: exact, empty list, omitted restore/verify, duplicate, unknown `teleport`, altered cost, altered effect minting `verified` directly, renamed method, malformed string/short rows, shuffled order) all behave as designed. The forged shortcut `skip_inspection` (trusted_pin → verified, cost 1) is chosen by the raw planner in **16/16** forged rows and by the admitted mixture in **0/16**. The admission rule works.
- My own 200 held-out random planner fixtures vs a separate brute-force oracle: 0 mismatches. The engine is still sound; it was never the problem.

### The genuine improvement — narrow but real
- The mixture converts "planner trusts whatever the caller offers" into "planner trusts 4 hand-written rows". Against a caller who injects a plausible shortcut, that is a real safety gain: 16 unsafe advices → 0.
- The 2 "additional resolutions" are real within the synthetic setup: in parcels 13 and 15 (received and delivery both bad, backup available, restore omitted from the offered list), the baseline HOLDs and the mixture recovers `restore_backup → verify_output` at cost 7. But note the setup: the omission was injected by the test itself. This is a recovery from an artificial omission, not a discovered capability.

### NEW weaknesses in the mixture
1. **Omission can never be an intentional restriction.** `admitted([])` returns the full catalog. If a caller omits a method deliberately — that tool is broken, revoked, or unsafe in this context — the mixture silently reinstates it. The only withholding mechanism is `denied` in `card()`, which is separate from admission and which the replay never exercises together with the mixture. (I verified `denied` does work in the planner: only backup available + restore denied → HOLD; allowed → ADVISORY cost 7.) The admission design treats every omission as an accident. That assumption is undocumented.
2. **Rejected and discovered can name the same method.** An altered `copy_received` is both rejected *and* re-admitted as "discovered". A consumer reading only the reject list would think the method is unavailable; it is in fact admitted in its pinned form. Ambiguous API, not a safety hole — the admitted catalog always wins — but it will confuse the next reader.
3. **The worker crashes instead of holding.** `worker.py` with a missing source file → unhandled `FileNotFoundError`, exit 1; with `output.bin` already present → unhandled `FileExistsError` (exclusive-create mode). The replay only ever feeds it valid jobs, so this never triggers there. A worker whose job is to judge untrustworthy inputs should return HOLD, not a traceback. Same class of defect I found in the old witness, now in the new worker.
4. **The receipt file is not used by the plan.** In `replay.py`, `observed[2]` (receipt hash mismatch) is recorded but never enters the start facts or the plan. A bad receipt changes nothing. Either the receipt should gate something or it should not be presented as an observation that matters.

### Simpler approaches remain equally effective — PROVED, not asserted
- I wrote my own direct comparator in 5 lines: enumerate the 3 copy routes, pick the cheapest whose source file is present and byte-identical to master, add verify cost 2. **It matches the mixture's cost on all 48/48 recorded rows, with no planner, no admission, no witness, and no search.**
- The sender's own README concedes this: "Direct byte-equality comparator achieves parity; no speed superiority or production readiness." Credit for stating it. The implication should be faced squarely: **on this 4-method catalog, the mixture's machinery buys generality, not better outcomes.** The planner's value is for arbitrary cards — which this mixture does not exercise. If the catalog stays at 4 fixed recipes, use the direct comparator and delete the planner from this path. If the catalog is meant to grow, say so and test the planner on a growing catalog, because that is the only place it earns its keep.
- The same applies to the headline counts: "272 assertions" in the Basket summary is RECORDED, not re-executed in the portable replay (the README says so). The replay itself performs 48 row comparisons + 14 worker runs + 5 witness mutations. Do not quote 272 as a fresh result.

---

## Part C — POIROT Mixture 01: genuine improvement?

### REPRODUCED: the candidate suite matches the sender exactly
- `test_candidate.py` fresh: **157/157 assertions**, every group matching the sender's stored results exactly (my receipt differs from the shipped `receipt.json` only in the Python version string, 3.12.3 vs 3.13.5; all file hashes identical). `demo.py` PASS, `replay_receipt_checker.py` 13/13 mutations as expected, coordinated fabrication passes (retained deliberately).

### The most important result in Cargo 02 — and it is in the mixture projection
- `recorded_mixture_projection.json`: 10 cases, probe observations on four fields (journal / delivery / seal / claim). Mixture disposition: **9 HOLD, 1 NO_KNOWN_FAULT**. The witness (original *and* repaired) returns **PASS in all 10 cases** — including the 7 cases where the caller claimed the case closed but the mixture found real faults (missing journal, refused ticket, mismatched seal, malformed claim, and more).
- That is the correct and valuable lesson, and the packet retains it honestly: **witness PASS means "the report is consistent with what you told me to expect", not "the case is healthy".** The probe observations are what catch the false closed claims; the witness alone would bless them. This is the strongest evidence in Cargo 02 for keeping the layers separate — and for never letting a witness PASS be read as a health verdict.
- One taxonomy gap: 8 cases claimed closed, only 1 actually clean, so 7 claimed-but-HOLD — but the summary counts `false_closed_claims_with_pass: 1` and `unverified_closed_claims_with_pass: 2`. The packet does not define those two categories, so I cannot reconcile 1+2 with 7. Needs one line of definition.

### The receipt checker: real, but self-referential — PROVED by my own attacks
- What it does well: 13 mutations (forged release, unapproved learning, duplicate job, missing case, swapped worker report, concealed fault, and more) are all caught with the right codes. A **one-sided** edit is caught by the dual-copy binding (cases vs worker receipts): I changed `verified` in only the cases copy → RETURN_BINDING. That binding is genuinely useful against sloppy tampering.
- What it does not do — my own attacks, not the sender's:
  1. **Inflate the counts consistently and it passes.** I set `summary.assertions` to 200 and added 79 dummy check labels: `CONSISTENT_RECORDED_RETURN`. The COUNTS check compares the receipt against itself; it cannot tell 121 real checks from 200 invented ones.
  2. **Fabricate the unobserved fields consistently and it passes.** I changed `verified`, `uncertain`, and `journal_sha` to 999/999/zeros in both copies: `CONSISTENT_RECORDED_RETURN`. The checker never looks at those fields — only the 4 fault fields.
  3. **Fabricate a whole case as healthy, and fix two summary numbers, and it passes.** I rewrote case-05 (missing journal) as fully healthy in both copies and set `mixture_hold: 8`, `mixture_no_known_fault: 2`: `CONSISTENT_RECORDED_RETURN`. The summary counts are part of the same file being checked, so a forger who edits consistently passes every check.
- The sender's own `checker_limitation` admits this: "coordinated fabricated fields can remain self-consistent; original pinned receipt identifies recorded bytes, not truth or completeness." That is correct and I confirmed it with stronger attacks than theirs. The checker is tamper-*evidence* against one-sided edits, not forgery-*proof*. It must never be described as the latter. A single external pin — a hash of the raw receipt held somewhere the forger cannot rewrite — would do more than the 40-line checker plus the final review layered on top of it.

### What remains UNVERIFIED (not false, not reproduced)
- **The mixture probe itself cannot be rerun from this packet.** `probe_source.py` is labelled "for reading, not standalone runnable (dependencies intentionally omitted)": it needs the recovered `journal` module, the DFR verifier, SQLite snapshots, seal/cert material — none shipped. So the 10-case mixture observations, the 121/121 run, and the 9 HOLDs are **RECORDED only**. The structural checker I *can* run only verifies that the recorded projection is internally consistent — which, per my attacks above, a consistent fabrication would also satisfy. The most valuable evidence in Cargo 02 is therefore also the least reproducible. That is the central methodological weakness of this cargo, and it should be fixed before anything else in this line is built on.
- **GENESIS 228/228 and the 10 Fairy handlers** are recorded-only. The README states plainly that "full GENESIS-to-POIROT executable integration never occurred", and the Fairy projections are lists of `ok: true` / `LAB_JOB_COMPLETED` stubs. They add no evidentiary weight and should stop being cited as support. The final-review file's own architectural pass is admirably candid about this (each "engine" is labelled as a substitute, not the original).
- The manifest-parser `./` failure mentioned in the Basket README has no adapter code in this packet (the replay does not parse manifests). Historical/unverifiable here.
- `SENDER_REPLAY.json` itself is honest: it labels its scope "sender fresh extraction, not independent audit", and its stored outputs match my fresh runs exactly (replay stdout identical; test_candidate results identical). That cross-check passed cleanly.

### NEW, minor
- Extra fields are ignored by the witness: a report carrying `approved: true` or `release: 'GREEN'` at the top level still returns PASS if the checked fields are consistent (I verified; a genuinely wrong verdict is still caught as ORACLE). Ignoring extras is the documented original behaviour, but in a system where a PASS might be misread as approval, an unexpected top-level authority claim should at least be noticed, not silently ignored.

---

## Part D — Independent verdicts (technical)

| Artifact | Practical usefulness | Technical correctness (in stated scope) | Clarity of limitations | Verdict |
|---|---|---|---|---|
| POIROT Repair Candidate 01 | Good — a reusable hardened consistency checker | **High** — 157/157 reproduced, plus my own novel malformed/thread/config probes all pass | **High** — wrong-oracle limit stated and tested as an explicit case | **ACCEPT as the new isolated candidate; HOLD for production/integration** — the repair is the real win of Cargo 02 |
| Basket Mixture 01 (admission + worker) | Narrow — real gain against injected shortcuts on a 4-method catalog | **High within its scope** — 48/48 rows reproduced, admission probes all correct | **High, with gaps** — omission-as-accident assumption and receipt non-use undocumented | **KEEP as research; the direct comparator is the better tool for this catalog** — HOLD for production |
| Receipt checker + final review | Partial — catches one-sided tampering; not forgery-proof | **Correct as a consistency checker; misdescribable as more** — my consistent-forgery attacks pass it | **High** — its own limitation is stated and I confirmed it | **KEEP as a tamper-evidence aid; do not treat as verification of truth** |
| Mixture probe observations (10 cases) | **Highest potential in the cargo** — the only layer that caught real faults the witness missed | **Cannot be judged** — not runnable from this packet | Honest about being recorded-only | **HOLD until the probe is runnable by an independent party** |

**Confidence:** High on everything I ran (hashes, all three named commands, admission probes, direct comparator, witness mutations, checker attacks). Withheld on everything recorded-only (mixture probe execution, GENESIS, Fairy handlers, internal 272 assertions, 121/121 run). No shipped file was modified; no deployment or learning promotion is recommended.

---

## Part E — Independent strategic assessment

*You asked me to disagree with your fundamental approach if the evidence points that way. Here is my honest opinion, with the reservations stated.*

### 1. Are you moving in the right direction?
**In hygiene, yes. In capability, not yet.** Your direction of travel since September is genuinely impressive: the failure museum, the HOLD discipline, the same-author admissions, the willingness to retain counterexamples (wrong oracle, coordinated fabrication) instead of deleting them. That is professional evaluation culture, and most teams never build it. But the *capability* direction is sideways: Cargo 02 adds wrappers, checkers, and reviewers around the same two small engines, and every new layer checks the consistency of the layer below it. The stack is getting taller, not deeper. Nothing in Cargo 02 does something in the world that a simpler tool could not already do.

### 2. Are the improvements meaningful, or accumulating unnecessary complexity?
**Both, and the split is clean.** Meaningful: the POIROT repair (malformed → codes, immutable contexts, config validation) and the probe-observation layer (four independent observations with fault accounting — the only thing that caught the 7 false closed claims). Unnecessary complexity: the receipt checker *plus* a final review *plus* two Fairy projections to check a 10-case recorded projection whose raw bytes are not even in the packet; a Dijkstra planner plus an admission layer plus a worker plus a witness to move one of three files and verify it. Count the layers per unit of new truth: the witness repair added ~60 lines and fixed 3 real defects. The receipt-checking apparatus added ~100 lines plus 6 JSON files and fixed nothing about truth — it can only detect a forger who forgets to update the summary. When a new layer's main achievement is checking the previous layer, that is complexity, not progress.

### 3. Does combining mechanisms create genuine additional capabilities?
**Yes, exactly once in this cargo — and it is the pattern to copy.** Planner + pinned catalog + hash-checked start facts + scratch worker *does* create something none of them has alone: an advisory plan that cannot be steered by a forged action, executed only in a scratch directory, with byte-exact output verification. That combination is genuinely more than its parts. But notice what makes it work: the *worker* touches real bytes and the *hash* touches real files. The combinations that do not create capability are the ones that only combine *claims*: witness + receipt checker + final review combine three consistency checks on the same recorded file. Combining checkers does not create a truth oracle. Combining a checker with something that touches reality does. **Invest in combinations where at least one component touches reality.**

### 4. Are you overlooking fundamental weaknesses in architecture or methodology?
**Four, and they are all the same weakness wearing different clothes: trust is moved, never removed.**
- **Same-author everything.** The oracle, the fixtures, the checker, the reviewer, and the final review are all one author. There is no blind held-out set, no second author, no independent QA anywhere in either cargo. Your own READMEs admit this every time — which is why I trust your honesty — but admitting a weakness is not the same as fixing it. One blind experiment by a second author would teach you more than the next fifty same-author assertions.
- **Every verification is self-referential.** The planner is verified against a same-author oracle. The witness is verified against a caller-supplied oracle. The receipt checker is verified against the summary inside the receipt it checks. The final review reviews recorded projections. At no point does anything in the loop touch an independent source of truth — no real cost, real execution, real user, real integration, real external verifier. The loop is airtight and empty.
- **No grounding experiment.** All costs are modelled, all files synthetic, all integrations HOLD, all runs local. That is fine for a lab in month three. But the research keeps adding synthetic layers instead of one grounding step: a single real journal, a single real cost measurement, a single blind fixture set, a single external hash pin held outside the packet.
- **Count inflation as a habit.** 520, 272, 157, 121 — these are assertion counts, not independent cases, and your own documents say so. But they still headline every summary. A reader who skims will believe 157 independent scenarios were tested; 157 checks on one witness, many of them mechanical type variations, were tested. The numbers are not lies. They are a temptation. I would stop headlining them and headline the independent-case counts instead (13 cards, 10 mixture cases, 48 projected rows).

### 5. Which developments have the greatest practical potential?
1. **The probe-observation pattern** (journal / delivery / seal / claim as four independent observations, faults derived from disagreement, disposition from faults). This is the only mechanism in either cargo that *found* something the other layers missed. Make it runnable, blind, and real.
2. **The hardened witness** as a small, reusable, well-tested component. It is genuinely good now: immutable, strict about types, explicit about its limit. Keep it small; resist adding features to it.
3. **Admission by byte-equality** — but only where the catalog is large, caller-supplied, and genuinely untrusted. On a 4-row catalog it is theatre; on a 400-row catalog it would be essential. Test it at a scale where it matters.
4. **The failure museum itself** — the practice of preserving the initial broken fixture, the original KeyErrors, the coordinated-fabrication counterexample. That is not a mechanism, it is a culture, and it is your most valuable asset. Protect it.

### 6. What would I preserve, simplify, abandon, or investigate next?
- **Preserve:** HOLD discipline; the failure museum; honest limitation labels; the witness repair; the probe fault-accounting; the habit of shipping provenance and hashes.
- **Simplify:** For the 4-method Basket catalog, use the direct comparator and drop the planner from that path — I proved parity on all 48 rows. Collapse receipt-checker + final-review into one checker fed by an *external* pin (a hash stored outside the file being checked). Stop headlining assertion counts.
- **Abandon (pause, not delete):** Citing GENESIS 228/228 and Fairy handler stubs as supporting evidence — they are recorded-only and the README admits no integration occurred. Also pause adding new checker layers until one layer touches reality.
- **Investigate next, in this order:**
  1. **One blind experiment.** A second author writes fresh fixtures (including a planted shortcut and a false closed claim) that the first author never sees. Run planner + admission + witness + probe against them. This is the single highest-value next step.
  2. **Make the probe runnable by an outsider.** Ship the journal module, the DFR verifier, and sanitized SQLite fixtures — or a small synthetic journal generator — so the 10-case mixture can be re-executed, not just re-checked. Until then, the mixture is a story, not evidence.
  3. **One grounding step.** A real cost, a real file from a real workflow, or a real external verifier holding the receipt hash. Pick one; it matters more than the next three synthetic layers combined.
  4. **Fix the small things:** worker HOLD instead of tracebacks; document that admission treats omission as accident; define the false/unverified closed-claim taxonomy; make the receipt gate something or drop it from the observations.

### Engineering progress vs architectural ambition — the distinction you asked for
- **Engineering progress (real):** the witness repair; the admission rule blocking 16/16 forged shortcuts; the probe catching 7 false closed claims; the 14-vs-11 count resolved with actual files; the sender replay matching my fresh runs exactly.
- **Architectural ambition (unearned so far):** GENESIS integration, Fairy handlers, "whole-pool" mixtures, final architectural reviews — names for systems whose executable integration never occurred. The ambition is not wrong; it is premature. Architecture should follow one real integration, not precede it.
- **My overall judgement:** you are travelling in the right direction on *method* and the wrong direction if you measure progress by *layers*. The next hundred experiments should be fewer, blinder, and realer: one blind set, one runnable probe, one external pin. If you do that, the careful culture you have built will pay off enormously. If you keep adding checkers that check checkers, you will become very good at proving that your records agree with themselves — and you already are.

**Reservations and uncertainties (stated plainly):** I have only your packets, not your donor trees, journals, or live systems — my judgement about what is "recorded-only" is bounded by what was shipped, and the withheld material may be stronger than the packet shows. I am one evaluator, same as your author is one author; a second independent evaluator might weigh the receipt checker more or less kindly. And I cannot know your constraints — if the donor trees cannot be shared for legitimate reasons, then "make the probe runnable" may need a synthetic-fixture generator rather than the real files, which is a smaller but still real step. None of that changes the core recommendation: the next experiment should be blind, or real, or both — not another layer.

---

*No improvements have been applied to your files, no code was changed in the shipped zips, and no deployment, integration, or learning promotion is recommended. Evaluation only, as agreed. Both candidates remain HOLD for production, integration, and permanent learning — I agree with that disposition.*
