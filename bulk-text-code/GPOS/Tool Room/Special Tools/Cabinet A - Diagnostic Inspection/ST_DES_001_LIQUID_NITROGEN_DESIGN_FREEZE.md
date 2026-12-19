# ST-DES-001 — LIQUID NITROGEN™ DESIGN FREEZE

Status: ACTIVE / OWNER-AUTHORIZED SPECIAL TOOL
Class: Design control / freeze protection
Cabinet: Cabinet A — Diagnostic / Inspection (Design Control drawer)

## Purpose
Prevent an Owner-approved design from drifting while a later work order changes only a named detail.

## Trigger
Owner explicitly says FREEZE, FREEZE DESIGN, or unmistakably declares the current design final/frozen.

## Rule
FREEZE → capture exact approved baseline → mark FROZEN → reject unrequested design drift.

A later narrow change does NOT thaw the baseline.
Example: “Keep everything frozen; empty the basket” = frozen baseline + one authorized delta. Everything else remains frozen.

## Thaw authority
Only an explicit Owner instruction such as THAW DESIGN, REOPEN DESIGN, or an unmistakable equivalent reopens the frozen design.

## Output states
- FROZEN — baseline protected.
- FROZEN + DELTA — only named delta may change.
- THAWED — Owner explicitly reopened design.
- HOLD — baseline or authorized delta is ambiguous.

## Boundaries
- No independent redesign authority.
- No image-generation authority.
- No automatic execution authority.
- Does not convert critique/discussion into permission to modify.
- Preserve deterministic UI geometry where exactness matters.

## Failure condition
Any unrequested change to a frozen element is DESIGN DRIFT → FAIL/HOLD and restore/compare against the frozen baseline before proceeding.

## 2026-10-08 Owner integration decision — UI Forge + TOOL004

Owner explicitly ordered **INTEGRATE**. Keep ST-DES-001 as the Owner-approved design-freeze boundary and connect it to the existing UI Forge M7.1 / TOOL004 design-transplant checks. Owner-approved FROZEN, FROZEN_DELTA and THAWED states remain authoritative; no implicit freeze or thaw. The additive bench gate checks actual JSON design snapshots and exact authorized leaf paths, plus baseline/candidate SHA-256, while TOOL004 protects source/functions and UI Forge checks geometry. The bridge package and verification checkpoint live in `/GPOS/Projects/UI Forge/M7.1/` as `ST_DES_001_UI_FORGE_TOOL004_INTEGRATED_2026-10-08.zip` and `ST_DES_001_UI_FORGE_TOOL004_INTEGRATION_CHECKPOINT_2026-10-08.md`. Node synthetic checks passed; live Android/actual Owner design approval evidence and automatic cross-chat use remain open. No new tool or authority.
