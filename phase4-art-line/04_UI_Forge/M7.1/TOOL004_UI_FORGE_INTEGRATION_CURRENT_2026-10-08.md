# UI Forge M7.1 + TOOL004 — additive integration checkpoint
Date: 2026-10-08
Owner decision: KEEP TOOL004; integrate its protective gate with UI Forge.
Implementation scope: additive Node bench/CI gate; canonical M7.1 engine, CLI, profiles and existing assets stay byte-for-byte untouched.

## What is implemented
- `m7_tool004_gate.js` invokes the existing UI Forge M7.1 `qualify` engine, then applies TOOL004 protection checks to a separate evidence receipt. The combined outcome is never greener than either component.
- `m7_tool004_cli.js` runs both checks and writes a machine-readable, separately layered JSON receipt.
- `tool004_receipt_template.json` is intentionally incomplete/UNKNOWN. It MUST NOT yield GREEN without project evidence.
- `test_m7_tool004.js` verifies the bridge against the existing M7.1 Reminder region fixture and deliberately synthetic source/logic/device receipts.

## Safe workflow
`SOURCE IDENTITY → LKG SNAPSHOT → FROZEN DESIGN + ALLOWED DELTA → UI FORGE GEOMETRY → PROTECTED LOGIC HASH COMPARISON → REGRESSION → DEVICE LAYERS WHEN RELEASE → OWNER ACCEPTANCE WHEN RELEASE`

Run where Node is available, from the M7.1 source shelf:
`node m7_tool004_cli.js regions.json tool004_receipt.json [profiles.json] [report.json]`

Statuses:
- GREEN: only the evidenced stage, not proof of later deployment phases.
- YELLOW: unknown/missing evidence, incomplete coverage, unverified regression/install. HOLD stage promotion.
- RED: unauthorized changed file, protected logic fingerprint mismatch, failed regression/device layer, or UI Forge hard failure.
- Exit 0=GREEN, 75=YELLOW, 70=RED, 64=usage, 65=parse/runtime error.

## Preserved boundaries
- Do not alter canonical M7.1 engine/source merely to integrate TOOL004.
- Do not alter Reminder, Retro Grand Console, CHA, or active Commercial Designer source, signing, design, or permissions.
- TOOL004's old Reminder-specific 13-accessory pack remains intact; the bridge extracts only generalizable checks. No automatic assumption of transferable functional regression cases.
- This does not establish a direct in-app/UI Forge Android integration, nor active runtime validation, phone installation or universal maturity of TOOL004.
- Independent app relationship reports currently conflict: 2026-10-07 Commercial Designer CURRENT describes embedded UI Forge, while the GitHub branch README describes separate packages and a handoff. Reconcile current actual app source before attempting runtime wiring.
- Real protected file before/after digests and device receipts must come from the target project's existing build/test machinery, not invented values.
- No new runner, paid service, app identity, library authority or approval gate is created.

## Actual evidence
- Synthetic local Node tests: 9/9 PASS on 2026-10-08. These only establish bridge behavior, not project readiness.
- Canonical M7.1 core files unchanged by this operation.
- Runtime Android wiring: NOT TESTED.
- Device functional regression: NOT TESTED.

## Next gate
On the next authorized normal UI Forge/Commercial Designer app integration mission, identify the actual current source, bridge this existing gate into the app's qualifying workflow, provide real target-specific source hashes, authorized deltas, core logic fingerprints, regression cases and install/function receipts, and retest on the real device. Do not interrupt separately active project builds.

MARUSYA DELTA: TOOL004 KEEP + UI Forge integration is Owner-authorized; additive bench/CI implementation completed and recorded here; runtime integration and real-app proof remain open. TOOL003 stewardship remains with Marusya.
BONE WATCH: Existing safeguards reused; no new numbered tool or Bone created.
