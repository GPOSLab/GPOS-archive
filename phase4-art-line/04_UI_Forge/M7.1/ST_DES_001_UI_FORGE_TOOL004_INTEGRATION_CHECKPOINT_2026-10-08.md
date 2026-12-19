# ST-DES-001 Liquid Nitrogen + UI Forge M7.1 + TOOL004 — Integration checkpoint

Date: 2026-10-08
Owner instruction: **INTEGRATE** Liquid Nitrogen into the existing UI Forge and TOOL004 workflow.
Disposition: **KEEP + INTEGRATE**; implementation level: **additive Node bench/CI source bridge, SYNTHETIC TEST GREEN; no live Android integration proof.**

## Actual implementation
- `st_des_001_freeze_gate.js` is the read-only exact-path design-diff inspection layer. It checks explicit Owner freeze/delta/thaw approval evidence fields, the canonical baseline ID, reproducible SHA-256 of both supplied JSON design snapshots, and unapproved drift. It never writes designs or generates images.
- `m7_tool004_liquid_nitrogen_gate.js` composes **the existing** `m7_tool004_gate.js` bridge (which already wraps **the existing** `m7_gate_engine.js`) with ST-DES-001. Combined verdict cannot be greener than any individual gate.
- `m7_tool004_liquid_nitrogen_cli.js` emits separately labeled UI Forge, TOOL004, and LIQUID NITROGEN results. `freeze_contract_template.json` defaults to UNKNOWN/false and cannot pass by accident.
- `test_m7_tool004_liquid_nitrogen.js` exercises permitted changes, unintended drift, explicit freeze/thaw boundaries, tampered digests, and unknown evidence. Prior `test_m7_tool004.js` remains unchanged.
- `ST_DES_001_UI_FORGE_TOOL004_INTEGRATED_2026-10-08.zip` packages the new bridge plus unmodified M7.1/TOOL004 bench dependencies and fixture for portable natural use. Existing originals stay in their canonical locations unchanged.

## Scope-specific rule
Liquid Nitrogen activates for an **Owner-frozen approved visual baseline**, not every unfinished draft. Required procedure:
`OWNER FREEZE / VERIFIED BASELINE → CANONICAL BASELINE SNAPSHOT + SHA-256 → OWNER AUTHORIZED EXACT DELTA (IF ANY) → UI FORGE VISUAL/TOUCH/ROUTE CHECK → ST-DES-001 ACTUAL DESIGN DIFF → TOOL004 SOURCE/FUNCTION PROTECTION + REGRESSION → TOOL002 DEVICE READINESS WHEN APPLICABLE → RECEIPT / OWNER ACCEPTANCE`.

- **FROZEN:** exact design snapshot must remain the same; any change = RED.
- **FROZEN_DELTA:** changed leaf JSON Pointer paths must match specifically authorized paths; changes outside them = RED. A broad parent path is **not** a blanket subtree permit.
- **THAWED:** only explicit Owner thaw evidence permits a broader design change; no implicit thaw from a narrow change request.
- Missing/ambiguous approval or baseline evidence => YELLOW/HOLD; hashes inconsistent with supplied JSON => RED.
- The evidence fields are **claims within a supplied receipt**, not cryptographic proof that the Owner truly approved the baseline or that a real app rendered it; independent provenance remains necessary on live projects.
- A freeze of design appearance does not freeze working behavior or permit code modifications. TOOL004/TOOL002 retain those distinct protections.

## Usage (Node bench/CI; no standalone phone promise)
Run from an M7.1 source shelf with existing dependencies beside the new files:
`node m7_tool004_liquid_nitrogen_cli.js regions.json tool004_receipt.json freeze_contract.json baseline_design.json candidate_design.json [profiles.json] [report.json]`

Run tests:
`node test_m7_tool004.js && node test_m7_tool004_liquid_nitrogen.js`

## Proof / boundary
- Prior TOOL004 bridge tests: **9/9 PASS** synthetic.
- New Liquid Nitrogen integration tests: **15/15 PASS** synthetic.
- **No real Owner design approval was simulated as a real authorization**; tests used deliberately labeled synthetic evidence.
- Actual CHA, Commercial Designer, Retro Grand Console, Reminder APK installations, on-device runtime, and remote chat auto-activation: **NOT TESTED** by this task.
- Canonical source engine, original TOOL004 bridge ZIP, project source, signing identities, permissions, approved visuals, and active builds: **UNCHANGED**.
- No new numbered tool, runtime subscription, server, persistent service, authority or paid provider.

## Next natural evidence
At an Owner-authorized actual UI Forge + TOOL004 design transplant, retrieve exact current project source and Owner-approved baseline, capture real source/design hashes and authorized delta, connect this existing stage to the appropriate native build/CI route, check regression and device behaviour, and receive Owner acceptance. No guessing the canonical version when app architecture records conflict.

MARUSYA DELTA: Owner KEEP + INTEGRATE, additive bench implementation tested; Android runtime wiring OPEN, no current app changes authorized.
BONE WATCH: Existing Special Tool integrated with previously recorded guards; no independent Bone or Core promotion.
