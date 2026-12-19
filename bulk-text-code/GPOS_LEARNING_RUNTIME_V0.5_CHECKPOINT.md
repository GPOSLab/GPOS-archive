# GPOS Learning Runtime v0.5 — Checkpoint

**Date:** 2026-09-28  
**State:** 🟢 CREATED / TESTED / PACKAGE-READY; 🟡 FIELD PROOF PENDING

## Mission
Implement the existing GPOS evidence-first learning route through prospective proof: repeated patterns must be tested on genuinely new missions before being treated as strong evidence.

## What v0.5 adds
- Prospective `pattern_trials` linked to a pattern and a new mission key.
- Explicit prediction/hypothesis, result score, outcome text, and source references.
- Holdout protection: mining missions cannot prove their own pattern.
- Separate evaluation counts and predictive confidence.
- Evaluation states: `UNTESTED`, `TESTING`, `SUPPORTED`, `STRONG_EVIDENCE`, `MIXED`, `WEAKENED`.
- Learning Evaluator GUI tab and CLI controls.
- Mission Brief evaluation visibility.
- Additive schema v4 -> v5 migration.

## Hard authority boundary
Evaluation changes evidence state only. It never creates a lesson, approves a lesson, changes Owner authority, or promotes GPOS doctrine.

## Crew receipt
- **Dobby:** additive package/migration hygiene and clean deliverable structure.
- **Gertruda:** preserved training evidence, trial provenance, mission keys, outcomes, and source refs.
- **Bone Smuggler:** enforced the distinction between repeated pattern and prospectively useful pattern; rejected recycled evidence as false treasure.
- **Jerry:** attacked leakage, duplicate trials, neutral-confidence inflation, failure behavior, migration, export, and resource cleanup.
- **Chef:** kept frequency confidence, predictive confidence, patterns, trials, and lessons as separate layers instead of merging them into one opaque score.
- **Reanimator lens:** v0.4 was upgraded in place conceptually; no rebuild-from-zero and no deliberate data discard.

## Proof
- Automated tests: **44/44 PASS** with warnings as errors.
- Actual v0.4-generated DB -> v0.5 migration: PASS.
- Five unseen prospective successes -> `STRONG_EVIDENCE`: PASS.
- SQLite integrity: PASS (`ok`).
- Evaluator auto-lesson count: PASS (`0`).
- Python compile: PASS.
- Clean CLI DB initialization: PASS.

## Truth-state ladder
- PROPOSED: ✅
- CREATED: ✅
- TESTED: ✅
- PACKAGE VERIFIED: ✅ (37-file manifest + clean ZIP checksum verification)
- GRANDPA INSTALLED: ❌
- WINDOWS REAL-DEVICE VERIFIED: ❌
- `.EXE` BUILT: ❌
- GRANDMA 5G FIELD LOOP VERIFIED: ❌

## Next route
**STOP major feature expansion after v0.5.** Install/field-test the runtime when the Grandpa route is available. Let observed failures or missing mechanisms earn any v0.6 rather than designing it speculatively.
