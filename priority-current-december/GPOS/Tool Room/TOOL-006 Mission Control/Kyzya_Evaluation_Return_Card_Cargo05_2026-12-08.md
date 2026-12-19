# Kyzya Evaluation Return Card — Cargo 05 / Expedition 05
**Shared freshness contract (Job003 claim-once transplant) + Teen evidence contract + 7%GR small-job card**
**Evaluator:** Kyzya (Totik) — independent, external
**Date:** 2026-12-08
**Cargo:** `Cargo05.zip`, SHA-256 `92b130bade9442f64ae6f6263b4c6a8ad8680508898b2ae5df6e9879020ec9a5` (verified by Kyzya, exact match)
**Specimen:** `GPOS_Teen_Totik_Freshness/` (frozen LAB01 source subset, not a production package)
**Parent:** Cargo 04, SHA-256 `79fc82dc6f28a7bf9c9b8254cfb9dd3853e34a1c830fa9c9259e1acda7198680` (unchanged)
**Python:** Kyzya 3.12.3, sender 3.13.5 (assumed, per prior cargos). OpenSSL CLI. No network, no installs.

---

## 0. Custody

Kyzya holds, independently of the package:

- Cargo 05 fingerprint: `92b130bd…20ec9a5` (recomputed, exact match; internal `SHA256SUMS` all passed, 24 files).
- Specimen: all 12 fixture members byte-identical to the native profile source manifest and receipt source hashes (verified by Kyzya, §4). The Cargo 02 archive included in the specimen is byte-exact (SHA-256 `3cf09528…31017`, the archive Kyzya already holds).
- Original internal archive SHA-256 `da965dd0…41c2347` and profile SHA-256 `79e4b495…31fb` are provenance only; they are not recomputable from the subset.
- Earlier pins still held: Audit 3 archive `54ff216d…60057`; Cargo 04 `79fc82dc…198680`; inner candidate `1fff9e19…ce2ae1b`; POIROT observation receipt pin `99ef0ac1…4f13`.
- Evidence pins (verified by Kyzya, §4): native log SHA-256 `afbb49e8…9dfec0`; exported receipt excerpt SHA-256 `0dd170b2…ffbff8`; original native receipt SHA-256 `6c88371b…2d50` (stated, not shipped — cannot be recomputed from what was received).

A pin detects changes after pinning. It does not prove the pinned material was true when pinned, and it does not establish freshness — freshness is now the registry's job, and the registry's rollback limit is stated openly in the evidence. Full note: `Kyzya_Blind_Exam_Cargo05_2026-12-08/CUSTODY.md`.

---

## 1. Method and blindness limits

Two examiners this time, with different blindness:

- **First author (Kyzya).** Read the candidate code and ran the sender suites **before** writing the blind harness `freshness_exam5.py`. The examination used unfamiliar fixtures (own master bytes, scope values, fake clock, fresh RSA key/certificate, real Cargo 02 archive), and expected answers were written from fixture construction and the Cargo 05 README/Notes **before** running the candidates against them. This is an independent examination with unfamiliar fixtures, not a double-blind trial.
- **Second author (Kyzya, separate agent).** Wrote `second_author_expectations.md` — 24 scenarios (S01–S24) with 7 recorded ambiguities (A1–A7) — from the README, the four Notes files, and the Evidence files only. It did **not** read `freshness.py`, `test_freshness.py`, `work_fixture.py`, or anything under `Basket/` or `POIROT/`, and it ran no candidate code. Its blindness statement is in the file. The first author then translated all 24 scenarios into runnable code (`second_author_run.py`) and recorded the observed outcomes against the expectations. Where an expectation diverged from the observed behaviour, the run decides and the difference is recorded (§6), not smoothed over.

Two harness errors, both the examiner's, both corrected for construction-based reasons:

- F10e (first author): the "wrong cert pin" fixture was built with the wrong journal ticket, so the seal came back `UNKNOWN` (journal refused) instead of `MISMATCH`. The fixture was rebuilt with the correct ticket and rerun. The failure also exposed a real design fact worth recording: the cert pin is part of the scope bound at issuance, so a wrong pin can only be tested by issuing the ticket under that pin from the start.
- S18a (second-author translation): the wrong-job fixture was first built by calling `journal.recover()` without an output job, which refuses any RETURN carrying `output_sha256` — so the delivery could not be built that way at all. It was rebuilt from the journal rows directly (the same records `recover()` would return), and the probe's bound path then refused it as expected. The first author recorded the construction change; no expectation was changed to match output.

One check in the second-author set was recorded as a NOTE rather than a check: S07 (concurrency) and S15 (rollback) were covered by the first author's exam (F05, F11) rather than re-run, and S19's hand-built record was the same construction as S01's. The coverage is stated, not hidden.

No shipped file was modified. All runs were in disposable copies under `/tmp`. No deployment, integration, production use, or permanent learning is authorised or performed by this examination.

---

## 2. What changed (verified by direct file comparison against Audit 4)

Byte-identical to Audit 4: `Basket/catalog.py`, `Basket/compose.py`, `Basket/worker.py`, `POIROT/journal.py`, `POIROT/probe.py`, `POIROT/test_probe.py`, `POIROT/dfr_verify.py`, `POIROT/witness_core.py`. The P27 binding and the reason codes are untouched — the previous examination's results stand as they were.

New, narrowly:

- `freshness.py` (~130 lines, stdlib only: `sqlite3`, `json`, `secrets`, `time`, `math`, `re`) — a `Store` with `issue` / `claim` / `finish` / `historical`, plus `qualify_poirot` which binds a POIROT V2 observation to a ticket. Adapted from the Job003 LAB02 transactional pattern (ticket primary key, `READY → CLAIMED → DONE`, `BEGIN IMMEDIATE`, clock recheck after lock, exact committed result on historical readback). The docstring says it plainly: "Disposable verifier-side contract transplant, NOT a deployed authority or general freshness proof."
- `tests/test_freshness.py` — 18 scenarios, expectations declared from fixture construction, same-author lab.
- `tests/work_fixture.py` — the 8 work-edge tests, byte-identical to Cargo 04's `test_work_edges.py` (SHA-256 `efb00135…fea`). This includes test 03, whose printed message ("OBSERVED LIMIT: same-ticket replay accepted; no freshness authority") is now stale at the mechanism level — see §7, finding F-D.
- Notes (candidates, not rules): `Teen_Evidence_Contract_CANDIDATE.md` (explicit bounds, teardown observations, receipt sufficiency), `P27_Spec_Reconciliation_DRAFT.md` (the two Audit 4 spec deviations, addressed as a draft), `7GR_Small_Job_Practical_Card_CANDIDATE.md` (calibration appendix with real cases), `Reciprocal_Learning.md` (six scoped dispositions of Totik's contributions).

No new checker layer, no new dependency, no new service. The change is as narrow as claimed.

---

## 3. Sender suites reproduced (fresh, isolated copies)

| Suite | Result | Match with shipped record |
|---|---|---|
| `test_freshness.py` (18 tests) | 18/18 pass (0.447 s; recorded native run 0.339 s — timing varies, outcomes do not) | identical outcomes; rollback limit printed as `OBSERVED LIMIT` in both |
| `work_fixture.py` (8 tests) | 8/8 pass (0.856 s) | identical outcomes to Cargo 04 replay |

All sender suites reproduce exactly. The 18-test suite is the same suite in both native jobs (not 36 unique tests), as the README states.

---

## 4. The two native Teen jobs — replayed and receipt-checked

Kyzya replayed the Python specimen fresh (above) and independently verified every Evidence pin:

- **All 12 receipt `source_hashes_sha256` entries match** the shipped specimen and the held Cargo 02 archive.
- **Excerpt hash:** SHA-256 of the shipped `native_receipt_excerpt.json` is `0dd170b2…ffbff8`, exactly the `exported_excerpt_sha256` in `receipt_pins.json`. This is the improvement Kyzya asked for in Audit 4 — the excerpt is now independently hashable.
- **Log hash:** SHA-256 of the shipped `native.log` is `afbb49e8…9dfec0`, matching the receipt's `log_sha256`, the pins file, and the bound-return record.
- **Bound return (second job):** ticket `T-2d967c…08b` matches the receipt `request_id`; `first` = `FIRST_BOUND_RETURN` with `accepted: true`, native job `teen_c24d1264291ed53d4765835b`, native receipt SHA-256 `6c88371b…2d50` (matches the pins file's original-receipt hash), log hash as above, parent receipt hash `c8852a14…bfcf`; `duplicate_claim` = `HOLD_REPLAY`; `replayed_return` = `HOLD_REPLAY`; `historical` = `HISTORICAL_RETURN` with the identical result. `actual_child_jobs: 1`, elapsed 1.751 s, qualification honestly labelled "local fixture, same-author; no external authority or rollback-proof anchor".
- **Activation receipt:** archive manifest 18/18, local start PASS, actual child and receipt PASS, same-process duplicate refusal PASS, bench stopped, child scratch absent before outer cleanup, loopback listener refused after stop, outer scratch absent, archive unchanged. These are the teardown observations Kyzya asked for in Audit 4.
- **Duplicate refusal:** `{"reason": "DUPLICATE_REQUEST_ID", "status": "REFUSED"}`.
- Receipt fields: profile `totik-freshness-lab01-unittest`, platform `linux/amd64`, 18 tests, exit 0, 2026-12-09T03:13:27Z → 03:13:28Z.

What this proves: the Python specimen is genuine, its recorded log is consistent with the candidate and the archive, the second job's ticket-to-execution-to-return boundary is recorded coherently (issue → claim → verified return → duplicate refusals → historical readback), and the excerpt is now independently verifiable. What it does **not** prove: the native Go launcher/bench (not shipped), the original native receipt (excerpt only, §0), teardown on failure/timeout or malicious workload (the contract note says so explicitly — successful-job observations only), or any freshness property stronger than the registry's own (rollback is deliberately reproduced, test 15).

The Teen evidence contract candidate (Notes) now writes the bounds down: 2 MiB per input, loopback only, ephemeral bearer, request 4096 bytes / header 8192, one running job, Go build timeout 90 s, launcher HTTP timeout 50 s, child `CommandContext` 40 s, terminate/kill windows 4 s each, captured child log 128 KiB (truncated capture, **not** a limit on total generated output). It also states plainly what is **not** claimed: no CPU/RAM/disk quota, no network namespace, no OS-enforced writable-directory policy, scratch `HOME`/`TMPDIR` are conventions, not filesystem isolation. That honesty is the right shape. The receipt-sufficiency rule is now written: match exact profile/source pins, host, dependencies, authority, mission, intended postcondition, evidence strength, and validity of conditions; a recorded PASS is neither release nor proof of new execution.

---

## 5. Blind examination 5 — results

### First author: 69/69 (`freshness_exam5.py`)

- **F01:** first acceptance works end to end (real Cargo 02 archive, bound probe, `FIRST_BOUND_RETURN`, `accepted: true`, `release: false`, `new_execution_authorized: false`); the second presentation of the same evidence is `HOLD_REPLAY`; historical readback returns `HISTORICAL_RETURN` with the identical result. And the probe itself still replays: `observe_bound` twice on the same fixture returns clean twice — **the registry is the freshness boundary, not the probe.**
- **F02:** a changed-but-valid record under the same ticket (different output bytes, re-sealed journal, matching claim) is refused as `HOLD_REPLAY`, and the historical result still shows the *first* record. The state decides; the verifier is not re-run. This is the central freshness test, and it passes.
- **F03:** copied evidence in a second **empty** store is refused as `HOLD_BINDING` (the ticket was never issued there); on a **copied** store (the database file copied) it is `HOLD_REPLAY` — state travels with the file. The distinction matters: an empty store and a copied store are different cases.
- **F04:** same-store reopen — a consumed ticket stays consumed; historical readback works after reopen.
- **F05:** concurrent claims (threads, separate `Store` objects on one file) give exactly one `CLAIMED_ONCE` and one `HOLD_CLAIM_USED`; concurrent finishes give exactly one `FIRST_BOUND_RETURN` and one `HOLD_REPLAY`. No deadlock, no corruption, store opens afterwards.
- **F06:** missing store → `HOLD_REGISTRY_OR_VERIFIER`, and the file is **not** recreated; corrupt store, directory-as-store, symlink-as-store all → `HOLD_REGISTRY_OR_VERIFIER`. `Store.create` on an existing path raises `FileExistsError` — never a silent overwrite.
- **F07:** expiry is a half-open interval `[issued, expires)`: claim before `issued` → `HOLD_EXPIRED`; claim at exactly `expires` → `HOLD_EXPIRED`; claim inside → `CLAIMED_ONCE`. Finish after expiry → `HOLD_EXPIRED` and the verifier callback is **not** called. Expiry **during** observation (callback advances the clock) → `HOLD_EXPIRED`, ticket stays unresolved.
- **F08:** an interrupted claim has no recovery path: re-claim → `HOLD_CLAIM_USED`, historical → `HOLD_UNRESOLVED`, finish after expiry → `HOLD_EXPIRED`. A *new* ticket for the same scope still works — interruption burns one ticket, not the scope.
- **F09:** scope binding is exact: a different scope value or an extra key → `HOLD_BINDING`; the same keys in a different order → `CLAIMED_ONCE` (canonical JSON sorts keys). A finish under a wrong scope → `HOLD_BINDING`, callback not called. `qualify_poirot` rejects a Teen scope, a POIROT scope missing a key, one with an extra key, and a wrong `kind` — all `HOLD_INVALID_SCOPE`, before any registry write.
- **F10:** a wrong trusted reference is a **consuming** failure: output tampered after build → `RECORDED_HOLD` (`output: MISMATCH`); the second attempt → `HOLD_REPLAY`; historical returns the recorded HOLD. And the preserved wrong-oracle limit, now at the registry layer: a ticket issued under a *wrong* expected digest, with a record and file that both match that wrong digest, returns `FIRST_BOUND_RETURN` with `accepted: true` — the registry faithfully records a wrong acceptance. Wrong cert pin → `RECORDED_HOLD` (seal `MISMATCH`).
- **F11:** rollback reproduced: snapshot after claim → finish (`FIRST_BOUND_RETURN`) → restore snapshot → finish again → `FIRST_BOUND_RETURN`. Rollback to *before issuance* erases the ticket entirely → `HOLD_BINDING`.
- **F12:** a ticket from store A presented to store B → `HOLD_BINDING`.
- **F13 — the trust boundary of `finish()`:** a trivially-true callback (`lambda: {'accepted': True}`) returns `FIRST_BOUND_RETURN` **with no verification performed**. A callback returning `accepted` as a *string* → `HOLD_INVALID_RETURN`, ticket **not** consumed. A callback that raises → `HOLD_REGISTRY_OR_VERIFIER`, ticket still `CLAIMED`, and a later good callback succeeds (retry allowed after a verifier fault — but **not** after a `RECORDED_HOLD`). A return larger than 64 KiB → `HOLD_RETURN_SIZE`, ticket not consumed. The registry enforces once-ness; it does not authenticate the verifier. The guarantee holds only for callers who use `qualify_poirot`'s fixed callback. This is by design ("trusted verifier-local callback only") — but it means the Store is a state machine, not an authority, and the contract should say so in one sentence.
- **F14/F15:** issue validation holds (`ttl` 0 / 601 / NaN / string → `ValueError`; empty / non-dict / oversize scope → `ValueError`; `ttl` 600 issues `T-` + 48 hex). Malformed tickets (`''`, `'garbage'`, `None`) → `HOLD_INVALID_BINDING`; a well-formed but unissued ticket → `HOLD_BINDING`.
- **F16:** historical readback never expires (long past expiry → still `HISTORICAL_RETURN`); a `READY` ticket → `HOLD_UNRESOLVED` with state `READY`; two tickets for the same scope are independent.
- **F17:** finish without claim → `HOLD_NOT_CLAIMED`, callback not called.

### Second author: 44/44 (`second_author_run.py`, translating S01–S24)

All 24 scenarios were run against the real API. The headline: the second author's *model* was right in most places, and the runs settled every one of its 7 recorded ambiguities. Two expectations diverged, and both divergences are informative:

- **S05a (DIVERGENCE):** the second author expected a copied ticket string in an empty store to be accepted as `FIRST_BOUND_RETURN`. Observed: `HOLD_BINDING`. The expectation assumed a ticket string is portable. It is not: `issue()` generates a random string and there is no API to issue a chosen string, so an unissued ticket is unknown to a fresh store. The underlying point — freshness is local — is confirmed by the honest variant, **S05b/S24:** the *same work* under a *fresh ticket* issued in store 2 is accepted as `FIRST_BOUND_RETURN`. Freshness is per-store, not global; it just travels via a new ticket, not the old string.
- **S12b (DIVERGENCE, settles A2):** the second author expected a return from the original claimer after an interruption to be **refused** ("unresolved claims do not reauthorize execution"). Observed: `FIRST_BOUND_RETURN`. The claim persists in the registry until expiry, and the registry records no claimer identity — so a return after interruption is resumable by *any* holder of the ticket string. The second author's lean assumed an identity the mechanism does not have. The Notes' sentence needs correcting (see §7, F-E), not the code.

Ambiguities settled by the runs:

| # | Question | Settled as | Matches second author's lean? |
|---|---|---|---|
| A1 | Does a failed return consume the ticket? | **Yes** — wrong output (S14), bad seal (S22) both consume; one attempt, not unlimited retries | Yes |
| A2 | Can an interrupted claim be resumed? | **Yes** — by any holder of the ticket string; no claimer identity exists | **No** (lean was refusal) |
| A3 | Is a wrong-scope return a gate rejection? | **Yes** — does not consume; a correct-scope return afterwards succeeds | Yes |
| A4 | Is an expired-but-claimed ticket "consumed" by a refused return? | Unobservable label; the disposition is what matters — never accepted, never `HISTORICAL_RETURN` | — (no lean) |
| A5 | Is a seal failure a gate or verification failure? | **Verification failure** — consumes, consistently with A1 | Yes |
| A6 | Can a consumed ticket string be re-issued? | **No API exists** for chosen-string issuance — untestable as stated | — (expectation untestable) |
| A7 | Expiry boundary semantics | **`[issued, expires)`** — inclusive lower, exclusive upper, deterministic given the clock | Either was acceptable if documented |

The gate/verification boundary is now statable, and it is the most useful sentence the second-author exercise produced: **scope/format/expiry/binding rejections do not consume; anything that reaches the verifier callback and fails does.** The exceptions that prove the rule: a verifier *fault* (exception) and an *invalid return shape* do not consume either — the ticket stays `CLAIMED` and a retry is allowed. A *failed verification* (`accepted: false`) consumes.

Further second-author results, all confirmed: S04 (a refused duplicate claim does not damage the original claim — the finish afterwards succeeds); S06 (reopen keeps consumption); S13 (wrong scope, then correct scope, succeeds); S16 (readback of a never-issued ticket → `HOLD_BINDING`; of an unconsumed ticket → `HOLD_UNRESOLVED`; readbacks never consume); S17 (no claim, no return); S18a/b (wrong designated job and wrong journal ticket → `RECORDED_HOLD`, journal `REFUSED`, ticket consumed); S19 (a hand-built record with **no worker execution at all** is accepted as `FIRST_BOUND_RETURN` — freshness is not truth, and the pass must not be misread as proof of execution); S20 (rollback of a claim: the claim can be re-issued after rollback, and the first finish afterwards wins — there is no "original" vs "second" claimer to distinguish); S21 (malformed tickets, including a 10,000-character string and a path-separator/NUL ticket, all → `HOLD_INVALID_BINDING`, and no file is created outside the store directory); S22 (seal signed with a different key than the presented certificate → `RECORDED_HOLD`, seal `MISMATCH`, ticket consumed); S23 (expiry boundary, §5 F07).

---

## 6. Is it sufficient and proportionate? (the question asked)

**Proportionate: yes.** The mechanism is ~130 lines of stdlib-only Python and one SQLite table with a single `UNIQUE` primary key. It transplants an existing pattern (Job003) instead of inventing one. It touches nothing it does not need to: Basket and POIROT are byte-identical to Audit 4, the legacy `observe()` is retained, no new dependency, no new service, no new checker layer. The 7%GR small-job card's own calibration is honest about this: KEEP direct routing, small correction for P27, larger boundary correction for Lab01, STOP/PARK on the universal Bouncer and on stronger anchoring until a real job warrants it. The card's worked examples use the real Audit 04 numbers and the real Lab01 evidence, and it states its own limit (a dated worked example, not proof across work types, no Core promotion).

**Sufficient: for its stated scope, yes — and the scope is stated.** The registry closes the demonstrated hole (same-ticket replay *through qualify_poirot*) and nothing more. It does not close: rollback (deliberately reproduced, test 15); cross-verifier freshness (S05b/S24 — the same work under a fresh ticket in a second store is accepted); truth (S19 — a hand-built record is accepted); authenticated issuance (there is no authenticated issuer, and the Notes say so); durable anchoring (no external monotonic anchor); failure/timeout teardown proof. Every one of those is written down in the README or the Notes, and the examination confirms each one is real. A mechanism that knows exactly what it does not do is a mechanism that can be trusted inside its boundary.

The one place the design spends slightly more than the minimum: the `Store` is a general registry (issue/claim/finish/historical) used on the Python side by a single caller, `qualify_poirot`. That generality is the price of the transplant — the same contract shape serves the native Teen parent. It is a small price, and it is the reason the second author's scenarios could be written against a clean state machine at all. Keep it.

---

## 7. New findings

- **F-A (minor): `issue()` raises instead of returning HOLD on a missing/corrupt store.** `claim`/`finish`/`historical` fail closed with `HOLD_REGISTRY_OR_VERIFIER`, but `issue()` lets `FileNotFoundError` (missing store) and `sqlite3.DatabaseError` (corrupt store) propagate to the caller. The second author explicitly asked for a returned refusal, not an unhandled failure. A caller that does not expect an exception on the issue path gets no answer at all. Suggested fix: catch the same exceptions in `issue()` and return a HOLD-shaped reply (or document that `issue()` raises). One line of behaviour, but it is exactly the asymmetry the second author was probing for.
- **F-B (cosmetic): `historical()` does not validate the ticket format.** `claim`/`finish` return `HOLD_INVALID_BINDING` for a malformed ticket; `historical()` returns `HOLD_BINDING` for the same input (it queries directly, without the regex check). The disposition is the same (refusal); the reason string differs. Align the two, or document that `historical()` does not validate format.
- **F-C (documentation): the 600-second TTL cap is in code only.** `issue()` rejects `ttl > 600`. The second author asked for a one-hour expiry and it is not expressible. The Notes do not state the cap or the reason for it. Decide the cap deliberately (10 minutes may be exactly right for a lab ticket) and write it down.
- **F-D (documentation): `work_fixture.py` test 03's message is now stale.** "OBSERVED LIMIT: same-ticket replay accepted; no freshness authority" is still true of `observe_bound` (F01f), but it is no longer true of the mechanism as a whole — the registry above the probe refuses the replay. The test file is byte-identical to Cargo 04's, so the message was inherited, not written for Lab01. Update the message or move the observation to the registry layer, so a future reader does not mistake a probe-layer fact for a mechanism-level one.
- **F-E (documentation correction, not a code defect): "unresolved claims do not reauthorize execution" is wrong as written.** The Notes state it; the runs show the opposite — a claimed ticket stays finishable until expiry, by any holder of the ticket string (S12b). The intended meaning is presumably "an unresolved claim does not authorise a *new* execution" (no second claim, no new ticket), but the sentence as written says the interrupted claim itself cannot complete, and it can. Correct the sentence to say claims resume until expiry and carry no claimer identity.
- **F-F (P27 reconciliation draft): the draft's positions match the implementation as verified.** Fixed output slot as a documented invariant of the profile (no arbitrary paths); journal as the sole output-hash source, with an added claim hash → `MALFORMED`/`HOLD` (Kyzya verified the strict claim set in Audit 4, B06); legacy `observe()` as historical record-only, with lab qualification calling only `observe_bound()`; directory-receipt `IO` parked until the next material Basket delta. The draft is honest that the exact approved spec was not recovered and that it awaits Owner-controlled reconciliation. Recommendation: reconcile it against the recovered spec when available; do not let the draft drift into being treated as the approved spec by repetition.
- **F-G (agreed park): the directory-receipt `IO` quirk** (Audit 4, R03c) is deliberately parked in the reconciliation draft. Kyzya agrees with the park: a reason-code-only change is not worth disrupting a frozen, independently examined candidate. It stays on the open list, not in the code.

---

## 8. What remains open (carried forward, updated)

- **Rollback: OPEN, deliberately reproduced.** Restoring an old store file erases consumption (F11b, S15) and erases claims (S20). The fix is external (an anchor outside the store), not a stronger claim about the store. Do not implement it until a real job needs a verifier that cannot keep state — the 7%GR card says this, and Kyzya agrees.
- **Cross-verifier freshness: OPEN by design.** Same work, fresh ticket, second store → accepted (S05b/S24). Freshness is per-verifier. Any claim stronger than "fresh to this verifier" needs a shared anchor.
- **Wrong oracle: OPEN, preserved.** A wrong trusted reference that matches wrong work is accepted (F10d). Untouched, as expected.
- **Fabricated author: OPEN, narrowed.** A pin matches fabricated bytes if fabrication happened before pinning. The registry makes fabrication harder (the author must now also fabricate a ticket lifecycle), but it does not close the hole. The remaining defences are the second-author blind set (now established for this mechanism — this examination) and formal external custody (not yet established as a standing role).
- **Truth: OPEN by definition.** A hand-built record is accepted (S19). The registry verifies records and tickets, not execution. Do not let any future summary describe a `FIRST_BOUND_RETURN` as proof that work happened.
- **Legacy record-only path: OPEN.** `observe()` still returns clean on coherent V1 records about work that never happened. The reconciliation draft says lab qualification calls only `observe_bound()`, which is the right direction — but a label is not enforcement. Removing it from the qualification flow, or promoting it to a hard refusal on V2-era fixtures, is still the stronger step.
- **Planner value: OPEN, unchanged.** Direct remains the default and equally effective on this catalog. Accept direct for this job, or give the planner a harder catalog.
- **Minor:** `issue()` exception asymmetry (F-A), `historical()` format validation (F-B), TTL cap undocumented (F-C), stale test-03 message (F-D), unresolved-claim sentence (F-E).

---

## 9. Costs

- Freshness suite: 18 tests in 0.447 s (recorded native run 0.339 s). Work-edge suite: 8 tests in 0.856 s.
- A `qualify_poirot` call costs one probe observation (dominated, as before, by two OpenSSL subprocess calls) plus one SQLite transaction (`BEGIN IMMEDIATE`, two clock checks, one update). The registry's share is negligible.
- No new runtime dependency, no new process, no network. The measurable overheads remain planner search on a two-step catalog and OpenSSL subprocess spawning.

---

## 10. Verdicts

- **Freshness through `qualify_poirot`: VERIFIED.** Same-ticket replay is refused (`HOLD_REPLAY`), a changed-but-valid record under the same ticket is refused, a failed verification consumes the ticket (one attempt), expiry is checked at claim, at return, and during observation, and historical readback is distinguishable from first acceptance by the status field in the record itself. The probe-level replay persists by design — the registry, not the probe, is the boundary.
- **Second-author examination: ESTABLISHED for this mechanism.** 24 blind scenarios, 7 ambiguities, all settled by runs; two expectations corrected by the runs (S05a, S12b) and recorded as corrections, not failures. The method works and should be reused for the next mechanism.
- **Teen evidence contract: IMPROVED, with stated limits.** Bounds are now written (source-inspected, not demonstrated for timeout/power-loss/process-tree), teardown observations are recorded for successful jobs, the receipt excerpt is independently hashable. Failure/timeout descendant teardown remains HOLD.
- **7%GR small-job card: USEFUL, candidate only.** Real calibration examples, evidence strength per claim, freshness terminology, colour-context qualification, and an honest statement of its own limits. No Core promotion is claimed or implied.
- **P27 reconciliation: DRAFT, positions match the implementation.** Awaiting reconciliation against the recovered approved spec; do not treat the draft as the spec.
- **Candidates remain HOLD** for production, integration, deployment, and permanent learning. The freshness mechanism is verified inside its stated boundary, but the boundary itself (one verifier, one store, local lab) is the limit, and the rollback and cross-verifier limits are open by design. Nothing in this examination authorises promotion.

## 11. What Kyzya would investigate next

1. Write the settled semantics into the contract (F-A to F-E): the gate/verification boundary, resumable claims with no claimer identity, the TTL cap, `issue()` exception behaviour. A mechanism whose rules are written down is worth more than a mechanism whose rules are inferred from runs.
2. Formal external custody as a standing role, with the custody/freshness distinction in its charter — the fabricated-author hole is now the largest remaining one, and the second-author set only narrows it.
3. An external anchor (RFC 3161 timestamping or an append-only log) **only** when a real job needs cross-verifier freshness — not before.
4. Removing the legacy `observe()` path from any qualification flow, or promoting it to a hard refusal on V2-era fixtures.
5. A fresh second author for the next mechanism delta — this examination's second author has now read the design material; the next delta deserves a new blind pair of eyes.

---

## 12. Harnesses returned to GPOS (as requested)

**Audit 4 V2 harnesses and custody record:**

- `Kyzya_Blind_Exam_Harnesses_Audit4_2026-12-08.zip` — SHA-256 `c482c2efb778944e9d03da7d482518edd321f3d5d11abb7274017b8dbcf1c1db`
- Inside: `basket_exam4.py` (`5b2c2c49…47ecf`), `poirot_exam4.py` (`99912079…1415`), `basket_exam4_output.txt`, `poirot_exam4_output.txt`, `CUSTODY.md` (`9e4608b2…ef`), plus a README with run instructions and a reuse note. The Audit 3 intake is complete, as confirmed in the Cargo 05 README.

**New Audit 5 harnesses, expected-answer sheet, and observed results:**

- `Kyzya_Blind_Exam_Cargo05_2026-12-08.zip` — SHA-256 `75fc3691c3750d273fd8984fd033ef8ac0a2fab6d2fadec049c1d7acc212c71a`
- Inside: `freshness_exam5.py` (`f0a4f9ee…3599`, 69/69), `freshness_exam5_output.txt`, `second_author_expectations.md` (`da95684c…315f`, 24 scenarios + 7 ambiguities, frozen before any implementation was read), `second_author_run.py` (`70f87c77…9d25`, 44/44), `second_author_run_output.txt`, `CUSTODY.md`, plus a README with run instructions.

---

*Seven percent at a time. The registry remembers so the evidence doesn't have to — and it says plainly what it forgets.*
