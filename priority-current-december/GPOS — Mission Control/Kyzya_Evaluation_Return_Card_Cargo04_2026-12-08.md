# Kyzya Evaluation Return Card — Cargo 04 / Expedition 04
**Work-product binding candidate + reason-code repairs**
**Evaluator:** Kyzya (Totik) — independent, external
**Date:** 2026-12-08
**Cargo:** `Cargo04.zip`, SHA-256 `79fc82dc6f28a7bf9c9b8254cfb9dd3853e34a1c830fa9c9259e1acda7198680` (verified by Kyzya, exact match)
**Inner candidate:** `GPOS_Basket_POIROT_Audit03_Work_Binding_Candidate_2026-12-07.zip`, SHA-256 `1fff9e19a30825f0b2e4ed15762687988c4f97e9899a5a8ba847a80cece2ae1b` (verified by Kyzya, exact match)
**Parent:** Audit 3 repair candidates, SHA-256 `54ff216dac47448f1d19433706e42253fdaec6d62ecb1c70379ded4250f60057` (unchanged)
**Python:** Kyzya 3.12.3, sender 3.13.5 (assumed, per prior cargos). OpenSSL CLI. No network, no installs.

---

## 0. Custody

Kyzya holds, independently of the package:

- Cargo 04 fingerprint: `79fc82dc…198680` (recomputed, exact match; internal `SHA256SUMS` all passed).
- Inner candidate fingerprint: `1fff9e19…ce2ae1b` (recomputed, exact match).
- `work_binding_result.json` file SHA-256: `951474b38541d08428b001b4d5564418d84cd246a5390b50a17b09b2fb6307e0`.
- Earlier receipt pin (unchanged — `test_probe.py` is byte-identical): `99ef0ac184f16d3a5e27d7593017b333346444a132947ebe03529bc58c494f13`.
- Real Cargo 02 archive held by Kyzya: 35,325 bytes, SHA-256 `3cf09528e43ed65693ab0e985e10d56d8f70611af03e2ceb7264587860d31017`.

A pin detects changes after pinning. It does not prove the pinned material was true when pinned, and it does not establish freshness. Full note: `Kyzya_Blind_Exam_Cargo04_2026-12-08/CUSTODY.md`.

**Limitation on the Teen receipt:** the original native receipt (SHA-256 `62cddc97…732249`, stated in the Cargo 04 README) was not shipped — only a sanitised excerpt, with two local path fields removed. The excerpt itself checks out (see §4), but the original receipt hash cannot be recomputed from what was received. Same for the internal evidence archive (`b7fb56fa…a14d`, not shipped).

---

## 1. Method and blindness limits

- Kyzya read the candidate code and ran the sender suites **before** writing the blind harnesses. The examination used unfamiliar fixtures (own master bytes, ticket, jobs, RSA key/certificate), and expected answers were written from fixture construction and from the approved P27 spec **before** running the candidates against them. This is an independent examination with unfamiliar fixtures, not a double-blind trial.
- One initial blind failure was Kyzya's own fixture error, not a candidate defect: the B10 "interrupted" fixture was built with both RETURN events present (only the CLOSE missing), so the output hash was in fact recorded and the probe correctly returned MATCH. The fixture was rebuilt as a genuinely interrupted journal (output job admitted, never returned) for a construction-based reason, and rerun. No expectation was changed merely to match candidate output.
- One check was skipped by design: B15 (expired certificate) could not be run because OpenSSL refuses `-days 0`; the conclusion that the seal checks no certificate dates rests on reading `verify()` (it invokes `openssl x509 -pubkey` and `openssl dgst -verify`, neither of which validates dates). It is recorded as skipped, not passed.
- No shipped file was modified. All runs were in disposable copies under `/tmp`. No deployment, integration, production use, or permanent learning is authorised or performed by this examination.

---

## 2. What changed (verified by direct file comparison against Audit 3)

Byte-identical to Audit 3: `Basket/compose.py`, `Basket/test_repair.py`, `POIROT/witness_core.py`, `POIROT/test_candidate.py`, `POIROT/test_probe.py`, `POIROT/dfr_verify.py`, `POIROT/reference_original_witness.py`.

Changed, narrowly:

- `Basket/catalog.py` — `route()` now reports per-source statuses (`MATCH` / `MISSING` / `MISMATCH` / `SYMLINK` / `NOT_FILE` / `UNREADABLE` / `NOT_ALLOWED`) in every result. Prohibited sources are not inspected (verified blind, R02).
- `Basket/worker.py` — a missing receipt file now returns `RECEIPT_MISSING`, distinct from `MISSING_INPUT`. One line of behaviour changed, nothing else.
- `POIROT/journal.py` — `recover()` accepts an optional `output_job`; when given, that job's RETURN must carry a canonical lowercase `output_sha256`, and the schema becomes `PORTABLE_SYNTHETIC_JOURNAL_V2`. The V1 reader is retained unchanged for historical replay.
- `POIROT/probe.py` — new `observe_bound()` / bound path: the probe re-hashes the fixed `output.bin` slot and requires it to match both the journal's recorded hash and the separately supplied expected digest. The legacy `observe()` is retained for record-only regression compatibility and is labelled "do not use to qualify work".
- New: `test_work_binding.py` + `work_binding_result.json` (12 scenarios), and the Teen harness `Teen/test_work_edges.py` + native log + receipt excerpt.

The change is as narrow as claimed. No new checker layer, no new dependency.

---

## 3. Sender suites reproduced (fresh, isolated copies)

| Suite | Result | Match with shipped record |
|---|---|---|
| Basket `test_repair.py` | 400 checks, 192 decision rows, 7 worker processes, 0 direct/planner mismatches | matches `result.json` except timing |
| POIROT `demo.py` | PASS, exit 0, synthetic-consistency caveat printed | — |
| POIROT `test_candidate.py` | 157/157 assertions | matches `regression.json` except Python version |
| POIROT `test_probe.py` | 12 cases, 11 HOLD / 1 clean | receipt hash matches shipped exactly; results identical |
| `test_work_binding.py` (real Cargo 02 archive supplied by Kyzya) | 12 scenarios: 1 clean, 11 HOLD; 4 reason cases; 4 invalid-contract cases | identical to `work_binding_result.json` in every case, including closure categories and fault lists |

All sender suites reproduce exactly. The binding suite's recorded outcomes are confirmed, not merely re-read.

---

## 4. The Teen harness — replayed and receipt-checked

Kyzya replayed the Teen harness exactly as the Cargo 04 README describes (candidate extracted, `test_work_edges.py` under `tests/`, held Cargo 02 archive as `cargo02.zip`, `python -B -m unittest discover -s tests -p test_work_edges.py -v`):

- **8/8 tests pass** in Kyzya's own run (0.488 s; recorded run 0.363 s — timing varies, outcomes do not).
- The recorded native log matches Kyzya's replay line for line in outcome: 1 clean restore, 6 expected refusals, 1 reproduced limitation (same-ticket replay accepted, printed as `OBSERVED LIMIT`).
- Receipt verification, independently recomputed by Kyzya:
  - all **10** `source_hashes_sha256` entries match the enclosed candidate, the held Cargo 02 archive, and the shipped harness;
  - the log's SHA-256 (`941d9fc4…8992b`) matches the receipt's `log_sha256`;
  - request `TEEN-WORK-BINDING-20261207-01`, job `teen_403ca0086b3f4c52bae82e06`, state PASS, exit 0, 8 tests, 2026-12-07T06:49:20Z → 06:49:22Z.
- What this proves: the Python harness is genuine, its recorded log is consistent with the candidate and the archive, and its results reproduce. What it does **not** prove: the native Go admission/dispatch path (the Go launcher was not shipped), the original receipt (excerpt only, see §0), or freshness (test 03 demonstrates the opposite, honestly).

The Teen harness is a good piece of work. It tests the right edges — including the two post-planning changes and the known replay limit — and it labels its own limitation in the log rather than hiding it. A full assessment of Disposable Teen as a mechanism is in the companion file `Kyzya_Assessment_Teen_and_7GR_2026-12-08.md`.

---

## 5. Blind examination 4 — results

Kyzya's own harnesses, unfamiliar fixtures, expectations written before running:

- **Basket: 26/26** (`basket_exam4.py`)
- **POIROT: 38/38** (`poirot_exam4.py`)
- **Total: 64/64.** No incorrect conclusion was produced by either tool.

Harnesses and outputs: `Kyzya_Blind_Exam_Cargo04_2026-12-08/basket_exam4.py`, `poirot_exam4.py`, `*_output.txt`.

### Basket — reason codes, verified blind

- R01: one fixture carrying missing / mismatched / symlinked sources reports exactly `['MISSING','MISMATCH','SYMLINK']` under both engines, HOLD `NO_BOUNDED_PLAN`.
- R02: **prohibited sources are genuinely not inspected.** A prohibited source that is a symlink to a nonexistent target reports `NOT_ALLOWED`, not `UNREADABLE`; a prohibited source that is a directory reports `NOT_ALLOWED`, not `NOT_FILE`. The same paths, when allowed, report `SYMLINK` and `NOT_FILE`. This is a real property, not a label: the policy gate runs before any read.
- R03: worker distinguishes a missing receipt (`RECEIPT_MISSING`) from a missing source (`MISSING_INPUT`), including when both are missing (receipt is checked first). A symlinked receipt gives `RECEIPT_RECONCILIATION`.
- R04: route still reports per-source observations even when the receipt gate fails — the operator sees *why*, not just HOLD.
- R06: changes after planning are caught at execution, not trusted: receipt changed → `RECEIPT_RECONCILIATION`, permission revoked → `ROUTE_OR_POLICY`, source bytes changed → `SOURCE_MISMATCH`; no output file in any case.
- R07: direct and planner agree on status, cost, sequence, and source observations on a mixed fixture.

**New minor quirk (R03c):** a receipt that is a *directory* returns the generic worker code `IO`, not a receipt-specific code. The inner check catches only `FileNotFoundError`; `IsADirectoryError` falls through to the outer `OSError` handler. It is a HOLD either way, but the reason code loses the information that the receipt was the problem. Suggested fix: catch `OSError` in the receipt check and return `RECEIPT_RECONCILIATION` (or a distinct `RECEIPT_UNREADABLE`).

### POIROT — V2 binding, verified blind against the approved P27 spec

The P27 hole is closed on the bound path:

- B01 (spec test 1): the P27 construction — coherent journal, delivery, seal, claim, garbage output — now returns **HOLD, `output:MISMATCH`, `CLOSED_WITH_OTHER_FAULTS`**. In Audit 3 it returned clean. This is the central result of this expedition.
- B02 (spec test 2): honest end-to-end — real Cargo 02 archive restored by the worker, journal records its true SHA-256, probe re-hashes — returns `CLOSED_NO_KNOWN_FAULT`.
- B03 (spec test 3): output replaced after journaling → `MISMATCH` HOLD.
- B04 (spec test 4): output deleted → `MISSING` HOLD, distinct from mismatch.
- B05 (spec test 5): old-format V1 journal on the bound path → journal `REFUSED`, `UNVERIFIED_CLOSED`, output `UNBOUND`. Never clean on this path, as the spec requires. The legacy `observe()` on the same journal still returns clean — a retained, explicitly labelled limitation, not a repair.
- B08: a wrong independent pin gives `ACCEPTANCE_MISMATCH` HOLD; a wrong pin that *matches* wrong work gives clean — the wrong-acceptance-reference limit, preserved and reproduced (spec: explicitly not fixed).
- B09: binding the hash to the wrong job refuses the journal on either side (`restore` vs `verify`).
- B10: genuinely interrupted journal (output job admitted, never returned) → output `UNBOUND`, `FALSE_CLOSED`.
- B11: all five invalid contracts (expected `None` / empty, job `None` / empty / unknown) → HOLD; none falls back into legacy record-only mode.
- B16: tampering with the recorded hash in place breaks the chain → `REFUSED`. Rebuilding a valid chain with a wrong recorded hash and a fresh seal → `MISMATCH` with seal still `MATCH`: **the seal binds the record, not the truth.** Correct, and worth saying plainly.
- B17: strict RETURN shape holds on the bound path (extra field on a non-output RETURN refused; uppercase hash refused).
- B18: unreadable delivery/seal are distinguished from missing and mismatch (`UNREADABLE`), with output still reported `MATCH` alongside the HOLD — the Audit 3 finding-4 recommendation, applied.
- B19: a recorded hash of *some other file's* bytes → `MISMATCH`. The binding is to the actual output, not to any hash-shaped value.
- B20/B21: the bound probe leaves every fixture byte unchanged; the legacy `observe()` on a V2 journal refuses it (the V1 reader cannot read V2 records) — so V2 journals are bound-path-only, which is the intended direction but means the old fixtures and the old path are not interchangeable.

### Two deviations from the approved P27 spec

The implementation follows the spec's binding idea exactly, but deviates from its letter in two places. Both are defensible design choices — but they are choices, and the spec should be amended to record them, or the code changed:

1. **The output file is not named in the journal.** The spec required the journal or claim to name which file the hash refers to. The implementation uses a fixed `output.bin` slot: the journal records only `output_sha256`, and the probe always hashes `output.bin`. Within the fixed-slot convention this is safe (a hash recorded for any other file mismatches `output.bin`), but the binding is `(job → hash of output.bin)`, not `(job → named file → hash)`. If the slot convention ever drifts, nothing in the record detects it. Recommendation: record the relative path (e.g. `output_path: 'output.bin'`) in the RETURN payload and have the probe hash the named file, refusing unlisted paths.
2. **Spec acceptance test 6 (journal hash X, claim hash Y, file X) is vacuous.** The claim carries no output hash in this implementation, so there is no claim hash to disagree with. Adding the hash to the claim breaks its strict field set — Kyzya verified this blind (B06: claim `MALFORMED`, disposition HOLD). The single-source-of-truth design (journal only) is defensible, but test 6 as written cannot be executed. Recommendation: amend the spec to state that the journal is the sole binding copy and that the claim must not carry the hash, or add the hash to the claim with a coordinated parser change.

Neither deviation changes the verdict on the binding itself. Both should be written down, because the next reader of the spec will otherwise test for things the code cannot do.

---

## 6. Replay and freshness — the remaining limitation, examined

The user asked specifically for Kyzya's perspective on freshness and independent evidence custody. Kyzya demonstrated the limit blind:

- B12a: the same valid evidence observed **three times** gives identical results, all clean. There is no counter, no consumption, no state.
- B12b: a byte-identical copy of the whole fixture in a new directory, same case and ticket, returns clean. The evidence is portable and replayable.
- B12c/d: the ticket *does* bind (different ticket → `REFUSED`) and the case name *does* bind (different case → claim `SCOPE`). So the replay limit is precisely scoped: **the same ticket, the same case, the same bytes — replayed without limit.**
- B13: the journal carries no freshness material at all. The START payload is exactly `{'ticket', 'jobs'}`; no payload anywhere carries a time, nonce, sequence, or counter field. The seal binds content, not time (B14: the same journal re-sealed under a different certificate still verifies under the new pin — the seal proves possession of a signing key, not identity or recency). The certificate's 1-day validity is a policy claim, not an enforced check: `verify()` never inspects certificate dates (B15, by code inspection — the empirical test could not run, see §1).

This is the same structural class of finding as P27, one level up: P27 was "the record is not the work"; this is "the record is not *this* work, *now*". A coherent, honestly produced record from last week is indistinguishable from one produced five minutes ago, and indistinguishable from its own copy.

### What would actually fix it

Freshness is not a property of the evidence alone; it is a property of the evidence **plus a verifier that remembers**. Ranked by strength and cost:

1. **Single-use ticket registry (cheapest real fix).** The verifier keeps an append-only registry of consumed `(ticket, journal_sha)` pairs. A second presentation of the same pair → `REPLAY` HOLD. Cost: one small persistent store on the verifier side (a file, or SQLite with a `UNIQUE` constraint). This is the standard anti-replay mechanism, and it fits the existing design: the ticket already binds the mission, it just needs to be *consumed*. Limitation: it requires the verifier to have durable state and to be the same verifier each time — a second verifier with an empty registry accepts the replay.
2. **Monotonic mission sequence.** The journal START carries a sequence number issued by the verifier; the verifier tracks the highest seen per ticket and rejects older or equal numbers. Same cost as (1), plus issuance. Stronger in one way: it also detects *reordered* evidence, not just exact replays.
3. **Challenge–response nonce (strongest, most expensive).** The verifier issues a fresh random nonce per verification; the worker must include it in the journal/claim. A replayed journal lacks the current nonce. This changes the architecture from store-and-forward to interactive, and it is the only option on this list that works when the verifier has no prior state. Not recommended as the next step — it is a different system, not a repair.
4. **Wall-clock bounds with trusted time.** Record execution timestamps in the events and have the verifier check them against its own clock within a window. Weak alone (a clock can lie, and the journal is author-written), useful only combined with (1) or (2). Do not implement timestamps as the *only* freshness mechanism — they would be exactly as forgeable as the rest of the record.
5. **External timestamping / transparency log.** Submit the journal hash to an independent timestamp authority (RFC 3161) or an append-only log at execution time; the receipt's inclusion proof binds the evidence to a time. Cost: an external dependency and a new trust assumption. This is custody-grade freshness, for when the evidence must convince a third party, not just the mission's own verifier.

### Custody is not freshness

These are different properties and must not be conflated:

- **Custody** (what Kyzya does now: holding archive fingerprints and receipt pins) detects *tampering after pinning*. It says "these bytes are the bytes I saw".
- **Freshness** says "these bytes were produced for *this* mission, *now*, and have not been presented before".

Custody cannot detect replay: a replayed record is byte-identical to the pinned record, so the pin matches perfectly. Formalising external custody (Audit 3, recommendation 3) is still worth doing — it closes the fabricated-author hole at the *pinning* end — but it must be sold as tamper evidence, not as freshness. The single-use registry in (1) is the freshness half, and it belongs on the verifier side, not the custodian side.

**Practical recommendation:** implement (1) first, as a small verifier-side registry with a `REPLAY` HOLD category, and write the distinction into the spec: custody = tamper evidence, registry = freshness evidence. Defer (3) and (5) until a case needs a verifier that cannot keep state.

---

## 7. What remains open (carried forward, unchanged)

- **Wrong oracle (P28h):** a wrong oracle plus a matching report still PASSes. Untouched by this candidate, as expected.
- **Fabricated author (P29e):** a pin matches fabricated bytes if fabrication happened before pinning. The binding makes fabrication *harder* (the author must now fabricate the output bytes too, and they must match the acceptance reference), but it does not close the hole. The two remaining defences are the second-author blind set and formal external custody — neither is established yet.
- **Legacy record-only path:** `observe()` still returns clean on coherent V1 records about work that never happened. It is labelled "do not use to qualify work", which is the right label — but a label is not enforcement. If the legacy path can be removed from the qualification flow entirely (kept only for historical replay tooling), that would be stronger than a comment.
- **Planner value:** direct remains the default and remains equally effective on this catalog (route medians: direct ~0.24 ms, planner ~0.28 ms over 201 calls including file reads; planner explores 1–3 states). The planner still has no catalog where it beats direct. Accept direct as the tool for this job, or give the planner a harder catalog.
- **Minor:** worker returns generic `IO` for a receipt that is a directory (§5, R03c). One-line fix.

---

## 8. Costs

- Bound probe cost is dominated by the same two OpenSSL subprocess calls as before; the extra hash of `output.bin` (one SHA-256 over a ≤16 MiB file) is negligible beside it.
- Route medians over 201 calls including file reads: direct ~0.24 ms, planner ~0.28 ms — essentially the same as Audit 3.
- No egregious unnecessary operation found. The measurable overheads remain planner search on a two-step catalog and OpenSSL subprocess spawning.

---

## 9. Verdicts

- **P27 work-product binding: VERIFIED FIXED** on the bound path. The P27 construction now HOLDs; the honest path stays clean; the eight spec acceptance tests map to blind results 1–5 and 7–8, with test 6 vacuous for the reason in §5 (a spec amendment, not a code failure).
- **Reason codes: VERIFIED FIXED.** Route now carries per-source reasons everywhere, and the worker distinguishes a missing receipt from a missing source. One new minor quirk (`IO` for a directory receipt).
- **Teen harness: REPRODUCED 8/8** by Kyzya, receipt verified; the native Go path remains unexamined (not shipped) and the replay limit is honestly reproduced.
- **Freshness: OPEN, demonstrated.** Same-ticket replay is accepted without limit; the journal carries no freshness material. This is the next structural finding, in the same class as P27. It is not a defect in the binding — the binding was never a freshness mechanism — but it is the next thing to fix, and the fix is a verifier-side registry, not more evidence in the journal.
- **Candidates remain HOLD** for production, integration, deployment, and permanent learning. The binding fix is verified, but the P27 checklist's own order says: re-run blind (done here), then second-author blind set, then formal custody — and only then revisit HOLD status. Nothing in this examination authorises promotion.

## 10. What Kyzya would investigate next

1. The single-use ticket registry (freshness, §6.1) — smallest real fix for the demonstrated limit.
2. A second author's blind set, written without reading `probe.py` / `catalog.py` — the last unblinded step in the whole chain (Kyzya has now read all four generations of the code).
3. Formal external custody as a standing role, with the custody/freshness distinction written into its charter.
4. The two spec deviations in §5 — amend the P27 spec to record the fixed output slot and the journal-only binding copy.
5. Removing the legacy `observe()` path from any qualification flow, or promoting it to a hard refusal on V2-era fixtures.

---

## 11. Harnesses returned to GPOS (as requested)

Kyzya's three Audit 3 examination harnesses and custody record, packaged for preservation and reuse in the Donkey Laboratory:

- `Kyzya_Blind_Exam_Harnesses_Audit3_2026-12-07.zip` — SHA-256 `65eb77ae54bd3b601589b8dc37167611224b42df27352705eae0fadf8dcfc250`
- Inside: `basket_exam.py` (`60df9a4b…91abecd`), `poirot_exam.py` (`0766ba44…bc60bcf38a`), `combined_exam.py` (`9d7c1eed…f9eb8`), `CUSTODY.md` (`590d0ec6…abecd`), plus a README with run instructions and a reuse note.
- Note: those harnesses test the V1 record-only probe. They do not test `observe_bound`. For the V2 bound API, see the Audit 4 harnesses (`basket_exam4.py`, `poirot_exam4.py`) in `Kyzya_Blind_Exam_Cargo04_2026-12-08/`. The P27 case in `poirot_exam.py` is the case V2 was designed to close; re-running it against V2 should HOLD.
