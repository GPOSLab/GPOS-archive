# F1 → GRANDMA 5G v0.6 AUTH BRIDGE — CURRENT — 2026-10-04

**Status:** 🟡 BUILT / FAIL-CLOSED / LIVE AUTH PROOF PENDING

## Current production road
`F1 / ChatGPT → grandma-relay Edge v46 → Grandma Relay50 fixed courier → Grandma 5G ingress :8787 → Action Worker v0.6 → CHA`

GrandpaGate is retired from normal production. RDC remains forbidden. No generic shell and no external image generator fallback.

## Built and verified
- Supabase `grandma-relay` Edge Function v46 ACTIVE.
- Existing `/poll` and `/receipt` preserved.
- Added authenticated `/f1-v06/packet` and `/f1-v06/receipt`.
- Relay50 runtime marker: `GPOS_GRANDMA_RELAY_CLIENT_V50_F1_V06_COURIER`.
- Relay50 bytes: 23,363.
- Relay50 SHA-256: `76244677149b199798ac457ee4c0f5d19aa0ef7a3dd1a7d9083c8e74be1aeccd`.
- Relay49 CHA Briefer preserved as predecessor/rollback specimen.
- Relay50 adds one fixed action only: `F1_V06_DELIVER|<dispatch-uuid>`.
- Server tables: `factory_f1_v06_bridge_config`, `factory_f1_v06_allowed_intents`, `factory_f1_v06_dispatch`, `factory_f1_v06_receipts`.
- Signer RPC: `f1_v06_claim_packet(uuid,text)`.
- Result RPC: `f1_v06_record_result(uuid,text,integer,text)`.
- Negative self-test: `F1_V06_FAIL_CLOSED_GREEN`.

## Gate state
- candidate credential fingerprint: `e1053b87d0b53f1f55bf58cb950aba4650903fe577ef07f1f4990e9525a2be6c` (fingerprint only)
- credential verified: false
- bridge enabled: false
- qualification dispatch: `7b44e91d-a1b0-40c5-b705-960adf3a04c8`, `PING`, `probe_ready`
- CHA Brewery dispatch: `c01598a0-815e-482c-93e8-ce408b717976`, `hold_credential`
- F1 job: `106c5ded-583b-4782-b369-99c4cdadcbd3`, HOLD reason `F1_V06_LIVE_AUTH_PROOF_PENDING`

## Current external blockers
1. Grandma phone/Tailscale recovery proved the phone side GREEN, but target `100.86.40.101:8787` still timed out.
2. Windows Lifeboat last heartbeat is Oct. 1; fresh STATUS was unclaimed.
3. Final bounded delivery staging was blocked by the ChatGPT platform safety layer before reaching Grandma. No bypass was attempted.

## Exact resume
1. Prove `100.86.40.101:8787/health` reachable.
2. Preserve Relay50 + Edge v46.
3. Submit existing qualification dispatch through Relay50 if platform permits.
4. `2xx` → automatic credential verification + bridge enable + held-job release.
5. `401/403` → automatic bridge disable/auth rejection.
6. timeout/5xx → retryable, no state corruption.
7. Only after proof continue the preserved CHA Brewery job.

## 2026-10-04 13:53 UTC — LIVE PC/INGRESS RECHECK
- Grandma network probe reached `100.86.40.101` successfully (~35 ms).
- Direct bounded health probe to `http://100.86.40.101:8787/health` returned HTTP 200.
- Health body reported protocol `gpos-grandma5g/0.1`, status `READY`, authentication `ENABLED`, execution `DISABLED`, terminalStatus `AVAILABLE`.
- Therefore the previous external blocker "target unreachable" is cleared.
- Credential proof is still pending. A fresh signed-PING proof attempt from ChatGPT was blocked by the platform safety layer before execution; no bypass or alternate delivery was attempted.
- Bridge remains `credential_verified=false`, `enabled=false`.
- Preserved CHA Brewery dispatch remains `hold_credential`.
- Do not rebuild Relay50/Edge v46 and do not resurrect GrandpaGate. Resume only from the existing qualification dispatch when a permitted live auth-proof path is available.
