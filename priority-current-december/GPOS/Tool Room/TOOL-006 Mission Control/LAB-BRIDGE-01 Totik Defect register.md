# LAB-BRIDGE-01 — Defect register

Date: 2026-12-08. Mission: INTERSTELLAR MISSION 001, Work Card 01.
Lab: Totik Lens Laboratory. Frozen spec: FREEZE-01,
SHA-256 `66bd0da88373aeba15354624c90e074c1c3e1141694ddfed9b12150542cc3c71`.

**Blocking defects found during execution: none.**
No silent specification amendments were made. No test was re-run with
changed expectations. All L1–L11 pass as defined in preparation §5 /
spec §15.2, and all 13 mutation checks detect their broken variant.

## FREEZE-02 candidates (from preparation §7 — carried forward, NOT adopted)

These were found during preparation, before construction. The lab tests
against FREEZE-01 as written; each candidate is recorded here for Owner
decision as FREEZE-02. Status: **candidate, pending Owner decision.**

- **F-01 — HOLD semantics.** FREEZE-01 §4.1 conflates HOLD / STOP /
  expired as "terminal or awaiting Owner decision". Proposed clarification:
  HOLD is resumable (Owner release, or blocking condition cleared, then
  re-claim); STOP is terminal; expired is terminal; uncertain is pending
  reconciliation. Lab status: exercised in L10 (HOLD at the commit
  boundary aborts the commit, 0 rows affected); the distinction itself is
  NOT adopted — the lab implements FREEZE-01 as written, with HOLD/STOP
  both aborting the commit.
- **F-02 — Expired-claim reacquisition vs packet TTL.** FREEZE-01 implies
  but does not state that TTL expiry overrides reacquisition. Proposed:
  re-claim requires packet unexpired AND thread open AND turn < max_turns;
  a packet past TTL can never be re-claimed. Lab status: tested in L3
  (packet past TTL cannot be re-claimed, expired HOLD) and L10; the
  clarification is NOT adopted as a spec change — the lab behaviour
  follows the frozen "expired packets are never acted on" rule.
- **F-03 — P2 atomicity scope.** FREEZE-01 §5.2 says P2's consumption is
  recorded "atomically with the state change", but P2's state lives on
  the bridge while its consumption record lives in Kyzya's local store —
  two stores, no single transaction. Proposed: T2 atomicity is
  bridge-side only; Kyzya's local consumption record + watermark follow
  from the bridge receipt and are reconciled on recovery (bridge first,
  watermark last). P1's atomicity is real (single store). Lab status:
  implemented in the clarified form in the lab (bridge-side atomicity;
  watermark rebuilt from bridge state in L9); the wording clarification
  is NOT adopted — it remains a FREEZE-02 candidate.
- **F-04 — P1 content byte-exactness.** FREEZE-01 §13 presents P1 content
  line-wrapped; the byte-exact string was not frozen. Frozen in the
  preparation package §4 as a preparation fact (not a spec change):
  single-line string, 197 characters, 199 bytes UTF-8,
  SHA-256 `c182ceaf0dc63a8e16cb6f46c5619d72c7d4665d4c34afd3dfaf5063ddf18881`.
  Lab status: verified by independent recomputation before construction
  (197 chars, 199 bytes, hash matches exactly). Proposed: FREEZE-02
  records this string and hash as the canonical P1 content.

## Defects found during execution

- **D-01 — L7 mutation check initially undetected (lab test defect, not a
  spec defect).** First run: 11/11 tests PASS, but 12/13 mutations
  detected; `L7_no_prohibited_check` was NOT_DETECTED. Cause: the L7
  test built its prohibited-effect sub-case on a fresh `Bridge()` with no
  mutation flags, so the broken variant was never actually exercised —
  the test passed against unbroken code. Fix (test only, no spec change):
  the sub-case bridge now propagates the mutation set
  (`type(b)(mutations=set(b.mutations))`). Re-run: 11/11 PASS,
  13/13 DETECTED. Evidence: `mutation_results/L7_no_prohibited_check.json`
  (final run) shows detection via the "prohibited effect (image=1) ->
  HOLD" case. No expectations were changed; the test was rewritten, as
  preparation §6 requires.

## Defects found: summary

- Blocking defects (spec): 0
- Lab test defects found and fixed during execution: 1 (D-01, above)
- FREEZE-02 candidates carried forward: 4 (F-01–F-04, pending Owner decision)
- Tests failing at final run: 0
- Mutations undetected at final run: 0
