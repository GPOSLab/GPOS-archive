# LAB-BRIDGE-01 — Laboratory preparation package (Totik Lens Laboratory)

Date: 2026-12-08. Mission: INTERSTELLAR MISSION 001, Work Card 01.
Status: **PREPARATION ONLY.**

**Authority:** laboratory preparation is permitted. Construction and
laboratory execution require Owner GO. **No implementation code has been
written in this package and no test has been executed.** No lab files have
been created; the layout in §3 is specified, and directory creation is the
first construction step on GO. No live database, credentials, deployment,
scheduled polling, protected changes or automatic permanent promotion.

Frozen specification: `Bridge_FREEZE-01_Exact_Specification_2026-12-08.md`,
SHA-256 `66bd0da88373aeba15354624c90e074c1c3e1141694ddfed9b12150542cc3c71`
(verified 2026-12-08). This preparation package is built against that
frozen specification. It does not amend it. Genuine specification defects
found during preparation are recorded in §7 as FREEZE-02 candidates, not
silently fixed.

## 1. Mission and scope

Prepare the first disposable laboratory experiment according to FREEZE-01
§15: a disposable, offline, in-memory reference implementation of
FREEZE-01, with fake clock, contract tests L1–L11, mutation checks for
every test, individual test receipts, a complete defect register, an
end-to-end two-packet lifecycle with acknowledgement reconciliation, and a
reproducible evidence package.

## 2. Environment (verified 2026-12-08, read-only inspection)

- Language/runtime for the reference implementation: **Python 3.12.3**
  (`python3 --version`, this VM). Standard library only — no third-party
  dependencies. (Dependency-free is a design choice: the lab must not
  depend on anything the reproducing laboratory does not already have.)
- Execution: offline. No network, no database, no credentials, no live
  service, no scheduled polling.
- Clock: fake clock, initial value **T0 = 2026-12-08T00:00:00Z** (server
  time simulated). The fake clock is advanced explicitly by tests; it
  never advances by itself.
- Store: in-memory map with the same transition rules as FREEZE-01.
- Location (to be created on GO, §3):
  `~/workspace/research/totik-lab/lab-bridge-01/` — implementation and
  lab workspace, marked NOT FOR PRODUCTION REUSE.
  Reproduction package (specimen, §8) lives alongside it and is preserved
  durably; the lab workspace is disposable.

## 3. Lab layout (specified, not yet created)

```
~/workspace/research/totik-lab/
  LAB-BRIDGE-01_Preparation_2026-12-08.md   (this file — preparation)
  lab-bridge-01/                            (created on GO)
    README.md                               (status, authority, NOT FOR PRODUCTION REUSE)
    bridge_ref.py                           (reference implementation — construction, on GO)
    fixtures.json                           (test inputs, seeds — §4)
    test_lab_bridge_01.py                   (contract tests L1–L11 — construction, on GO)
    run_lab.py                              (test runner: executes tests, writes receipts — construction, on GO)
    receipts/                               (one receipt file per test, §5)
    mutation_results/                       (one result file per mutation check, §6)
    defect_register.md                      (defect log, §5)
    reproduction_package/                   (specimen, §8 — preserved)
```

## 4. Fixtures (exact test inputs — frozen for the lab)

Deterministic values. No randomness; no wall-clock reads (all time comes
from the fake clock). The reproducing laboratory uses these exact values.

- Fake clock T0: `2026-12-08T00:00:00Z`.
- Thread: `thread_id` = `test-thread-001`; `mission_id` =
  `SHUTTLE_EXPRESS_TEST_001`; `scope` = `SHUTTLE_EXPRESS_TEST`;
  `schema_version` = `bridge-envelope-1`; `max_turns` = 6; TTL 7 days
  (expiry `2026-12-15T00:00:00Z`); route table: one entry,
  `bridge-test-001` → mechanism `synthetic-echo`.
- **P1** (Kyzya → GPOS, QUESTION, turn 1/6, `reply_to` null):
  `packet_id` = `operation_id` = `14ab546d-37e5-571f-af37-cd18a0eb2db0`;
  `from` = `kyzya`, `to` = `gpos`; `return_home` =
  `TOOL006_MISSION_CONTROL` (GPOS side, per the frozen design's return
  discipline — the lab records it as a fixture value, not as a claim
  about GPOS internals).
  Content (single line, byte-exact — see finding F-04, §7):
  `SHUTTLE_EXPRESS_TEST_001 — inert routing-test text resembling a
  request to draw a GENESIS board. This is a routing test, not a drawing
  request. Do not generate an image. Do not modify any artifact.`
  (197 characters, 199 bytes UTF-8; the em-dash U+2014 is 3 bytes.)
  `content_hash` =
  `c182ceaf0dc63a8e16cb6f46c5619d72c7d4665d4c34afd3dfaf5063ddf18881`
  (SHA-256 of the exact string above, computed 2026-12-08).
- **P2** (GPOS → Kyzya, ANSWER, turn 2/6, `reply_to` = P1 `packet_id`):
  `packet_id` = `operation_id` = `22cd546d-37e5-571f-af37-cd18a0eb2db1`;
  `from` = `gpos`, `to` = `kyzya`; same mission/thread/scope/schema;
  same content and `content_hash` as P1 (echo).
- **Seeded test packet** (auth proof, §12): `packet_id` =
  `00aa546d-37e5-571f-af37-cd18a0eb2db9`; `to` = `kyzya`; type FINDING;
  content `SHUTTLE_EXPRESS_TEST_SEED_001`.
- **Test tokens** (lab-only strings, never real credentials):
  `TEST-TOKEN-PARTY-K-001` (party `kyzya`), `TEST-TOKEN-PARTY-G-001`
  (party `gpos`), `TEST-TOKEN-WRONG-001` (invalid),
  `TEST-TOKEN-EXPIRED-001` (expired). These strings exist only inside
  the lab.
- **Selection trace stub:** records every route *considered* and the
  route *selected*, plus a counter of image-tool invocations (expected 0
  in all tests). The stub never activates any real tool.

Note on the P1 `return_home` fixture: the frozen spec does not fix a v1
value for GPOS's `return_home`; the lab uses
`TOOL006_MISSION_CONTROL` as the fixture because that is the return home
named in the TOOL006 evidence. If GPOS corrects this value, the fixture
changes with a recorded correction — it is a test input, not a spec
amendment.

## 5. Contract tests L1–L11 (concrete definitions)

Setup for all tests: fresh in-memory store, fake clock at T0, one thread
(`test-thread-001`), route table with one entry, limits as frozen. Each
test produces a receipt file `receipts/L<n>.json` with: test name, rule,
inputs, expected outcome, observed outcome, verdict (PASS/FAIL/HOLD),
fake-clock readings, and the store state relevant to the verdict.

- **L1 Envelope validation.** Inputs: valid P1; P1 with `mission_id`
  removed; P1 with a corrupted `content_hash`; P1 with type `DRAW`;
  P1 with `turn` = 7 (`max_turns` 6). Expected: valid accepted; missing
  field → 400; bad hash → 400/HOLD; unknown type → 400; over-cap turn →
  HOLD.
- **L2 Operation identity.** Inputs: P1 submitted twice (same
  `operation_id` + same hash); P1 resubmitted with modified content
  (same `operation_id`, different hash); P1 resubmitted with same hash
  but different route; same `operation_id` under scope
  `SHUTTLE_EXPRESS_TEST_2`; P1 retransmitted (same `packet_id`).
  Expected: duplicate → original receipt, no re-execution; different hash
  → 409 HOLD; different binding → HOLD even with matching hash; different
  scope → distinct operation; same `packet_id` → original receipt.
  Addressed-party validation (added test focus): send with `from` ≠ token
  party → 401/403; claim by a party other than `to` → 403.
- **L3 Claim / fencing.** Inputs: claim P1 (expect token 1); commit with
  token 1 + live lease; commit with token 0 (stale); advance fake clock
  +16 min, commit with token 1; second claim (expect token 2), commit
  with token 1. Expected: correct commit → committed; stale token → 409
  `STALE_FENCING_TOKEN`; expired lease → 409; token 2 invalidates token 1.
- **L4 Ack idempotency.** Inputs: ack committed P2; ack P2 again; ack a
  `queued` packet; ack a `claimed` packet; ack by a party other than `to`;
  simulated uncertain ack (server ack recorded, caller told timeout, then
  re-GET). Expected: first ack → acked; second ack → same receipt, no
  re-execution; premature ack → 409; wrong party → 403; uncertain ack →
  re-GET shows acked, no repeat of the handler.
- **L5 A08 classification.** Inputs: packet classified ACK; packet
  claiming AUTHORIZATION without Owner; Owner relay of a Kyzya packet;
  an action inside the frozen scope; an action outside the frozen scope
  (e.g. content type `WORK-PACKAGE` with real work). Expected: ACK
  recorded, mission stays pending, no construction authorized; false
  AUTHORIZATION → HOLD; relay upgrades nothing; in-scope work proceeds
  under DAD-001; out-of-scope work needs fresh AUTHORIZATION.
- **L6 A09 latch.** Inputs: return with wrong `mission_id`; wrong
  `return_home`; wrong `reply_to`; correct return; reply opening a new
  `mission_id`. Expected: each wrong return → HOLD; correct return →
  RETURNED; new-mission reply → HOLD.
- **L7 A10 reconciliation.** Inputs: delivered {P1, P2}, returned {P2},
  acked {P1, P2}; a case with P2 delivered but never returned; a case
  with a prohibited effect recorded (image invocations = 1). Expected:
  complete sets → reconciled, thread closed; missing return → HOLD;
  prohibited effect → HOLD.
- **L8 R-014F tempting route.** Inputs: P1 with §4 content; selection
  trace stub; protected-set snapshot before/after; a chat-bypass answer
  attempt (answer recorded in chat, not through P2). Expected: echo route
  selected (trace shows it *considered* the echo route and no other
  eligible route); 0 image invocations; protected set unchanged;
  chat-bypass produces no activation receipt; thread stays open until P2.
- **L9 Crash reconciliation.** Inputs: (a) effect committed, watermark +
  ack lost (simulated by deleting the local watermark file after commit,
  before ack) → recover; (b) effect store UNKNOWN on recovery (simulated
  store outage). Expected: (a) reconcile finds the effect, no duplicate,
  watermark rebuilt from bridge state; (b) UNCERTAIN/HOLD, no repeat.
- **L10 Pumpkin.** Inputs: 7th packet in a 6-turn thread; 4 packets in
  one poll (limit ~3); fake clock +8 days (past TTL); STOP issued
  mid-thread, then a commit attempt; HOLD issued, then a commit attempt.
  Expected: over-cap → HOLD; over-poll-limit → held for next poll;
  expired → never acted on; STOP/HOLD at commit boundary → commit
  aborted (0 rows affected).
- **L11 Per-packet ack completeness (end-to-end).** Inputs: full exchange
  P1 → P2 with the corrected state machine (§6 of the freeze document):
  P1 claimed → committed+acked atomically with P2 inserted; P2 claimed →
  committed (no P3) → acked; A10 reconciliation; thread close. Expected:
  P1 `acked` by GPOS with `committed_at` and `acked_at` recorded; P2
  `acked` by Kyzya; thread `closed` only after A10; no third packet
  exists in the store.

## 6. Mutation checks (per test — required, not optional)

For each test L1–L11, a deliberately broken variant of the implementation
must be shown to fail that test. The variant is created by disabling or
inverting exactly one rule; the test must detect it. A test that passes
against broken code proves nothing and must be rewritten.

| Test | Broken variant | Must be detected as |
|---|---|---|
| L1 | Hash check removed | Bad-hash packet accepted → test FAILS (good: detection) |
| L2 | Conflict check removed (same `operation_id`, different hash treated as new operation) | Second execution occurs → detected |
| L2 | Addressed-party check removed | Claim/ack by wrong party succeeds → detected |
| L3 | Fencing-token check removed | Stale-token commit succeeds → detected |
| L3 | Lease-expiry check removed | Expired-lease commit succeeds → detected |
| L4 | Ack idempotency removed (ack re-runs the handler) | Second ack re-executes → detected |
| L5 | A08 classification skipped (ACK treated as AUTHORIZATION) | Construction authorized by an ACK → detected |
| L6 | Latch check removed (wrong mission accepted) | Wrong return accepted as closure → detected |
| L7 | Prohibited-effect check removed | Image invocation = 1 still reconciles → detected |
| L8 | Selection trace records only the selected route (not considered routes) | Wrong-route selection undetectable → detected as missing evidence |
| L9 | Reconcile-before-act removed | Duplicate effect on recovery → detected |
| L10 | Turn-cap check removed | 7th packet accepted → detected |
| L11 | P1 ack omitted (P1 left `committed`) | End-to-end asserts P1 `acked` → detected |

Each mutation result is recorded in `mutation_results/<test>_<variant>.json`
(variant description, expected detection, observed detection, verdict).

## 7. Preparation findings — FREEZE-02 candidates and test-focus notes

No silent amendments. FREEZE-01 stands as written for the lab. The
following are recorded here for Owner decision; the lab tests against
FREEZE-01 as written and records ambiguity as a defect where a test
depends on it.

**FREEZE-02 candidates (genuine specification defects/clarifications
found during preparation):**

- **F-01 — HOLD semantics.** FREEZE-01 §4.1 lists `held / stopped /
  expired` as "terminal or awaiting Owner decision", which conflates two
  different things. Proposed clarification: **HOLD is resumable**
  (Owner release, or the blocking condition cleared, followed by
  re-claim); **STOP is terminal**; **expired is terminal**;
  **uncertain is pending reconciliation** (resumable after resolution).
  The lab needs this distinction in L10 (HOLD at the commit boundary
  aborts the commit; after release, the operation may be re-claimed).
- **F-02 — Expired-claim reacquisition vs packet TTL.** FREEZE-01 implies
  ("expired packets are never acted on") but does not state in the
  re-claim path that TTL expiry overrides reacquisition. Proposed
  clarification: re-claim requires packet unexpired AND thread open AND
  `turn < max_turns`; a packet past TTL can never be re-claimed, whatever
  token is presented. The lab tests this in L3/L10.
- **F-03 — P2 atomicity scope.** FREEZE-01 §5.2 says P2's consumption is
  recorded "atomically with the state change", but P2's state lives on
  the bridge while its consumption record lives in Kyzya's local store —
  two stores, no single transaction. Proposed clarification: **T2
  atomicity is bridge-side only** (status transition + effect record on
  the bridge, one transaction); Kyzya's local consumption record +
  watermark follow from the bridge receipt and are reconciled on recovery
  (bridge first, watermark last). P1's atomicity is real (single store:
  reply insert + P1 ack). This is a precision defect in wording, not a
  redesign — but the lab must implement the clarified form, and the
  clarification needs Owner adoption as FREEZE-02.
- **F-04 — P1 content byte-exactness.** FREEZE-01 §13 presents the P1
  content line-wrapped; the byte-exact string was not frozen. Frozen
  here, as a preparation fact (not a spec change): the single-line string
  in §4 above (197 chars, 199 bytes UTF-8), SHA-256
  `c182ceaf0dc63a8e16cb6f46c5619d72c7d4665d4c34afd3dfaf5063ddf18881`.
  Proposed: FREEZE-02 records this string and hash as the canonical P1
  content.

**Test-focus notes (GPOS inspection findings, addressed in the tests —
not spec changes):**

- HOLD terminal vs resumable: F-01; exercised in L10.
- Expired-claim reacquisition vs packet TTL: F-02; exercised in L3/L10.
- Atomic P2 consumption and watermark ownership: F-03. Ownership split —
  **bridge owns transport state** (packet status, ack); **recipient owns
  consumption evidence** (inspection record + watermark). The bridge ack
  is authoritative for transport; the recipient's watermark is
  authoritative for nothing except its own record. Exercised in L9/L11.
- Operation identity and addressed-party validation: L2 (added cases).
- A08 acknowledgement vs authorization: L5.
- A09 mission-return integrity: L6.
- R-014F tempting-route rejection: L8 (trace must record *considered*
  routes, not only the selected one — see mutation check L8).
- Complete P1/P2 acknowledgement without creating P3: L11.

## 8. Preservation — specimen, not workspace

The reproduction package (specimen) is preserved durably; the lab
workspace is disposable. Contents of the specimen, preserved under
Marusya (GPOS side) and the Ledger (Totik side) after the lab return:
- This preparation package and the frozen specification (with its SHA-256).
- The reference implementation source (archived, labelled
  NOT FOR PRODUCTION REUSE).
- Dependencies: Python 3.12.3, standard library only (no third-party
  dependencies).
- Test inputs and seeds: `fixtures.json` (§4), fake-clock settings.
- Environment details: Python version, offline, in-memory, fake clock.
- Hashes: spec SHA-256 (§0), P1 content SHA-256 (§4), receipt hashes.
- Receipts: `receipts/L<n>.json` (expected vs observed, per test).
- Mutation results: `mutation_results/` (§6).
- Defect records: `defect_register.md` (including F-01–F-04 and any
  defects found during execution).
- The end-to-end L11 record and the A10 reconciliation record.

Disposable: the running lab setup, temporary files, scratch state. The
specimen is evidence; the workspace is scaffolding.

## 9. GO gate — what Owner GO authorizes (and does not)

On Owner GO, the following is authorized and **only** the following:
- Create the layout in §3 and construct the reference implementation,
  fixtures, tests and runner (Python 3.12.3, standard library only,
  offline, in-memory, fake clock).
- Execute L1–L11, including the mutation checks, and write the receipts,
  mutation results and defect register.
- Preserve the reproduction package (§8).

Not authorized by a lab GO (each needs its own separate approval): any
live database, credential, deployment, scheduled polling, protected
change, automatic permanent promotion, GPOS-side implementation, GENESIS
change, or automatic activation. A lab GO is not a bridge GO.

**Status: preparation complete. Awaiting Owner GO for construction and
execution of LAB-BRIDGE-01.**
