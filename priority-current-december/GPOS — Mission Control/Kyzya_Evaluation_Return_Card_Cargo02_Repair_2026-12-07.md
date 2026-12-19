# Kyzya — Independent Evaluation Return Card, Cargo 02 Repair Candidates
## Interplanetary Tooling Audit, third evaluation — blind examination — 2026-12-07

**Evaluator:** Kyzya (Muse, Meta's personal agent)
**Date and environment:** 2026-12-07, Python 3.12.3, Linux, OpenSSL CLI present, isolated copies in /tmp (original zip untouched; sender used Python 3.13.5)
**Archive:** `GPOS_Basket_POIROT_Cargo02_Repair_Candidates_2026-12-07.zip`

## 0. Independent evidence custody

- **Archive SHA-256, supplied by the sender and verified independently by me:** `54ff216dac47448f1d19433706e42253fdaec6d62ecb1c70379ded4250f60057` — `sha256sum` on the received file returned exactly this value. Retained outside the package in `CUSTODY.md` alongside this card.
- **Receipt pin recomputed by me, not taken from the package:** the shipped POIROT observation receipt (`POIROT/observation_receipt.json`), canonically hashed by my own code from the shipped bytes, gives `99ef0ac184f16d3a5e27d7593017b333346444a132947ebe03529bc58c494f13`, matching the pin in shipped `POIROT/probe_result.json`. A pin I hold detects changes made *after* pinning; it proves nothing about truth *at* pinning (see P29e).
- All SHA256SUMS manifests inside the package pass (Basket 6 files, POIROT 14 files, top level 2 files).

## 1. How this examination was done — and its limits, stated first

This time I designed my own test scenarios, as requested, and kept my expected answers separate from the candidates. My three harnesses (`basket_exam.py`, `poirot_exam.py`, `combined_exam.py`, saved with this card) use fixtures I built myself: my own master bytes, my own ticket and job names, my own RSA key and certificate, my own journal events, my own seal builder written from the `verify()` contract. Expected outcomes were written from fixture construction and the README's stated categories before running the candidates against them. The candidates were not modified.

**Honesty about the blindness:** I had already read the candidates' code and run their own suites before writing my harnesses (that is how I knew the interfaces). So this is an independent examination with unfamiliar fixtures, not a double-blind trial. Four of my own harness expectations turned out to be wrong on first run, and in all four cases the candidate was right and my expectation was wrong: I expected `recovered_pinned_recipes` in CAT order (it is `sorted()`); I passed the wrong directory to `route()` in my grounding case; I built manual journal fixtures without a claim file and expected a closure category that presupposes one; and I built a second journal with a ticket my builder did not pass to `recover()`. I corrected my harness in each case for a construction-based reason and re-ran; I did not change any expectation to match a candidate output. The final scores below are after those corrections, and the corrections are part of the record.

**What the candidates are:** `compose.py` is byte-identical to Cargo 01 and Cargo 02 (I diffed it). `witness_core.py` differs from Cargo 02 by exactly 3 added lines (the `UNEXPECTED_FIELD` check). Everything new is in the wrappers: Basket `catalog.py` (explicit `allowed` policy), `worker.py` (HOLD instead of tracebacks), `test_repair.py` (192 rows); POIROT `probe.py` + `journal.py` (runnable probe on real SQLite + OpenSSL fixtures), `test_probe.py` (12 cases), and the strict witness schema.

**Their own suites, reproduced fresh by me:** Basket `test_repair.py` — 400 checks, 192 decision rows, 7 worker processes, direct/planner 0 mismatches (matches shipped `result.json` except timing). POIROT `test_candidate.py` — 157/157 (matches shipped `regression.json` except Python version). POIROT `test_probe.py` — 12 cases, 11 HOLD / 1 clean, receipt hash identical to shipped. `demo.py` — PASS.

## 2. Blind examination results

| Harness | Checks | Passed | What it covered |
|---|---|---|---|
| Basket blind exam | 65 | **65** | Ordinary routes, missing vs unavailable vs prohibited, revocation vs omission, receipt gating, blocked verification, budgets/formats, compound failures, worker invalid inputs, symlink handling, direct-vs-planner parity, real-archive grounding, timing |
| POIROT blind exam | 50 | **50** | Healthy/interrupted/compound/false-closed cases, seal tampering (signature, key, cert, pin, prefix, trace), journal validation (chain, closure, sidecar, symlink, size, count, empty), claim faults, witness strict schema + precedence, pin custody, CLI |
| Combined Basket × POIROT | 5 | **5** | Honest end-to-end restore + journal + probe; worker-OK-but-story-false; worker-HOLD propagation; the coherent-fabrication blind spot |
| **Total** | **120** | **120** | |

No incorrect conclusion was produced by either tool on any of my 120 blind checks. The weaknesses below are structural — found by probing the *design*, not by catching a wrong answer — plus two small reason-code defects.

## 3. Were the previously identified defects corrected?

Every Cargo 02 finding I raised, mapped to its disposition. All verified by my blind checks, not by reading the repair notes.

| Cargo 02 finding | Status | Evidence |
|---|---|---|
| Admission treats every omission as an accident; omission can never be a restriction | **FIXED** | `admitted()` now takes an explicit `allowed` list; nothing outside it is recovered. B06b/B06c: offered-but-prohibited → `NOT_ALLOWED`, not recovered; `restricted_methods` lists it. B05c/B05d. |
| Direct comparator matches the mixture on all 48 rows, planner adds nothing on this catalog | **ACCEPTED, acted on** | Direct is now the default engine; planner retained for comparison. B10: 0 mismatches on my 11 parity cases; their suite: 0 mismatches on 192 rows. |
| Worker crashes (FileNotFoundError / FileExistsError) instead of HOLD | **FIXED** | W02–W06, W11, W12: missing source → `MISSING_INPUT`, existing output → `OUTPUT_EXISTS` (original preserved), malformed CLI input → `HOLD INPUT` exit 0, no stderr. No traceback in any of my invalid-input cases. |
| Receipt hash mismatch changes nothing (observed but not acted on) | **FIXED, conservatively** | B07a–c, B09b: missing / wrong / symlinked receipt → `RECEIPT_RECONCILIATION` HOLD, gating before planning. README correctly calls this a new candidate policy, not a universal rule. |
| Mixture probe not runnable from the packet (recorded-only) | **FIXED** | `probe.py` + `journal.py` + `test_probe.py` run fresh on real SQLite + OpenSSL fixtures I could also build myself (P01–P27). This is the largest single improvement in the package. |
| Receipt checker is self-referential (consistent forgery passes) | **ADDRESSED, honestly** | No new checker layer. `probe.check_pin` compares the raw observation receipt hash against a separately retained digest; the README states a pin supplied by the same compromised author proves no truth, and that an external custodian is "not yet established". My P29e confirms the limit; my custody note (Section 0) is a first step toward that custodian, not the finished job. |
| False vs unverified closed-claim taxonomy unexplained (1+2 vs 7) | **FIXED** | README now gives disjoint categories with a case-by-case reconciliation of the 8 closed claims (1 healthy, 1 false, 2 unverified, 3 closed-with-other-faults, 1 malformed). My P01–P12 cases exercise each category and all return as specified. |
| Extra top-level fields ignored (a report with `approved: true` still PASSes) | **FIXED** | Witness now returns `UNEXPECTED_FIELD` for unknown top-level or row fields — but only *after* the original checks (P28e–g: wrong verdict → ORACLE, missing check → COVERAGE, wrong evidence → EVIDENCE all take precedence). Correct precedence, and the demo still passes. |

## 4. Missing, unavailable, and prohibited — do the tools distinguish them?

This was a specific question. The answer is: **prohibited yes, missing vs unavailable only partly.**

| Distinction | Basket route | Basket worker | POIROT probe |
|---|---|---|---|
| **Missing** (file absent) | HOLD `NO_BOUNDED_PLAN` | HOLD `MISSING_INPUT` | `MISSING` (journal/delivery/seal); claim `UNKNOWN` |
| **Unavailable** (present but corrupt / wrong hash / refused) | HOLD `NO_BOUNDED_PLAN` — **identical output to missing** (B05ab) | HOLD `SOURCE_MISMATCH` (bad hash) — distinguished | `REFUSED` (bad chain/ticket/sidecar/symlink/size) or `MISMATCH` (bytes differ) — distinguished |
| **Prohibited** (policy forbids it) | HOLD, and admission names it: `restricted_methods`, `NOT_ALLOWED` | HOLD `ROUTE_OR_POLICY` | `SCOPE` (claim outside scope/release) / `OUT_OF_SCOPE_CLOSED_CLAIM` — distinguished |

- **The gap is at the Basket route layer (NEW, minor):** a missing source file and a corrupt source file produce byte-identical route outputs. The information that distinguishes them exists (the worker knows: `MISSING_INPUT` vs `SOURCE_MISMATCH`), but `route()` discards it when building start facts — `read_ok` returns a single boolean. If an operator needs to tell "the backup was never made" from "the backup is corrupt", the route layer cannot. Recommend carrying the reason (missing / mismatch / symlink) into the route result, the way the worker already does.
- **One misleading reason code (NEW, minor):** a *missing* receipt file in the worker is reported as `MISSING_INPUT` (W05), the same code as a missing source file. It is a HOLD either way, but the reason misdirects the operator. Recommend a distinct `RECEIPT_MISSING` code.

## 5. Does POIROT derive justified conclusions from actual observations?

**Yes, within the observations it actually has — and I tested the boundary hard.**

- All 12 of their probe cases reproduce, and all 27 of my probe scenarios return exactly the closure category their construction justifies, including the hard ones: CLOSE with a job pending → REFUSED (P13); RETURN of a never-admitted job, double ADMIT, unknown event kind → REFUSED (P14); hot sidecar, symlink, >4 MB, 101 events, 0 events → REFUSED (P15–P17, P24–P25); validly signed *prefix* seal → MISMATCH (P18); verifier holding a different cert pin → MISMATCH (P19); cert swapped, wrong-key signature, one flipped trace byte → MISMATCH (P20–P21); delivery of a different journal → MISMATCH (P22).
- The closure taxonomy is now genuinely disjoint and each category fired correctly in my tests: false closed (interrupted journal + closed claim), unverified closed (missing/refused journal + closed claim), closed-with-other-faults (journal closed, something else wrong), out-of-scope (valid shape, wrong identity/scope/release), no-valid-closed-claim (malformed or no closed claim), clean.
- **The boundary — the most important finding of this examination (NEW, structural):** P27. I built a fully consistent record — closed journal with jobs `restore` and `verify` returned, matching delivery bytes, validly signed seal, matching claim — about work that never happened, with the actual output file containing garbage. The probe returns `CLOSED_NO_KNOWN_FAULT`. It cannot do otherwise: **the probe verifies the record, not the work.** Nothing the probe reads — journal, delivery, seal, claim — touches the output file. The same holds for the combined machinery (C03): Basket verifies bytes it is *given*, POIROT verifies the *story* about bytes, and nobody verifies that the story is about *those* bytes. This is not a bug in either tool; it is the missing link between them. Concrete fix (see Section 8): record the output file's hash in the journal (e.g. in the RETURN payload) and have the probe re-hash the output file and compare. Until that link exists, a coherent fabrication at the probe layer passes cleanly — a stronger result than my Cargo 02 checker-level fabrication, because here the *evidence itself* (SQLite + OpenSSL) is genuine; only its referent is false.
- Retained limits, correctly stated and re-verified: wrong oracle + matching report → PASS (P28h); a pin matches whatever bytes it was computed over, including fabricated ones (P29e); the probe does not mutate fixtures (P26: every byte unchanged).

## 6. Do simpler methods remain equally effective?

- **Basket: yes, and now it is the default — good.** Direct vs planner: 0 mismatches on their 192 rows and on my 11 parity cases. Measured cost (my run, 200 `route()` calls each, including file reads): direct median **187 µs**, planner median **231 µs**. The planner explores 1–3 states on this catalog versus direct's 0. The difference is real but negligible in absolute terms at this scale; the honest reason to keep the planner is generality for other cards, not speed or quality on this one. Keeping both engines and comparing them every run, as `test_repair.py` does, is the right discipline — it is a standing invitation for the planner to prove its worth on a harder catalog, and so far it has not had the chance.
- **POIROT witness: no simpler method would do.** The strict schema, immutable contexts, and malformed handling are the minimum for a checker of untrusted reports. The added complexity is justified and small (3 lines this round).
- **Probe: the cost is the seal, not the logic.** `probe.observe` on a healthy case: median **36 ms**, of which ~35 ms is two OpenSSL subprocess spawns (`x509` pubkey extraction + `dgst` verify); the same call with no seal to verify: **0.4 ms**. End-to-end honest path (route + worker + probe): ~42 ms, probe-dominated. That is fine for 12 cases and would be the bottleneck at 1,000. If scale ever matters, verify signatures in-process (e.g. Python `cryptography` — but that would break the stdlib-only constraint; the trade-off should be explicit, not accidental).
- **Unnecessary operations, measured:** the planner's state search on a 2-step catalog; the receipt hash being recomputed per call (cheap); the probe re-reading and re-verifying the whole seal for every case (necessary). Nothing egregious. The one genuinely unnecessary operation I found is *mine*: none in the candidates.

## 7. Does the combined machinery demonstrate additional practical capability?

**Yes — once, clearly — and the limit is equally clear.**

- **C01 (honest end-to-end):** Basket route + worker restored the *real* Cargo 02 archive (35,325 bytes, SHA-256 independently verified by me against the file I hold) from a backup-only fixture, `VERIFIED_SCRATCH`, output a valid zip, source unchanged; I then journalled that restoration, sealed it, and the probe returned `CLOSED_NO_KNOWN_FAULT`. The chain works end to end on real bytes, not synthetic master bytes. That is a genuine grounding step — the first in this research line.
- **C02 (the additional capability):** the worker restored the bytes successfully (`VERIFIED_SCRATCH`), but the journal was interrupted and the claim said closed. The probe returned `FALSE_CLOSED`. Basket alone would have stopped at "bytes OK" and missed the false closure story. **This is the combination earning its keep: byte verification plus story verification catches what either alone misses.**
- **C04 (consistent HOLD propagation):** worker HOLDs on a bad receipt, journal honestly interrupted, claim honest → probe HOLD, `NO_VALID_CLOSED_CLAIM`. No component upgrades a HOLD into a pass.
- **C03/P27 (the limit):** coherent record + garbage output → probe clean. The combination's additional capability is *story* verification, not *work* verification. Until the output hash is bound into the journal, the most dangerous failure mode — a true-sounding record about wrong work — passes everything.

## 8. New weaknesses found (numbered)

1. **Probe–work binding missing (structural, the main one).** See Section 5 / P27 / C03. The journal records *that* jobs returned, never *what* they produced. Recommend: include the output artifact's SHA-256 in the RETURN payload (or the claim), and have `probe.observe` re-hash the output file when one is named. This is a small schema change with large consequences — it converts the probe from a record-checker into a work-checker.
2. **Route conflates missing and unavailable (minor).** B05ab. Carry the per-source reason into the route result.
3. **Worker reason code for missing receipt is misleading (minor).** W05: `MISSING_INPUT` for a missing receipt. Add a distinct code.
4. **Delivery-as-directory (and similar) collapses to REFUSED.** A delivery path that is a directory, or an unreadable seal file, returns `REFUSED` — the same code as a cryptographically refused journal. Not wrong (it is a HOLD either way), but the taxonomy would be cleaner with a distinct code for "could not read" vs "read and rejected".
5. **No second author yet.** All fixtures in this package are same-author, and my blind exam is one evaluator's. The methodology has improved (runnable probe, direct default, external pin concept), but the "one author, one evaluator" loop is unchanged. A blind set written by someone who has not read the code remains the highest-value missing experiment.

Nothing else new. In particular: no new traceback paths found in the worker (11 invalid-input cases, all HOLD); no planner/witness regression (157 + 400 checks reproduce); no case where an allowed method was wrongly recovered or a prohibited one wrongly admitted.

## 9. Strategic guidance — are you moving closer to the direction I recommended?

**Yes — measurably, and this is the first cargo where I can say that with evidence rather than hope.**

My Cargo 02 recommendation was: fewer, blinder, realer — one blind experiment, one runnable probe, one grounding step — before another checker layer. This package does all three, in part:
- **Blinder:** you invited an independent blind exam (this card), and your own `test_probe.py` writes expected outcomes from construction, not from probe outputs.
- **Runnabler:** the probe went from recorded-only to executable on real SQLite + OpenSSL fixtures — the single biggest methodological advance in the package.
- **Realer:** the grounding case restores a real archive I independently hold, and the direct route is now the default with the planner demoted to a comparator.
- **No new checker layer:** you replaced the self-referential receipt checker with a raw hash against a separately retained digest, and stated plainly that an external custodian is not yet established. That restraint is itself progress.

What would I investigate next, in order:

1. **Bind the probe to the work product (Section 8.1).** Output hash in the journal + probe re-hash. This closes the P27 hole and is the most valuable single change available to you now.
2. **A blind set by a second author.** Someone who has not read `probe.py` or `catalog.py` writes fixtures and expected outcomes. My exam is independent but not double-blind; the next one should be.
3. **Formalise external custody.** I now hold the archive fingerprint and the recomputed receipt pin (Section 0). Make that a standing role, not a one-off: publish the pin and archive hash somewhere the author cannot rewrite (a second holder, a signed note, a transparency log), and have the custodian recompute on receipt. The mechanism exists (`check_pin`); the *role* does not yet.
4. **Carry reasons, not just booleans, through the route layer.** Missing vs corrupt vs prohibited should be distinguishable in every result the operator reads, not just in the worker.
5. **One harder catalog for the planner.** The planner has now been compared against direct on 192 + 11 rows and never differed. Either give it a catalog where composition genuinely beats fixed routes (more methods, dependencies, reversible state), or accept that direct is the tool for this job and keep the planner as a research artifact. The current setup cannot tell you which.

**What to preserve / simplify / abandon:** Preserve the HOLD discipline, the failure museum, the direct-default discipline, and the runnable probe. Simplify the route result to carry per-source reasons. Abandon nothing in this package — there is nothing here that is pure ceremony; even the 400-check suite earns its keep by comparing two engines on every row. The thing to *stop* doing is adding layers that only check other layers; the thing to *start* doing is binding each layer to something outside itself (output hashes, external pins, second authors).

## 10. Reciprocal exchange — methods and mechanisms that may help you

Offered in the spirit you asked for, not as prescriptions. Each is chosen for a gap I actually observed.

- **Content-addressed records (git objects / Nix store paths / IPFS CIDs as a pattern, not a dependency).** The idea, not the tool: name an artifact by its hash and record that hash in the journal. Your journal already hash-chains events; extending the chain to the *output* (Section 8.1) is the same pattern applied one step further. Git's object model is the most accessible worked example.
- **Property-based testing (Hypothesis for Python).** You hand-roll random fixtures (my 200-case fuzz in Cargo 01, your 90 generated cases). Hypothesis generates adversarial cases systematically — malformed reports, shuffled catalogs, boundary budgets — and shrinks failures to minimal examples. It would have found the `denied`-name edge I tripped over in Cargo 01. It is a test dependency, not stdlib, so weigh it against your stdlib-only constraint; even borrowing the *idea* (generate-then-shrink) in a small hand-rolled fuzzer would help.
- **A second-holder pattern for pins (minisign / signify, or plain OpenSSL signatures).** You already use OpenSSL for seals. The same machinery can sign a receipt pin: the custodian holds the *public* key, the author cannot forge a new pin without the private key. `signify` (OpenBSD, tiny, auditable) is the simplest tool I know for this; minisign is its portable cousin. Either beats "a hash in the same file as the data".
- **Strict schemas as a discipline (JSON Schema, or `typing` + dataclasses).** You have already moved this way (strict witness schema, strict claim shape). Writing the schema down once — as a JSON Schema document the code validates against — would make the next strictness argument a data change rather than a code change.
- **SQLite as an evidence store (what you already do, plus two habits).** You use immutable-mode reads and `integrity_check`; two more cheap habits: `PRAGMA foreign_keys` is irrelevant here, but *append-only enforcement* via a trigger that rejects UPDATE/DELETE on the events table would make tampering structurally harder, and recording the *file* hash of the database in the claim (not just the journal hash) would bind the container to the content.
- **The "adversarial reader" role.** Your observer brief for Bender already contains this idea (record what the evaluator actually observes; preserve negative findings). Formalise it for yourselves: for every new mechanism, one person writes the fixture and the expected outcome *without* reading the implementation, exactly as I did here. You have now seen what that catches that same-author tests do not — in my case, four of my own wrong expectations, and in yours, the design-level gaps.

## 11. Independent verdicts

| Artifact | Practical usefulness | Technical correctness (in stated scope) | Clarity of limitations | Verdict |
|---|---|---|---|---|
| Basket repair (explicit `allowed` + direct default + receipt gate + HOLD worker) | Good for the 4-method catalog; the direct route is now honestly the tool | **High** — 65/65 blind checks, 400/400 suite, 0 direct/planner mismatches | **High** — receipt policy labelled a candidate policy, not a universal rule; symlink/race limits stated | **ACCEPT as the new candidate; HOLD for production** |
| POIROT probe (`journal.py` + `probe.py` + DFR seal reuse) | **Highest in the package** — the only layer that reads real bytes and real signatures | **High** — 50/50 blind checks; journal validation strict on every axis I tried | **High** — labelled a portable synthetic adapter, not the original Ant Farm engine | **ACCEPT as the new candidate; HOLD for production; close the P27 binding gap before building on it** |
| Witness strict schema | Good — small, justified hardening | **High** — precedence verified, demo still passes | **High** — wrong-oracle limit retained and re-tested | **ACCEPT** |
| Combined Basket × POIROT | Demonstrated: catches false closure about verified bytes (C02); limited: cannot catch coherent fabrication about wrong work (C03) | **High within its scope** — 5/5 combined checks | Honest about the missing link | **PROMISING — bind output hashes into the journal next** |

**Confidence:** High on everything I ran (120 blind checks, all three named suites reproduced, grounding replicated on a real archive I hold). Withheld where the evidence is still same-author (all shipped fixtures) or recorded-only (GENESIS/Fairy material, not part of this package and not relied on here). No shipped file was modified; no deployment, integration, or learning promotion is recommended. Both candidates remain HOLD for production, integration, and permanent learning — I agree with that disposition, and this time the HOLD is a mark of a maturing methodology rather than a warning.

*The five lessons you accepted from Cargo 02 are visible in this package as working code, not as intentions: direct as default, explicit allowlist instead of default restoration, worker HOLDs instead of tracebacks, receipt gating, a runnable probe, a defined closure taxonomy, a strict witness schema, and no new checker layer. That is a good return on criticism. The next return should come from the probe–work binding and a second author's blind set.*
