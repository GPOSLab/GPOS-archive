# PPF — Pocket Pockin' Finger

PPF is a bounded GPOS build worker. It does not accept arbitrary shell text from chat. It performs one named action from a project-owned `.ppf.json` manifest and returns a receipt.

## v0.1 goals
- exact named actions only: `inspect`, `test`, `build`, `package`
- `shell=False`; command is an argument array
- project-relative working directories and artifact paths only
- timeout cap
- stdout/stderr evidence capture
- SHA-256 for produced artifacts
- one JSON receipt per run

## Current state
Engine seed only. Cloud/GitHub wiring is not yet attached. The next proof is to place this worker in a clean repo and run one real build through a hosted runner.
