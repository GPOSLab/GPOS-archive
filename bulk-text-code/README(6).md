# GPOS Agent Core v0.1 — SIMULATION CHECKPOINT

**Status:** TECHNICAL PROTOTYPE ONLY; not a Diablo bot, not a general-purpose desktop executor, not production-ready.

## My English
We built the reusable *shape* of an agent: **observe → choose → safety-check → act → verify → record**. A tiny simulated dungeon proves this loop runs. No files belonging to Diablo II, GPOS production machinery, Universal Finger, or any user's computer are read or changed.

## Quick start
Requires only **Python 3.10+** on a test machine (not a requirement to install anything on Grandpa yet).

From this folder:

```bash
python -m unittest discover -s tests -v
python demo.py
```

The demo prints an action trace and writes `evidence/demo_receipts.jsonl` to this folder.

An independent non-game application simulation is also tested in `tests/test_non_game_port.py`; it demonstrates a second adapter using the same engine, **not** real-world software compatibility.

## Exact scope
- `agent_core/contracts.py` — observation/action/adapter/strategy interfaces.
- `agent_core/strategy.py` — example **deterministic local** escort-and-defend policy. **No live ChatGPT/LLM connection**.
- `agent_core/engine.py` — finite step budget, action allowlist, stale observation check, stop gate, legal-action check, acknowledgement check, SHA-256 digests and JSONL receipts.
- `adapters/sandbox.py` — tiny turn-based simulation environment. **Not Diablo II**, and does not prove real-time performance.
- `adapters/form_sandbox.py` — unrelated simulated form tester using the **same core**, without any real browser, accounts, email, or network.
- `tests/` — positive and adversarial automated tests.

## Safety and limits
1. Offline: standard-library Python only; no network access, subscriptions, remote execution, credentials, shell commands or general Windows automation.
2. No generic command dispatch: the sample adapter accepts only `wait`, adjacent `move`, adjacent `attack`, and `drink_potion`.
3. `Engine` checks explicit allowlist and adapter legality, and halts on invalid/stale/failed actions.
4. Revision acknowledgement is **not proof of desired real-world effect**. A future live adapter must provide semantic confirmation of effects, ambiguity handling, safe retry/idempotency and disconnection stops.
5. Kill switch is a callback checked before every act. In this *synchronous* simulation, it is not a hard real-time interrupt; future driver needs an out-of-band emergency stop.
6. The strategy controls only a simulation. It never reads the user's screen, sends clicks, changes game memory or joins an online realm.
7. No unattended production task, uncontrolled game automation, or protected online gaming service use is authorized by this package.
8. A separate licensed/compatible Diablo II installation, a safe test environment and Owner approval would be required before any real-world adapter.
9. Because one physical host was only *reported* to have LoD 1.14d, its multi-client capacity and legal/technical compatibility are unproven.

## GPOS routing / continuity
- Current production route: **technical-only**, smallest sufficient qualified slice; Marge minimal intent, Jenny technical brief, Dobby local prototype, Mario for cross-interface review, QA by relevant specialists, Marusya checkpoint. No visual/art department required.
- Universal Finger `v0.3.4` is specifically not a generic Windows executor; **this package does not repurpose it or bypass its existing restrictions**.
- Owner retains gates for installs, game file edits, remote machine commands, credentials, spending, publication and deployment.
- This is a prototype carried outside the authoritative existing GPOS workspace. Ask before uploading/integrating into any CURRENT home.

## Next engineering gate (NOT accomplished)
Preflight Grandpa (correct target identity, machine capacity, original LoD licence and localization), determine ethical/offline two-character setup, test two actual clients if permissible, and **only then** design a read-only LoD adapter. Adding game actions, model connection and low-latency controls comes after separate authorization and proof.

## Future reusable products
The `Adapter` protocol permits replacing the simulator with a permitted game or non-game environment. **The same core is exercised with two different simulated adapters** (dungeon and form). That provides a limited portability smoke test; integration with any real-world application is **not proven**.
