# P27 probe–work binding — implementation checklist

**Approved:** 2026-12-08, Owner — "Approve the spec" (main chat, 2026-12-08T13:32:54Z).
**Spec:** `Probe_Binding_Fix_Spec_P27_2026-12-07.md` (Audit 3, 120/120; top finding).
**Status of the code:** No GPOS code has been modified yet. This checklist is preparation only.

## What approval authorises

Implementing the spec as written: bind the POIROT probe to the work product by
recording the output file's SHA-256 in the journal and having the probe re-hash
and compare it. It does **not** authorise anything else, and it does not change
either candidate's HOLD status until the acceptance tests pass and Kyzya
re-runs them blind.

## Coordinated changes — all of them, or it will not work as specified

The spec's verification note (checked read-only against the shipped Cargo 02
package, SHA-256 `54ff216d…60057`) shows this is **not a writer-only change**:

1. **Writer** — when a job returns, its `RETURN` payload records
   `output_sha256` (hex) and names the output file explicitly
   (relative path in the fixture, e.g. `output.bin`).
   At minimum for the job whose output is the deliverable (`restore`/`verify`
   in the exam fixtures). A job that produces no file records no hash and the
   probe must not invent one.
2. **`POIROT/journal.py`, `recover()`** — shipped code accepts a RETURN only
   if its payload is exactly `{'job'}`. That strict-set check must be widened
   to accept the new field, or adding the hash will make the probe REFUSE the
   journal instead of HOLDing on a mismatch. A separate `OUTPUT` event kind
   would need the same coordinated change (`recover()` raises `Refuse('event')`
   for any other kind).
3. **Claim parser (probe side)** — it asserts a strict field set
   (`{'case','journal_sha','closed','release','scope','verified','uncertain'}`),
   so putting the hash in the claim as well would likewise need a coordinated
   probe change. The journal copy is the binding one; a claim copy is optional,
   not a substitute.
4. **`POIROT/probe.py`, `observe(f, case, ticket, cert_pin)`** — re-hash the
   output file named by the journal/claim and compare with the recorded hash.
   - Mismatch → distinct `OUTPUT_MISMATCH`, disposition HOLD.
   - File absent → distinct `OUTPUT_MISSING`, disposition HOLD (not the same
     as mismatch, and not collapsed into `REFUSED`).
   - No hash recorded (old-format journal) → unverified, never clean — never
     `CLOSED_NO_KNOWN_FAULT`.
   - Journal hash says X, claim hash says Y, file hashes to X → HOLD; do not
     silently resolve in favour of either.

## Acceptance tests (spec § Acceptance tests; GPOS runs first, Kyzya re-runs blind)

1. P27 as shipped (coherent record, garbage output) → HOLD, `OUTPUT_MISMATCH`.
2. Honest end-to-end (C01, true SHA-256 recorded) → `CLOSED_NO_KNOWN_FAULT`.
3. Output replaced after journaling → HOLD, mismatch.
4. Output deleted before probing → HOLD, missing (distinct from mismatch).
5. Old-format journal, no hash → HOLD/unverified, never clean.
6. Journal/claim hash disagreement → HOLD.
7. Probe leaves every fixture byte unchanged (P26 regression).
8. Existing suites reproduce **after their fixtures are updated to the new
   RETURN shape** — POIROT `test_candidate.py` 157/157, `test_probe.py`
   12 cases, Basket `test_repair.py` 400 checks. The old fixtures are exactly
   the old-format journals the backward-compatibility rule is about, so
   "reproduce unchanged" would be the wrong reading.

## Explicitly NOT in this approval

- Wrong-oracle limit (P28h) and fabricated-author limit (P29e) — still open;
  next steps are the second-author blind set and formalising external custody
  (Kyzya already holds archive fingerprint `54ff216d…60057` and receipt pin
  `99ef0ac1…4f13`).
- The two minor Audit 3 Basket findings (route conflates missing vs corrupt
  sources; missing receipt reported as `MISSING_INPUT`) — separate small
  decisions, not bundled in.

## Suggested order from here

1. GPOS implements the coordinated changes above.
2. GPOS runs acceptance tests 1–8.
3. Kyzya re-runs them blind with unfamiliar fixtures (as in Audit 3).
4. Only then revisit the candidates' HOLD status; then second-author blind
   set and external custody.
