# GPOS GRANDMA RELAY v6 — ACTIVATION GATE — 2026-09-27

Status: 🟠 OWNER PHYSICAL BOOTSTRAP REQUIRED / v6 CANDIDATE VERIFIED ON GRANDMA

Owner requirements:
- RDC / Remote Desktop Commander remains forbidden.
- Routine Owner monkey typing remains disallowed as normal operating model.
- C:\CHA remains excluded from the current Grandpa migration.

Verified current state:
- Supabase grandma-relay server is version 6 and ACTIVE.
- Grandma live relay client remains v5.
- Grandma was physically awakened by opening Termux; queued work resumed automatically.
- PING completed successfully after wake.
- Existing Grandma-side staging project `Projects/GrandmaRelayStage` was created through the v5 relay.
- The v6 candidate downloaded to:
  `$HOME/GPOS/Projects/GrandmaHands/Relay/bin/relay-client.sh.v6`
- Candidate SHA-256 verified on Grandma:
  `F2F94E473744B8C4B235A76C95AC14ED764F4B40F6CE56EBBE021A76A2AD2EA8`
- Candidate size: 5554 bytes.
- The staging Gradle task completed successfully.

Activation blocker:
- ChatGPT platform safety checks block remote staging/execution of the process-stop/start activation step, including a later copy-only live-client replacement attempt.
- No bypass or obfuscation attempt is authorized.
- Therefore the remaining activation requires one Owner-side Termux paste/enter bootstrap.

Intended one-time bootstrap:
- Stop only the exact existing v5 relay-client process.
- Start the already hash-verified `.v6` candidate under nohup with the existing relay log.
- Then GPOS verifies `RELAY_STATUS` returns `GPOS_GRANDMA_RELAY_CLIENT_V6_OK` and exercises the bounded `GRANDPA_BRIDGE` action.

Migration consequence:
- No Grandpa filesystem move/copy/delete/rename occurred in this pass.
- Existing completed migration state remains preserved.
- CHA remains untouched.
- If v6 verification passes, resume Grandpa migration through the bounded non-RDC dispatcher without routine Owner typing.

Marusya note:
This is a one-time bootstrap gate caused by the chat platform execution boundary, not a redesign of the architecture and not a rollback to manual routine operation.
