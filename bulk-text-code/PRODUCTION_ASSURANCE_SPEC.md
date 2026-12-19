# RGC dual-line correctness watch — bounded proof contract

This is a proposed **application of existing GPOS Mission Control and qualified tools**. The local checker is a prototype, not an independent new authority or an installed agent.

## The existing 13 checkpoints

| # | Gate | Evidence to inspect | If missing/conflicting |
|---|---|---|---|
| 01 | RIGHT PROJECT + CURRENT | Distinct Personal and Commercial project IDs; governing CURRENT source/version | HOLD; don't borrow old P2 pulse |
| 02 | OWNER INTENT/AUTHORITY | Latest authorized work order, explicit DON'Ts, frozen scope | HOLD/BLOCK unauthorized mutation |
| 03 | SOURCE PROVENANCE | Exact pre-radio vs later P2/radio lineage with manifest | HOLD ambiguous source |
| 04 | ORIGINAL/LKG PROTECTION | Immutable hash before/after; rollback specimen | BLOCK altered baseline |
| 05 | ISOLATION | Separate package ID, version, signer path, source and output shelf | BLOCK collisions |
| 06 | TOOL/ROAD AUTHORITY | Actual allowed build road; Flypaper check | BLOCK retired/wrong road |
| 07 | CONCRETE CREW EFFECT | Selected relevant tools with actual method receipts | HOLD name-only/tool-not-fired |
| 08 | ALLOWED FILE DELTA | Changed-file list vs exact approved change scope | BLOCK unauthorized changes |
| 09 | BUILD/DEPENDENCY | Real compilation, libVLC version, APK hash, signer verification | HOLD if only prep/static checks |
| 10 | DEVICE/FUNCTION | Install receipt; actual transport/audio/visualizer/regression tests | HOLD build-only claim |
| 11 | RADIO/NETWORK SAFETY | Radio search behaviour, Unicode, dead links, permissions, secure URLs | HOLD untested stream risks |
| 12 | RELEASE + OWNER GATE | Independent challenge/QA, Owner approved freeze/release | BLOCK unauthorized release |
| 13 | HONEST PROGRESS + NON-CHANGES | Marusya checkpoint, freshness, measured % and no collateral changes | HOLD false GREEN or stale event |

## Per-line functional contracts

- **Personal Deluxe:** after historical source/visual recovery, restore earlier sleek controls and real audio-responsive spectrum/waveform. Worldwide radio search comes first; local+online music search and CRT video later. Do not claim visual fidelity until comparison to the actual earlier reference and Owner review. Do not freeze without explicit Owner approval.
- **Commercial Music Only Lab:** preserve separate original/source lineage and original music-only scope. Source ZIP/19-of-19 preparation success **never equals a built APK**. A libVLC build dependency is a HOLD until qualified. Do not transplant radio accidentally.

## Runtime mode distinction

`PRE-ACTION` checks authority and baseline before consequential work. `POST-ACTION` checks actual changed file hash, build logs, functionality and nonchanges. `30-MINUTE AUDIT` observes only the receipts that those gates produce. The 30-minute audit alone cannot prevent a bad action happening just after a scan; pre-action blocking belongs in the authorized execution chain and must be implemented with the right tool permissions.

## Findings

- `BLOCK`: confirmed unauthorized action, protected hash mismatch, wrong package/route, failed critical test, cross-line collision.
- `HOLD_UNVERIFIED`: missing/stale/ambiguous evidence, broken currentness, absent applicable method-effect receipt, remote artifact not independently verified.
- `POLICY_CHECKS_PASS_ONLY`: no structural contradiction in supplied evidence. **Still not proof of real build correctness or authority to release.**
- `NOT_OBSERVABLE`: in future implementation, explicitly report when chat-only actions, real audio quality or original design are not machine-visible. Do not invent an absence-of-Pumpkin claim.

## Qualification gates before unattended activation

1. Recover canonical project CURRENT and issue two distinct source/mission identities with proof, not imaginary names.
2. Link a real safe collector to *both* production sources and verify least-privilege authority. No raw SQL-to-device command route.
3. Recompute actual source/APK digests with an independent reader; do not trust self-reported JSON proof.
4. Test intentionally wrong inputs, including duplicate receipts, altered protected source, forged allowlist/Owner authorization, misreported success and stale input.
5. Verify pre-action gate and independent independent post-action checks at each meaningful build step.
6. Verify existing scheduler health (recent timeouts) and demonstrate several consecutive successful intervals.
7. Prove alert transport reaches Owner when an actual negative test triggers; no claimed notifications based on logs alone.
8. Obtain Owner authorization for any persistent job and assess cost quotas/overage before changes.

No new GPOS tool, gate, worker, database table, account or subscription is required merely to demonstrate this prototype. Future infrastructure changes are separately gated by evidence and explicit Owner approval.
