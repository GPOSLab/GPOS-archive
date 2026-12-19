# Generic Runner v0.3 — I13 / CC13 Final

## Group A — Scammer / Chef / Jerry — 9/9 GREEN
- PASS — No shell/network execution imports — []
- PASS — Task command override is blocked — REJECTED/RED
- PASS — Unknown program cannot be smuggled in — REJECTED/HOLD
- PASS — Specialist executes without Runner taking over domain judgment — EXECUTED/YELLOW
- PASS — Chef RED survives Runner unchanged — EXECUTED/RED
- PASS — Runner has no automatic correlation path — absent
- PASS — No pycache/pyc in candidate — clean
- PASS — Exactly one active Registry — one
- PASS — Runner evidence source basenames resolve uniquely — ['win95-runner-v0.3.py', 'WIN95_RUNNER_CATALOG.json', 'WIN95_RUNNER_CONTRACT_v0.3.md', 'WIN95_RUNNER_TASK_SCHEMA_v0.2.json', 'WIN95_RUNNER_RESULT_SCHEMA_v0.2.json']

## Group B — Angry Jury P5 / Angry Jury P3 / WIN95 — 9/9 GREEN
- PASS — v0.16 rollback base still exists — exists
- PASS — Candidate package seal is exact — exact
- PASS — Runner is not present in rollback v0.16 — absent
- PASS — Result hash binds exact output — match
- PASS — Input hash binds exact input — match
- PASS — Task hash binds exact task — match
- PASS — Registry scan has no RED/HOLD/SKIP — {'entries': 37, 'red': 0, 'hold': 0, 'yellow': 8, 'skip': 0, 'green': 29}
- PASS — Execution provenance includes package/registry/catalog — present
- PASS — Candidate package version is 0.17 — 0.17

## Group C — Angry Jury P2 / Maya / Kirill — 9/9 GREEN
- PASS — Specialist RED is not converted to Runner ERROR — EXECUTED/RED
- PASS — Specialist YELLOW is not painted GREEN — YELLOW
- PASS — No fake Runner findings on valid specialist YELLOW — empty
- PASS — Rejected results retain provenance — present
- PASS — Stale evidence produces non-GREEN — HOLD
- PASS — Runner findings preserve code/summary/evidence fields — structured
- PASS — Rejected task returns understandable coded finding — coded
- PASS — Successful execution distinguishes machinery from result — EXECUTED/YELLOW
- PASS — Result schema is structured — v2

## Group D — Koshey / Angry Jury P1 / Marusya — 9/9 GREEN
- PASS — Runner explicitly forbids Ledger modification — forbidden
- PASS — Runner explicitly forbids payout execution — forbidden
- PASS — Governed Apply is excluded from Runner — excluded
- PASS — Unknown program gives HOLD not accidental execution — HOLD
- PASS — Unknown operation gives HOLD not accidental execution — HOLD
- PASS — Caller cannot choose entrypoint — blocked field
- PASS — Task requires identity fields — present
- PASS — Unknown account/program identity fails closed — HOLD
- PASS — Project identity mismatch is RED — RED

## Senior #13 — Professor Farnsworth — 13/13 GREEN
- PASS — Package seal exact — exact
- PASS — Registry scan has zero RED/HOLD/SKIP — {'entries': 37, 'red': 0, 'hold': 0, 'yellow': 8, 'skip': 0, 'green': 29}
- PASS — Runner ACTIVE_VERIFIED — ACTIVE_VERIFIED
- PASS — Runner executable hash bound — match
- PASS — Catalog hash bound — match
- PASS — Contract hash bound — match
- PASS — Task schema hash bound — match
- PASS — Result schema hash bound — match
- PASS — Dependency graph clean — clean
- PASS — False-green regression 13/13 — 13/13
- PASS — I5 5/5 — 5/5
- PASS — Deep 52/52 — 52/52
- PASS — No dangerous execution imports — []

**Final I13/CC13: GREEN**

Personas/Jury are procedural independent lenses, not literal independent human reviewers.