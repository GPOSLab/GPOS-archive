# Marusya v0.3 — I13 / CC13 Final

## Group A — Angry Jury P4 / Scammer / Angry Jury P3 — 9/9 GREEN
- PASS — Angry Jury P4: Correction cannot alter admin role — RED
- PASS — Angry Jury P4: Correction must declare fields — HOLD
- PASS — Angry Jury P4: Correction must respect allowlist — RED
- PASS — Scammer: Wrong-account proof is RED — RED
- PASS — Scammer: Direct ACTIVE->CLOSED is RED — RED
- PASS — Scammer: Mismatched appeal case is RED — RED
- PASS — Angry Jury P3: Consent needs explicit action — HOLD
- PASS — Angry Jury P3: Consent version mismatch is RED — RED
- PASS — Angry Jury P3: Complete consent can be GREEN — GREEN

## Group B — Jenny / Professor Farnsworth / WIN95 — 9/9 GREEN
- PASS — Jenny: Finite six-state model — ['PENDING_VERIFICATION', 'ACTIVE', 'RESTRICTED', 'SUSPENDED', 'DELETION_PENDING', 'CLOSED']
- PASS — Jenny: CLOSED terminal — terminal
- PASS — Jenny: No dynamic state creation in engine — absent
- PASS — Professor Farnsworth: False-GREEN regression 13/13 — 13/13
- PASS — Professor Farnsworth: I5 5/5 — 5/5
- PASS — Professor Farnsworth: Deep 52/52 — 52/52
- PASS — WIN95: Engine output state vocabulary valid — valid
- PASS — WIN95: Engine is deterministic for identical input — deterministic
- PASS — WIN95: Engine imports no network/shell machinery — clean

## Group C — Koshey / Angry Jury P1 / Kirill — 9/9 GREEN
- PASS — Koshey: Financial correction attempt is RED — RED
- PASS — Koshey: Protected financial fields declared — present
- PASS — Koshey: Contract leaves financial authority to Koshey — boundary
- PASS — Angry Jury P1: Unverified account cannot skip to suspended — RED
- PASS — Angry Jury P1: Deletion needs identity/session proof — HOLD
- PASS — Angry Jury P1: Closed account cannot recover — RED
- PASS — Kirill: Normal verification path can be GREEN — GREEN
- PASS — Kirill: Normal recovery initiation can be GREEN — GREEN
- PASS — Kirill: Normal account correction can be GREEN — GREEN

## Group D — Angry Jury P5 / Chef / Angry Jury P2 — 9/9 GREEN
- PASS — Angry Jury P5: Appeal requires case ref — HOLD
- PASS — Angry Jury P5: Appeal only from restricted/suspended — RED
- PASS — Angry Jury P5: Valid suspended appeal can be GREEN — GREEN
- PASS — Chef: Marusya outputs Chef findings — 1
- PASS — Chef: RED finding keeps root cause — present
- PASS — Chef: RED finding keeps request evidence — present
- PASS — Angry Jury P2: Restriction requires patron notice — HOLD
- PASS — Angry Jury P2: Restriction requires appeal path — HOLD
- PASS — Angry Jury P2: Restriction can resolve back ACTIVE — GREEN

## Senior #13 — Tom — 13/13 GREEN
- PASS — Account ref is required — blocked
- PASS — State proof subject must match account — RED
- PASS — State proof asserted state must match — RED
- PASS — Verification requires email proof — HOLD
- PASS — Deletion requires identity/session proof — HOLD
- PASS — Closure requires session revocation — HOLD
- PASS — Recovery requires channel — HOLD
- PASS — Closed recovery blocked — RED
- PASS — Wrong-account workflow proof blocked — RED
- PASS — Admin role correction blocked — RED
- PASS — Marusya never authenticates sessions — boundary
- PASS — Marusya never modifies Auth/RLS — boundary
- PASS — Marusya never suspends/restricts/closes real account — boundary

**Final I13/CC13: GREEN**