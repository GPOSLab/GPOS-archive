# GPOS Grandpa Bridge / RDC quota independence — Step 1 receipt

Date: 2026-10-14 (America/Toronto)
Mode: READ-ONLY recovery and appraisal. NO Grandpa remote commands, installation, service start, cloud write, or RDC tool usage.

## Evidence-backed discoveries

1. Google Drive `GPOS_FACTORY_F1_CURRENT_2026-10-03.md`: Grandpa Bridge v1.10.21 restored after a temporary F1 wrapper; Worker #001 on Grandpa had completed a hash-checked Organ-003 job and post-restore 14/14 regression. This is historical evidence only. Historical record lists wrapper SHA-256 `25EC88DBFD0C4C9F6F759FAE2BD1C7BADCA5CAB3E0D21EFF68978577E22B3F70` and base SHA-256 `A10FAC1C98AD767F9DFA810B75B9CEEA8E66703B5928410A753425D2C97DD2FD`. These must not be equated to the local `GrandpaGate.ps1` hash without verification.
2. Supabase `GPOS Grandma Relay` / `factory_f1_workers`: `worker-001-grandpa` status `offline`, last heartbeat 2026-10-04T20:30:02Z; probe RED 2026-10-07T17:13:34Z. `worker-002-action-v06` heartbeat 2026-10-14T15:08:17Z, but its freshness timeout is 180 seconds; status string alone is not online proof.
3. Supabase `lifeboat_devices`: Grandpa Lifeboat last heartbeat 2026-10-01T04:53:58Z, agent reported v0.1.8. Released v0.1.10 stable in cloud is not proven installed.
4. Supabase `factory_f1_v06_bridge_config`: `primary` bridge disabled, credential unverified, source `grandma_pairing_current`. Grandma-based pairing is an invalid recovery assumption after Grandma loss.
5. Historical GPOS nervous system records identify read-only check target `C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.ps1`, services `sshd` and `Tailscale`; no recent live proof.
6. Historical GPOS Source Ferry prototype: 23/23 offline tests but Windows field test outstanding. Candidate to reuse, not a live replacement.
7. GitHub `GPOSLab`: repository list did not show a standalone RDC replacement source repository. This does not rule out local-only source.

## Current judgment

GREEN: Historical Grandpa Bridge/F1 job transport and receipts were functional on 2026-10-03.
YELLOW: Recover reusable capabilities and audit without building competing systems.
ORANGE: Grandpa link/heartbeat is stale and current reachability unverified.
RED: v0.6 Grandma pairing as a current connection path.
PURPLE: Any activation, service start, credential rotation, file move, installation, remote command, or paid host requires specific Owner approval.

## Preflight artifact

`GPOS_Grandpa_Bridge_Preflight_READONLY.cmd` is an offline, read-only CMD script. It prints computer/Windows version, checks known folders, hashes existing GrandpaGate.ps1, queries `sshd` and `Tailscale` services, looks up binaries, and reads names of GPOS-related scheduled tasks. It does NOT print config contents, start services, alter settings, or write reports. Static audit passed; **no Windows execution has been verified**.

## Next verification gate

Owner opens/downloads `.cmd` on Grandpa and runs locally without Administrator privilege. Owner returns only a screenshot of the non-secret output. Do not share passwords, pairing tokens, service-role keys, or full configuration files. Evaluate `GrandpaGate.ps1` identity against established hashes only after clarifying which original artifact each hash covers; then determine whether file lane (SSH/SFTP, local/direct) and control lane (bounded existing F1/Lifeboat) can be restored at zero recurring cost.

## Reuse / learning candidates

1. GPOS Source Ferry and F1 transfer receipts are candidates for the file lane.
2. Heartbeat freshness trumps database `status=online`.
3. Lost-Grandma pairing must not silently survive as a current dependency.

Continuity: This receipt was created in the working container only and has **not** been written into any canonical CURRENT home or cloud source.
