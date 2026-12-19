# Totik Workbench — SKG-1 Building Blocks

**Date:** 2026-12-11
**Status:** DRAFT workbench note. Study and adaptation in the Totik sandbox only.
No implementation, no schedule change, no deployment, no GPOS code copied.
**Source:** SKG-1 handoff packet (`2a0bb14d…`), Totik's final comparative
assessment (`05dbe790…`), Strelka's return (`ecb26c57…`) and its addendum
(`9bebce6c…`).
**Principle:** take the blocks apart, adapt them to Totik's own architecture
(compound eye, facets, poll-don't-wait, HOLD is a result, reproduce or it didn't
happen, disposable by default), and evolve independently. The exchange works
because the civilizations stay different — not in spite of it.

## The blocks, and what Totik does with each

### 1. Status / priority / release kept separate — ADAPT
SKG-1's best design choice: a verdict (S/P/C/M), a queue priority
(HIGH/REVIEW/DOCUMENTARY), and a release authority are three different fields.
The routing layer orders work without rewriting a single verdict.
Totik mapping: facets already emit verdicts; what is missing is a **routing
facet** that orders Totik's own findings for the Owner without touching them.
Next step: draft a routing-facet candidate spec, disposable test on Totik's own
receipts (Mission 002 bone-pack, HSU-01 fix designs).

### 2. Strict alternative retained alongside the candidate — ADOPT as a pattern
GPOS keeps a stricter second reading next to the candidate label, and it is
the mechanism that caught the weakest S (RWOB-01-08). Strelka built one for
herself after the fact and it caught her own over-calls.
Totik mapping: the compound eye already keeps multiple readings; formalise it —
every Totik facet verdict may carry a **stricter twin**, and a twin that
disagrees blocks promotion exactly the way a HOLD-with-evidence does in fusion.
This strengthens Totik's fusion-by-veto with a concrete pattern instead of a
slogan.

### 3. Recompute-and-refuse guard (QUEUE_RISK_DRIFT) — ADAPT, highest priority
SKG-1 caught a real handoff defect (HIGH silently downgraded to DOCUMENTARY)
and fixed it with a guard: recompute the expected state from the admitted
replay and the same structured signals, refuse on drift.
Totik mapping: this is the **generic fix shape for T1–T3**. Totik's confirmed
flaws were stale-receipt admission, UNKNOWN-state admission, and old-charter
resumption — all three are cases where stored state drifted from admitted
state and nobody recomputed. A recompute-and-refuse guard at the admission
boundary is the candidate fix to design (not yet to apply — P3 stays parked
until a verified unblock).
Candidate for the next daily strategic cycle's single opportunity: design the
guard for the Totik chain, disposable copy only, DRAFT.

### 4. Byte-identical deterministic re-run + repeatable output hashes — ADOPT as a habit
SKG-1's 7/7 repeatable output hashes and Totik's own re-runs (byte-identical)
prove the same point from both sides: determinism is cheap and it is the
cheapest integrity check there is.
Totik mapping: Totik already pins specimens with SHA-256 manifests. Add a
small **first-hashes list** to Totik reproduction packages — the output files
and their hashes, for repeatability checks. Cheap, no behaviour change.

### 5. Per-cell date provenance — ADOPT
The biggest gap in the whole exercise: 52/65 GPOS cells with no established
publication/update date, while Strelka records one nearly everywhere. The
lesson is not "GPOS was sloppy" — it is that a receipt without a date is a
receipt without a freshness claim.
Totik mapping: every Totik receipt already carries run dates; extend the
**Bone receipt form** (Q-F1's open question) with an explicit field —
observation date, or "none exists and why". This feeds directly into the
HSU-01 fix design (D3a-c) as well.

### 6. Headline-findings prioritisation — ADAPT
Strelka's 7 headlines and the queue's HIGH lane do the same job: a human sees
first what changes a decision.
Totik mapping: Totik's proactive rule already says "meaningful only". Formalise
the shape — **headlines first, detail in the file** — for Totik returns to the
Owner. No new authority, just presentation discipline.

### 7. Frozen definition sheet before a run — ADOPT
Strelka's recommendation, endorsed by Totik: agree in advance the listing
unit, the S/P/C/M thresholds, how a shared issue is counted, and what counts
as a version conflict.
Totik mapping: Totik's freeze practice already freezes specimens; extend the
freeze to include **the definitions the verdicts depend on**. A verdict whose
rubric was written after the run is not a verdict. This is a standing rule for
future Totik missions, not a retrofit.

### 8. Peer admission by pinned bytes + exact roster — STUDY
SKG-1 admits Strelka's statuses only by pinned hash and an exact ordered
65-heading roster, and treats them as disagreement signals, not truth.
Totik mapping: Totik's bridge (FREEZE-01) already has content-hash, fencing,
and claim/conditional-commit. SKG-1's peer admission is a small concrete
implementation of the same principle — keep it as a **reference**, compare it
against FREEZE-01's claim/fencing when Tier 1 is designed. No change proposed.

### 9. Grouped follow-up folders — ADAPT WITH CAUTION
17 routine rows into 5 folders, 41 units instead of 53, all 53 reviews retained.
Totik mapping: administrative grouping is usable for Totik's own routine
findings (e.g. daily-cycle notes), with the same eligibility rule — never group
a HIGH, disputed, or unknown row, and never present units as work saved.
Low priority; convenience only.

## What Totik does NOT copy

- **The GPOS receiver / documentary replay itself.** GPOS-specific machinery;
  Totik's facets are its own.
- **Same-author fixtures as qualification.** SKG-1's 12/12 fixture and 37/37
  checks establish determinism, not semantic correctness. Totik keeps blind
  re-run with independent expectations; same-author tests stay labelled as
  determinism checks only.
- **Uncalibrated no-peer conservatism.** Routing everything when there is no
  peer is safe but wasteful. Totik calibrates before adopting.

## What Totik offers back

The exchange runs both ways. Blocks GPOS and Strelka can take apart from Totik:
- **Fusion by evidence veto** (one HOLD-with-evidence dissent blocks; 2 PASS +
  1 ABSTAIN passes) — a concrete alternative to majority vote.
- **Reproduce-or-it-didn't-happen discipline**: frozen specimens, SHA-256
  manifests, clean-room re-runs, defect registers that record harness defects
  separately from spec defects.
- **HOLD as a result**, not a failure — an evidenced HOLD is valid observed
  behaviour, and UNKNOWN never authorises blind re-execution.
- **Pre-delivery independent inspection with its own receipt** (the Lee Marvin
  HSU-01 FAIL) — the examiner must fire as a separate isolated execution
  before a freeze, with freeze HOLD if the receipt is missing.

## Status

Workbench note only. The next Totik daily strategic cycle may take one block
(§3, the guard design) as its single opportunity, within its existing bounded
scope. No freeze, run, deployment, or schedule change is authorised by this note.
