# Maya v0.3 — I13 / CC13 Final

## Group A — Jenny / Scammer / Angry Jury P4 — 9/9 GREEN
- PASS — Jenny: Finite case model has no dynamic state creation — absent
- PASS — Jenny: All transition targets are declared — valid
- PASS — Jenny: Maya does not own database mutation — forbidden
- PASS — Scammer: Wrong project is RED — RED
- PASS — Scammer: Cross-account proof is RED — RED
- PASS — Scammer: Explicit contradiction is RED — RED
- PASS — Angry Jury P4: Payout evidence must bind exact payout — RED
- PASS — Angry Jury P4: Financial resolution requires decision ref — HOLD
- PASS — Angry Jury P4: Financial escalation must target Koshey — ['Koshey']

## Group B — Kirill / Angry Jury P5 / Angry Jury P1 — 9/9 GREEN
- PASS — Kirill: General-support normal path can start GREEN — GREEN
- PASS — Kirill: Support result names reviewers — ['Maya', 'Jerry', 'Kirill']
- PASS — Kirill: Implementation is visibly read-only — False
- PASS — Angry Jury P5: State/type proof IDs required — HOLD
- PASS — Angry Jury P5: Global evidence reuse is RED — RED
- PASS — Angry Jury P5: Maya never approves release — forbidden
- PASS — Angry Jury P1: OPEN cannot jump directly to RESOLVED — RED
- PASS — Angry Jury P1: RESOLVED can close only with evidence — blocked
- PASS — Angry Jury P1: CLOSED may reopen only to review path — RED

## Group C — Koshey / Tom / Chef — 9/9 GREEN
- PASS — Koshey: Missing-Pints intake can prove GREEN — GREEN
- PASS — Koshey: Maya cannot self-authorize Missing Pints — RED
- PASS — Koshey: Koshey decision can resolve financial case — GREEN
- PASS — Tom: Recovery intake can prove GREEN — GREEN
- PASS — Tom: Maya cannot self-authorize recovery — RED
- PASS — Tom: Maya contract leaves Auth/session to Tom — boundary
- PASS — Chef: Maya emits Chef findings on failures — 1
- PASS — Chef: Chef findings retain root-cause key — present
- PASS — Chef: Chef findings retain evidence refs — present

## Group D — Angry Jury P2 / Marusya / Angry Jury P3 — 9/9 GREEN
- PASS — Angry Jury P2: Waiting request needs actual requested items — HOLD
- PASS — Angry Jury P2: Patron response needs semantic summary — HOLD
- PASS — Angry Jury P2: Closure needs patron-visible closure message — blocked
- PASS — Marusya: Appeal authority belongs to Marusya — ['Marusya']
- PASS — Marusya: Recovery authority allows Tom/Marusya — ['Tom', 'Marusya']
- PASS — Marusya: Maya contract leaves account lifecycle to Marusya — boundary
- PASS — Angry Jury P3: Recovery wrong channel binding is RED — RED
- PASS — Angry Jury P3: Appeal wrong account-case ref is RED — RED
- PASS — Angry Jury P3: Specialist response from wrong domain is RED — RED

## Senior #13 — Professor Farnsworth — 13/13
- PASS — Five case types only — 5
- PASS — Six case states only — 6
- PASS — Every transition target declared — valid
- PASS — Every case type has resolution authority — complete
- PASS — Every case type has escalation target policy — complete
- PASS — Specialist cases require decision refs — 4
- PASS — False-GREEN 13/13 — 13/13
- PASS — I5 5/5 — 5/5
- PASS — Deep 52/52 — 52/52
- PASS — No dangerous execution imports — ['__future__', 'argparse', 'typing']
- PASS — Financial authority remains Koshey-only — Koshey
- PASS — Account appeal authority remains Marusya-only — Marusya
- PASS — Implementation remains read/report only — False

**Final I13/CC13: GREEN**