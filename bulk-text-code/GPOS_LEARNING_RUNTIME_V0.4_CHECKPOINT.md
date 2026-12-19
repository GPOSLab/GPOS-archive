# GPOS LEARNING RUNTIME v0.4 — CHECKPOINT

**Date:** 2026-09-28  
**Status:** 🟢 CREATED / TESTED / PACKAGE-READY; 🟠 GRANDPA INSTALL + WINDOWS REAL-DEVICE PROOF PENDING

## Purpose
v0.4 implements the next physical step of the existing GPOS learning chain: repeated captured evidence can be grouped into auditable **pattern candidates** without becoming lessons or permanent doctrine.

## Runtime chain now implemented
`OBSERVATION -> SIGNAL -> EVIDENCE -> PATTERN CANDIDATE`

Still intentionally downstream / not claimed by v0.4:
`PROOF -> OWNER REVIEW -> REUSABLE KNOWLEDGE`

## New capability
- deterministic repeated-theme mining over v0.3 observation signals;
- minimum evidence + distinct-mission thresholds;
- exact evidence linkage for every proposal;
- contradiction preservation for preference and outcome families;
- pattern statuses `CANDIDATE / REPEATED / STRONG_CANDIDATE / CONFLICTED`;
- review states `PENDING / ACKNOWLEDGED / PARKED / REJECTED`;
- Mission Brief pattern retrieval;
- GUI + CLI inspection/review routes;
- additive schema v4 migration.

## Authority boundary
`ACKNOWLEDGED` means only “worth watching/proving.” It does not create a lesson, approve a rule, change GPOS Core/Bone, or authorize consequential action. Existing Owner gates remain unchanged.

## Crew receipt
- **Dobby:** additive packaging/migration hygiene.
- **Gertruda:** evidence lineage and source provenance retained.
- **Bone Smuggler:** one-off/single-mission repetition rejected; no false treasure promotion.
- **Jerry:** contradiction, migration, export-contract, and auto-promotion attack tests.
- **Chef:** kept the miner small and explainable; no vector DB/model service/new department.
- **Reanimator lens:** v0.3 preserved and extended, not rebuilt.

## Proof
- 34/34 automated tests PASS with warnings treated as errors.
- Actual v0.3 database migrated schema 3 -> 4 with all existing row counts preserved.
- SQLite integrity OK.
- Smoke case produced one repeated pattern across three missions and zero lessons.

## Current recommendation
Build **v0.5 Learning Evaluator** next, then STOP feature expansion for a real-use proving cycle. v0.5 should test whether acknowledged patterns predict outcomes or improve routing; it should not yet self-promote rules.
