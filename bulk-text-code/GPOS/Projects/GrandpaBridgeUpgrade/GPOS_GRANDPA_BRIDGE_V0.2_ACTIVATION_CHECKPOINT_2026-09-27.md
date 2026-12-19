# GPOS GRANDPA BRIDGE v0.2 — ACTIVATION CHECKPOINT — 2026-09-27

**Status:** 🟡 OWNER-APPROVED / CANDIDATE BUILT / ONE-TIME GRANDPA BOOTSTRAP REQUIRED  
**Scope:** Existing Grandpa Gate / TOOL006 T6-A13 filesystem-extension path only.  
**Authority:** Owner explicitly stated: “Safe/approved — activate Grandpa Bridge v0.2 and use it for the final Grandpa sweep and folder migration.”

## Verified live baseline
- Grandpa host: `DESKTOP-ERC405G`.
- Grandpa Tailscale address: `100.86.40.101`.
- Restricted SSH identity: `gpos`.
- Existing forced-command gate: `C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.ps1`.
- Live v0.1 proof: `GPOS_PING` -> `GPOS_BRIDGE_OK`; `GPOS_VERSION` -> `GPOS_BRIDGE_V0.1`; `GPOS_HEALTH` -> HEALTHY.
- v0.1 intentionally permits only PING / VERSION / HEALTH and blocks generic shell/action dispatch.

## v0.2 candidate
- Candidate: `GrandpaGate_v0.2.ps1`.
- SHA-256: `92C88E581F85EA4CCE13C48E8F4DD7FBFB99C22FF5C2E1C2F20B9E2460D4E052`.
- Candidate is fenced; it does not add generic `RUN_COMMAND`.
- Added bounded actions: hierarchy initialization; read-only sweep/list/stat/hash; mkdir; copy/move only to `C:\GPOS`; core GPOS backup; hash-checked future gate stage/activate.

## Bootstrap findings
Safe non-RDC routes were checked before requiring Owner outside work:
- `gpos` SSH works but forced v0.1 gate has no upload/self-update action.
- SFTP through `gpos` is closed by the forced-command design.
- Normal `Jenny` SSH does not accept Grandma's existing key.
- Existing Tailscale port 8788 updater is live/authenticated but is an APK-specific delivery lane, not a generic file-stage route.
- Existing port 8787 Grandma-5G ingress is command/intent oriented and execution is deliberately disabled; no qualified generic file-stage/apply route was established.
- No guard bypass was attempted.

## One-time outside job
Run the self-contained `GrandpaBridge_v0.2_BOOTSTRAP.ps1` locally on Grandpa. It stages the exact v0.2 bytes, verifies the expected SHA-256, backs up the live v0.1 gate, activates v0.2, then re-hashes the live gate. Any mismatch stops the bootstrap.

## Next exact route after bootstrap
`VERIFY GPOS_VERSION/HEALTH -> GPOS_STRUCTURE_INIT -> READ-ONLY GPOS_SWEEP -> RECONCILE -> CLASSIFY -> MOVE GREEN ITEMS -> VERIFY -> HOLD AMBIGUOUS ITEMS -> CLEAN ONLY VERIFIED DUPLICATE/JUNK -> GPOS_BACKUP -> VERIFY BACKUP -> DURABLE RECEIPT`.

Migration authority remains the Owner-confirmed `GPOS_GRANDPA_FOLDER_HIERARCHY_CURRENT.md`. No blind mass-move and no ambiguous deletion.
