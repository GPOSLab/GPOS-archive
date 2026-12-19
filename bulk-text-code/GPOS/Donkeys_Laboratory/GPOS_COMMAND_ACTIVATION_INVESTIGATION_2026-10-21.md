# GPOS Donkey Laboratory — Existing Command Activation Investigation / LAST CALL

**Owner-local date:** 2026-10-21 (America/Toronto)  
**Purpose:** Investigate missing automatic activation of ORIGINAL Mission Control/TOOL006, Pumpkin/TOOL003, Chat Catcher v0.2 and Learning Runtime v0.5. ONE bounded proof at a legitimate GPOS-controlled entrypoint.  
**Scope:** Read-only original Library sources, isolated disposable local DB, original existing Python APIs/CLI. No native ChatGPT message hook, device/Grandpa, installation, GitHub workflow, KeyGen, Material Factory, signing, CI, release, paid service, or new dispatcher. No Owner gates altered.

## PRE-ACTION / A01–A07 receipt (existing TOOL006 procedural route, not executable global routing)

- **Target:** GPOS tool activation gap; not a product-build mission.
- **CURRENT evidence:** original TOOL006 v0.1 + 13 accessories; Pumpkin P01–P13, v1.2 and v2.0 candidate; original Chat Catcher v0.2 and Runtime v0.5; original Oct 21 Cellar Tests 002 and 003.
- **Method fit:** inspect existing implementations; use original callable CLI for an isolated text-intake event; verify independent SQLite post-state. TOOL006 procedure A05/A06/A10/A11 and Pumpkin P12 recovery apply; Pumpkin v2.0 trusted Owner-signing interlock cannot be exercised as an authorized real deployment, so it remains HOLD/N/A for execution.
- **Predicted failure:** stored procedures/available source mistaken for a global ChatGPT trigger; a handoff status or hash mistaken for a fresh effect; mismatched signal types across original components.
- **Owner protections:** no new dispatch book, permissions, production actions, or approvals.

## Verified original source identities

- TOOL006 canonical: `/GPOS/Tool Room/TOOL-006 Mission Control/TOOL006_MISSION_CONTROL_v0.1.md` and `TOOL006_MISSION_CONTROL_13_ACCESSORIES_v0.1.md`. The original is a standing *procedure*, not a proven globally installed executable interception engine. Previously pinned SHA-256 for source descriptor `b6cf06e38463eb0056959c985b3af55f061351f031b26b49c689d1d19ae57bf5`; 13 accessories `452b91ab8a5370869b8e08c1e4b215044c5b21e33c0929d5d09d5f8ed1e05617` (prior Test003 receipt; these specific markdown hashes were not re-hashed in this investigation).
- Existing seven-expedition packet SHA-256 `84fd98c87226cd8050a69631814c9befec74d15beae6833c32d88216d92840e0`, loaded from original Donkey Laboratory Library file.
- Nested **original Learning Runtime v0.5** ZIP SHA-256 `edaf72c3f47351bb388763d7e5e60fe79e0c1be1ba313f7ff1a0a13249e53adc`.
- Nested **original Chat Catcher v0.2** ZIP SHA-256 `b403aebe8006b07b7334dc74bd85316c0ed79dcd9c5438d7c83dc2818ad43aee`.
- Existing seven-expedition lab DB SHA-256 `435276dc5a28f59d366bed41fd60281453d046ad90cbde95f0f49a8da04a1b8d`.
- Existing Pumpkin v2.0 **isolated candidate** ZIP SHA-256 `f0213bbbbe965f5eb639df9ae50bda142b6ff6c1604aeb22a0dfcbc417f0f17c`. Existing `pumpkin_v2/dispatcher.py` SHA-256 `93c66dbc88f28960e2eca0ce2452c8a58fdc4a4be2384e8a3d0f6450c37edc9f` (extracted copy).

All four locally checked source byte sets (original lab DB, nested two ZIPs, extracted Pumpkin dispatcher) remained SHA-identical across the proof. The original GPOS Library items were not modified.

## Prior tests *recovered*, not retested or promoted here

- Original Learning v0.5: 44/44 baseline regression PASS (Oct 21 Cellar Test002).
- Original Chat Catcher v0.2: 8/8 lab PASS (separate Oct 21 integration receipt).
- Pumpkin v1.2: 18/18 baseline; v2.0 isolated: 43/43 baseline; separate Test002 adversarial 15/15 expected outcomes (including limitations of spoofed receipts).
- TOOL006/2026-10-21 Cellar Test003: 20/20 synthetic contract scenarios, 20/20 independent classifications, 4/4 forged-result detections, and explicit false-FIRED replay limitation. These **do not** prove native automatic routing.

## ONE new event proof (original code)

**Trigger/source:** Explicitly feed the Owner's current instruction text via STDIN to the **existing** `gpos_chat_catcher.py` CLI, selecting the **existing** `--runtime-root`, `--db`, `--mission`, `--project`, `--mission-type` arguments. The user input is real current-chat text, but the CLI invocation was **manual** in the isolated working container. No ChatGPT conversation interception occurred.

**Pre-decision original learning:** `LearningRuntime.mission_brief('cross-chat automatic trigger proof trusted event source integrity verification owner gates', project_name='')` on a disposable copy of the original seven-expedition DB yielded **4 similar experiences**. The originals remain seven **PENDING** lessons and zero owner-approved lessons; this query is advisory, not new doctrine.

**Original command/action:** Chat Catcher `main()` → `capture()` → `handoff_direct()` → original v0.5 `ObservationAdapter.capture()` → SQLite commit. No parallel/replacement dispatch or event engine was written.

**CLI result:** return code `0`; JSON `runtime_handoff.observation_id=8`, `duplicate=false`; direct adapter returned one `OWNER_INPUT` signal.

**Independent SQLite inspection:**

| Measured state | Before | After |
|---|---:|---:|
| observations | 7 | 8 |
| observation_signals | 7 | 8 |
| lessons | 7 | 7 |
| pattern_trials | 0 | 0 |

- New row `id=8`, `mission_key=gpos-activation-current-2026-10-21`, `actor=OWNER`, project=`GPOS Mission Control`, source=`explicit-owner-text-current-chat`.
- Original input is **exactly equal after the existing catcher's whitespace normalization**. Initial stricter comparison with embedded original line breaks failed; this was a verifier expectation error, **not** a second event or a hidden successful byte-for-byte fidelity test. Normalized equality later PASS; stored text has 1004 characters.
- Chat Catcher classified `CONSTRAINT` and `CHOICE`, and retained both in `observations.metadata_json.chat_catcher_signals`. The v0.5 `observation_signals` table recorded only `OWNER_INPUT` for this event. **Real seam:** catcher's classification is preserved as metadata, not translated into matching v0.5 signal rows by this handoff. This does not mean the command/Owner rule was executed or promoted. It also shows broad `CHOICE` labeling for instruction language that may not be an actual Owner selection; requires evaluation before reuse.
- No experience/lesson/pattern-trial/approval was created by the event. No unknown source mutation observed within the checked source files.

## Event-hook availability assessment

- **Native ChatGPT per-message automatic hook into original TOOL006:** **NOT DISCOVERED / NOT PROVEN**. Original TOOL006 is ratified procedural text, not a callable global runtime adapter, and v0.5 and Chat Catcher explicitly require supplied GUI/CLI/adapter input. No automatic interception of all chats demonstrated.
- **External supported triggers EXIST:** OpenAI documents certain event-triggered Work tasks (e.g., Gmail/Slack/GitHub), gated by product/account/authorization; GitHub documents workflow triggers (push/workflow_dispatch/repository_dispatch). Such triggers do not automatically attach existing GPOS Python libraries or fire for each ChatGPT turn. We neither created nor ran these triggers here. Sources: https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt ; https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow .
- **Valid currently demonstrated entrypoint:** explicit GPOS-controlled CLI handoff, with independent DB readback. This is a scoped useful proof, **not automatic cross-chat activation**.

## A10/A11 LAST CALL — measured, protected, unresolved

- 🟢 **Verified:** original Chat Catcher CLI → original v0.5 ObservationAdapter wrote one distinct observation, read back independently; source checks unchanged.
- 🟡 **Separate source-tested candidates:** Pumpkin v2.0 guard; original TOOL006 procedure; predecision learning. No installed integration proven.
- 🟠 **Observed seam:** Chat Catcher signal classification vs v0.5 signal table differs; raw exact line breaks normalized as existing design. Initial strict literal verifier failed, corrected by checking expected normalization; no rerun of event.
- 🔴 **Still OPEN R-014F:** unprompted/native ChatGPT cross-chat event hook, strict whole-system FIRED, installed trusted host interception and production effect verification. Do not mark global activation fixed.
- 🟣 **Preserve:** Owner gates; KeyGen and Material Factory independent; Pumpkin v2 not approved for production; original sources/DB unchanged; seven lessons pending, zero approvals or pattern trials; no real device action, no paid service, no new dispatcher, no speculative RC.

**GPOS opinion:** Existing machinery is real but disconnected from universal ChatGPT intake. Manual legitimate route is proved; default global activation remains RED.  
**DM opinion:** Agree; distinguish CLI success from actual live auto-invocation. Repair only if a supported existing host is later explicitly authorized and instrumented for causal action and independent postcondition proof. Avoid expanding tool surface.

**Jerry:** Exposed preserved-but-not-propagated signal semantics and a false text-equality assumption.  
**Marusya:** Append this dated evidence as Donkey Lab continuity; do not overwrite existing CURRENT or claim a new authority.  
**Dobby/Gertruda/Bone Smuggler — BONE WATCH / MINING FINDINGS:** Candidate existing seam `classification metadata ≠ runtime signal ≠ command fired`, plus `normalized text ≠ byte-identical raw input`. Store as observations for appraisal, no invented Bone/XP, no promotion (new Bones=0).

**LAST CALL.** Investigation closed at the isolated CLI proof boundary. Remaining global activation deliberately unqualified, not an invitation to create new dispatchers or touch production.
