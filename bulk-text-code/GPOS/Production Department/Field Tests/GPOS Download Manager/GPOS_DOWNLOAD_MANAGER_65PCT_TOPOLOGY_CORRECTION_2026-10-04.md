# GPOS DOWNLOAD MANAGER — 65% TOPOLOGY CORRECTION — 2026-10-04

Status: 🟡 DESIGN RC1 GREEN / SOURCE TRANSPLANT WAITING ON CURRENT F1 AUTH ROAD, NOT GRANDPA HEARTBEAT

## Correction
The earlier Download Manager checkpoint incorrectly treated Grandpa heartbeat / GrandpaGate / SSH recovery as the prerequisite.

Current canonical override:
`F1 / ChatGPT → grandma-relay Edge v46 → Grandma Relay50 fixed courier → Grandma 5G ingress :8787 → Action Worker v0.6 → production machinery`

GrandpaGate is retired from normal production. RDC remains forbidden.

## Current live state
- PC/Tailscale target `100.86.40.101` is reachable.
- `http://100.86.40.101:8787/health` returned HTTP 200.
- Ingress reports protocol `gpos-grandma5g/0.1`, status `READY`, authentication `ENABLED`, terminalStatus `AVAILABLE`.
- F1 v0.6 credential proof is still pending.
- `credential_verified=false`.
- bridge `enabled=false`.
- Action execution remains fail-closed until live signed authentication proof succeeds.
- Do not wait for or rebuild Grandpa heartbeat/GrandpaGate.

## Download Manager next route
1. Finish the existing F1 v0.6 signed PING/auth qualification through the permitted current road.
2. Confirm the Action Worker has a bounded read-only intent capable of source-tree inventory for:
   `C:\GPOS\Projects\STANDALONE\GPOS Download Manager`
3. If that intent already exists, use it.
4. If it does not exist, add the smallest project-specific read-only source-inventory intent through the current Grandma 5G/Action Worker architecture; do not resurrect GrandpaGate or generic shell.
5. Recover original source/build/package/signing identity.
6. Preserve engine/resolver/queue/browser-session logic.
7. Transplant Design RC1 UI/resources.
8. Build, regression-test, UI-qualify, final-gate, stage installer, runtime-proof.

## Hard rule
ROAD FAIL → repair or extend the CURRENT production road.
Do not regress to retired topology.
