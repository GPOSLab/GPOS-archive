# PPF — Pocket Pockin' Finger — v0.1 Seed Checkpoint

Date: 2026-10-01
State: 🟡 ENGINE SEED BUILT / LOCAL SMOKE GREEN / CLOUD ROAD NOT YET ATTACHED

## Purpose
A bounded GPOS build worker for repo/project actions. PPF is intended to reduce manual ZIP/download/device shuffling and to provide one-action build/test/package execution with evidence receipts.

## v0.1 engine
- exact named actions only: `inspect`, `test`, `build`, `package`
- action command is an argv array; `shell=False`
- working directory and artifact paths are constrained inside the selected project root
- timeout hard cap: 900 seconds
- stdout/stderr tail captured as evidence
- output artifacts receive byte size + SHA-256
- JSON receipt written per run

## Smoke proof
Sacrificial project: `PPF Smoke Lamb`
Action: `build`
Result: exit 0
Duration: 862 ms
Artifact: `out/hello.txt`
Artifact bytes: 19
Artifact SHA-256: `5ebcd3338a9a121df31b29fa90f2d8bf38fe32ef86f5c482af3c8897e89ed2ba`
PPF engine SHA-256: `e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b`

## Boundary
This is not a generic remote shell and does not accept arbitrary shell text from chat. It is not yet a cloud worker. GitHub/hosted-runner wiring remains the next proof.

## Reused GPOS bone
PPF intentionally reuses the established Test Finger pattern: bounded target/action, fail-closed boundaries, post-action receipt, artifact evidence, and Owner gate only when genuinely required.

## Next exact action
Attach the seed to a clean private repository/hosted runner and prove one real build end-to-end without Codex, Grandpa, or manual ZIP shuttling.

## CREW FIRED
- Jerry — continuity/duplicate check: no existing PPF/Pocket Coder repo or Library project found.
- Dobby — artifact/evidence handling: engine, README, smoke manifest, artifact and receipt preserved separately; no ZIP created.
- Bone Smuggler — reused Test Finger bounded-action/receipt design instead of inventing a new control philosophy.
- NDT Guy — structural boundary check: no shell=True; no project-root path escape for workdir/artifacts; bounded timeout.
- Marusya — exact current state and next handoff recorded here.

## BONE WATCH
Reusable bone: one named action -> bounded execution -> receipt -> hashed artifact. Candidate for shared GPOS build/test/package routing after cloud proof.
