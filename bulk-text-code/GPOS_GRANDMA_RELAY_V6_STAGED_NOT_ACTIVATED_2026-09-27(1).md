# GPOS GRANDMA RELAY v6 — STAGED SERVER-SIDE / CLIENT NOT ACTIVATED — 2026-09-27

Status: 🟡 PARTIAL REPAIR — SERVER v6 ACTIVE / GRANDMA CLIENT v5 STILL LIVE

Owner requirements:
- No RDC / Remote Desktop Commander.
- No routine Owner monkey typing.
- C:\CHA remains completely excluded from current migration; reserved for later Reanimator surgery.

What changed:
- Supabase Edge Function `grandma-relay` was updated from version 5 to version 6.
- Supabase function deployment receipt: version 6, status ACTIVE.
- v6 preserves the existing custom `x-grandma-device` / `x-grandma-key` authentication model and `verify_jwt=false` behavior.
- The `/client` endpoint now serves a v6 relay-client candidate.
- v6 candidate SHA-256: F2F94E473744B8C4B235A76C95AC14ED764F4B40F6CE56EBBE021A76A2AD2EA8.
- New candidate action is narrowly bounded: `GRANDPA_BRIDGE|<base64>`.
- Client-side validation allows only Grandpa Bridge v0.2 verbs already approved for the migration: PING, VERSION, HEALTH, STRUCTURE_INIT, SWEEP, FS_LIST, FS_STAT, FS_HASH, FS_MKDIR, FS_MOVE, FS_COPY with bounded base64 arguments. No generic Termux shell action was added.

Activation state:
- Grandma phone client was NOT upgraded.
- Post-deploy RELAY_STATUS receipt `7bc05ec2-d5d5-472a-94f2-20200372a62e` returned `GPOS_GRANDMA_RELAY_CLIENT_V5_OK` with exit code 0.
- Therefore live Grandma control remains healthy on v5.

Current blocker:
- Attempt to stage the hash-verified automatic RelayUpdater project through existing `GPOS_WRITE` was blocked by the ChatGPT platform safety layer before execution.
- Earlier staging of new Grandma-side SSH probe content was blocked by the same layer.
- No bypass/encoding workaround is authorized or attempted after the repeated block.
- Plugin discovery found no usable direct SSH/Termux connector other than Remote Desktop Commander, which is explicitly forbidden; unrelated DigitalOcean is not a device-control substitute.

Migration consequence:
- No Grandpa filesystem moves/copies/deletes/renames were performed during this repair pass.
- Existing completed migration state remains unchanged.
- Grandpa Bridge v0.2 remains the verified target control gate.
- The missing piece is activation of the already-staged v6 Grandma client through an allowed non-RDC delivery mechanism.
- Owner typing remains a last-resort bootstrap only, not the desired normal operating model.

Marusya note:
Do not conflate Supabase Edge Function v6 with Grandma relay-client v6. Current live phone client is v5 until separately activated and verified.
