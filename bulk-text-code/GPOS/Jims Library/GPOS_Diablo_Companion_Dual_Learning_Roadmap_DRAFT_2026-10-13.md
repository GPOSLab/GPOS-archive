# GPOS DIABLO II COMPANION — DUAL-LEARNING ROADMAP
**Draft v1.0 — 13 October 2026**  
**Project:** Diablo II: Lord of Destruction v1.14d — independent, learnable companion  
**Purpose:** A self-contained step-by-step re-entry guide. **Design document, not build authorization or a new GPOS authority.**

## OWNER'S NON-NEGOTIABLE RULE
> **EVERY NEW LEARNING BY THE DIABLO COMPANION MUST TRIGGER A PARALLEL GPOS REUSE ASSESSMENT.**
>
> Two honest outcomes are allowed: (a) a reusable GPOS module/lesson with evidence, or (b) a documented **not-yet-transferable / Diablo-only** finding explaining why. Never manufacture reuse or automatically promote experimental findings into GPOS Core.

**One project; two tracks.**
- **Track A — Diablo:** What exactly can the companion observe, learn, decide, and demonstrate in the game?
- **Track B — Universal GPOS:** What general observation, action, learning, safety, verification, recovery, logging, or coordination capability can benefit unrelated existing or future projects?
- A third **proof classification** applies to *both*: PROPOSED → IMPLEMENTED → SIMULATION-TESTED → LIVE-DEVICE-TESTED → CROSS-DOMAIN-TESTED → OWNER-APPROVED (only when authorized). Passing Track A does not automatically pass Track B.

## 0. VERIFIED/PREVIOUSLY REPORTED STARTING POINT — DO NOT RESTART
| Component | What evidence supports | What remains open |
|---|---|---|
| Watchtower v0.2.1 | Grandpa Notepad screenshot captured and user supplied actual PNG; capture repair worked in that test | Does not prove Diablo fullscreen/game capture or v0.3 behavior |
| Watchtower v0.3 | Focus Guard source/build and 13/13 **offline** audit checks reportedly passed; test ZIP prepared | Actual Grandpa fullscreen Diablo capture, pause/resume, STOP and Emergency STOP **not verified** |
| Two Diablo screenshot observation | Existing receipt reports scenery displacement across two supplied 800×600 game frames | Owner/character identity, time-series tracking and live integration unproven |
| Agent Core / Mission Lab isolated candidate | Earlier conversation reports simulation and **84/84** tests; not independently re-executed by this document | Not trained on user movements, not a real Diablo bot, not integrated with canonical GPOS |
| GPOS Learning Runtime v0.3 | Earlier Library checkpoint describes observation adapter, signal extraction, provenance and 26/26 offline tests | Not installed/Windows-verified; not an autonomous model-training system |
| Grandpa recovery | Separate recovery chat inventories surviving data | Do not alter existing Grandpa project folders or assume missing phone/relay components operate |

**Immediate blocking gate:** real Watchtower v0.3 game capture proof. Do not proceed as if video, synchronized keystrokes, or learning are already implemented.

## 1. SYSTEM CONCEPT — SMALL PORTABLE MODULES, NOT A NEW FACTORY

`Watchtower capture (PNG / optional future JPEG, video, text/events)`
→ `time-aligned evidence + labels`
→ `perception (what is on screen?)`
→ `state estimate (where/what/confidence?)`
→ `learning candidate (pattern/policy)`
→ `simulation / offline evaluation`
→ `guard / authorization / confidence gate`
→ `optional independent-character actions later`
→ `result verification / receipt / feedback`
→ `dual-track lesson review / Bone Watch`.

**Game-specific adapters** contain the Diablo interface, actor classes, combat rules, maps, difficulty and skills. **Reusable contracts** contain timestamps, observations, uncertainty, action proposals, permissions, verification, data versioning and learning/evaluation. Reconcile those contracts with *existing* Agent Core, Learning Runtime, Watchtower, TOOL005/006/007 and GPOS Core BEFORE implementing or promoting anything new.

## 2. ORDERED MILESTONES — ONE SMALL APPROVED SLICE AT A TIME

### M0 — Cellar, CURRENT and protected baselines
- **Diablo job:** Identify exact Watchtower, Agent Core and sample data versions; preserve originals and hashes; distinguish installed vs lab-only components.
- **GPOS benefit:** Reusable provenance/re-entry and source-qualification evidence, without building another source manager.
- **Pass gate:** FOUND/SOURCE+VERSION/PROOF/REUSE/GAP receipt; exact project CURRENT, known-good versions, blockers and authorization pinned.
- **Status:** REQUIRED FOR EACH NEW MAJOR SLICE; recovery chat may still hold canonical source inventory.

### M1 — Real gameplay capture (NEXT)
- **Diablo job:** On Grandpa, run Watchtower v0.3 with Diablo II; record stationary, walking, turning, attacking and retreating; inspect actual saved PNG; test focus pause/resume, STOP and EMERGENCY STOP. Record the exact game mode (windowed/fullscreen), resolution and failures.
- **GPOS benefit:** Tested generic Windows capture / focus resilience / session evidence handling, potentially reusable in application QA.
- **Pass gate:** Actual frames visibly show intended game; dated session receipt; no unrelated-window captures; correct pause/resume; stopped frames stay stopped. Failed capture is an evidence outcome, not a pass.
- **Status:** **NEXT ACTION / UNVERIFIED**.

### M2 — Hybrid evidence and synchronized events
- **Diablo job:** Add optional video (movement/attack timing), lossless PNG snapshots (precision), compressed JPEG only where acceptable, and text/JSONL logs. Capture controllable, consented action labels and timestamps where feasible; **screenshots alone cannot prove which keyboard/mouse input caused an animation**.
- **GPOS benefit:** Format-neutral evidence pipeline useful for UI QA, download manager, recovery diagnostics and other applications.
- **Pass gate:** Video/images/events align on one monotonic timeline; dropped frames marked; sizes/retention bounded; consent and privacy proven; independent replay reconstructs sequence.
- **Status:** PROPOSED — authorize separate build after M1.

### M3 — Perception: identify the actors and interface
- **Diablo job:** Detect Owner's character, companion (when present), enemies, hazards, visible health/mana, doors/portals; separate camera scrolling from world movement. Use explicit UNKNOWN state and confidence.
- **GPOS benefit:** Generic object-tracking, scene-motion and confidence interfaces, suitable for an unrelated UI or desktop test.
- **Pass gate:** Annotated, held-out screenshot/video set; precision/recall and false-identification rates measured; successful abstention on occlusion/ambiguous identity; no claims of game-world coordinates without calibration.
- **Status:** PROPOSED; two-frame displacement experiment is preliminary evidence only.

### M4 — Learn movement demonstrations
- **Diablo job:** Identify stand / move / turn / follow / avoid obstacle / retreat, with timings and uncertainty. Associate observed action with context and outcome; don't treat camera translation as proof of an individual command.
- **GPOS benefit:** Reusable temporal-event segmentation and demonstrated-action recognizer; independent test on non-game UI navigation.
- **Pass gate:** Held-out sequences from different sessions and paths; false positives measured; labelled/unlabelled distinction; errors and unknowns retained.
- **Status:** PROPOSED.

### M5 — Learn attack demonstrations and outcomes
- **Diablo job:** Recognize attack vs movement, target selection, timing, enemy response, damage/health changes where visible, successful attacks vs uncertain animations.
- **GPOS benefit:** Generic cause/effect hypothesis testing, temporal alignment, event-confidence scoring (e.g., UI action → visible result).
- **Pass gate:** Several distinct enemy encounters; hold-out sessions; separate attempted, observed and verified actions; explicit limitations for hidden cooldown/input state.
- **Status:** PROPOSED.

### M6 — Curate the training dataset
- **Diablo job:** Turn approved sessions into versioned observation/action/outcome records with human corrections; split by **session/area/encounter**, not randomly adjacent frames (prevent leakage).
- **GPOS benefit:** Dataset versioning, provenance, label correction, dedupe, redaction and train/validation/test partitioning.
- **Pass gate:** Dataset manifest + hashes + consent + labels + known unknowns; independently reproducible splits, no accidental test data in training.
- **Status:** PROPOSED. Use existing GPOS Learning Runtime input/signal conventions when qualified, not a duplicate memory database.

### M7 — First genuine learning model (offline)
- **Diablo job:** Train a small model or constrained learned policy on labelled movements/attacks; compare to a fixed-rule baseline. **Training means changing a model/policy based on data**, not simply storing screenshots or refining manual code.
- **GPOS benefit:** Reusable training/evaluation harness, baseline comparison, confidence thresholds, model version and rollback, portable learning interfaces.
- **Pass gate:** Explicit before/after metrics on unseen sessions; failure cases reported; no live controls; baseline not regressed without documented trade-off.
- **Status:** PROPOSED.

### M8 — Learnable decision policy in simulation
- **Diablo job:** Reuse Agent Core's OBSERVE → DECIDE → GUARD → ACT → VERIFY → RECORD interface with learned suggestions in a deterministic sandbox. Show follow distance, obstacles, stale signal, no target and emergency-stop behavior; compare learned policy vs scripted baseline.
- **GPOS benefit:** General-purpose safe policy selection, confidence/uncertainty gates, reversible policies and independently verified outcomes.
- **Pass gate:** Re-run existing simulation regressions plus adversarial scenarios; NO real-game action; reject unverified new policy versions.
- **Status:** EXISTING SIMULATION IS A STARTING ASSET, NOT LEARNING PROOF.

### M9 — Independent-character integration (OWNER GATE)
- **Diablo job:** Define a separately controlled companion character, discover game/client constraints, low-latency inputs and action verification. Start with observer-only shadow mode; then narrowly authorized movement; only later autonomous attacks.
- **GPOS benefit:** Reusable least-privilege action adapters, actuation safety, authorization, watchdog, emergency stop and outcome verification.
- **Pass gate:** Explicit Owner permission, game-mode/terms compatibility review, offline isolated qualification, bounded action set, real STOP and manual override, independent state receipt. No memory/anti-cheat bypass or unrestricted OS input.
- **Status:** FUTURE / RED GATE.

### M10 — Cooperative combat and safe self-improvement
- **Diablo job:** Follow Owner, assist appropriately, manage health/mana, recover from mistakes, choose skills/items, progress through Normal → Nightmare → Hell, with eventual Baal goal as a **long-term target**, not a current capability.
- **GPOS benefit:** Multi-agent coordination, risk-aware resource management, long-running task recovery and evidence-driven policy promotion.
- **Pass gate:** Repeatable real-game scenarios and performance metrics; staged difficulty; regression tests and rollback after every learned upgrade. A candidate learns offline/shadow-mode first; only a proven policy replaces the last-known-good one with approval.
- **Status:** LONG TERM.

## 3. DUAL-LEARNING RECEIPT — REQUIRED AFTER EVERY LESSON
Create one small, append-only receipt per material discovery. Recommended fields:

```yaml
lesson_id: DIABLO-LEARN-0001
source_session: session-id + asset hashes + timestamps
experiment: what was attempted; model/rules versions
track_a_diablo:
  observation: evidence, not interpretation
  hypothesis: what the bot may have learned
  result: PASS | FAIL | UNKNOWN
  metric: defined measurement / before -> after
  limitations: counterexamples, unknown states
track_b_gpos:
  reusable_principle: e.g. timestamp alignment / recovery
  existing_module_check: module/version/evidence or NOT FOUND
  proposed_adapter: strictly non-Diablo contract
  independent_non_game_test: PASS | FAIL | NOT RUN
  status: CANDIDATE | PORTABLE-PROVEN | DIABLO-ONLY | REJECTED
  possible_future_uses: describe, do not assert support
safety: permissions / privacy / risk / rollback
owner_gate: whether promotion or live integration is approved
marusya_next_action: exactly one next test or decision
```

**Two-sided obligation:** On EVERY lesson, ask both “How did the companion improve?” and “Can this mechanism survive removal of every Diablo-specific name, asset and API?” If not, mark `DIABLO-ONLY` or `CANDIDATE`. This is still a valid GPOS learning result: it prevents false reuse and records what failed. Record relevant errors, not just victories.

**Promotion sequence:** `observed → proposed lesson → tested in Diablo → translated behind generic contract → tested on an unrelated non-game scenario → independent QA → Owner-authorized adoption in the existing GPOS system`. Automatic observation ≠ authorized promotion. Reuse existing Bone Watch / TOOL007 and Learning Runtime where appropriate.

### Three example dual-track lessons (examples, NOT proven)
1. **Character moves right; background scrolls left.** Diablo: estimate camera-relative motion, not world coordinates. GPOS: generic relative-motion estimation for visual QA; needs non-game proof.
2. **Loss of game focus.** Diablo: pause and resume Watchtower without losing target identity. GPOS: generic resilient observation lifecycle; needs actual Windows runtime and independent UI proof.
3. **Attack animation produces no confirmed damage.** Diablo: distinguish attempt from verified hit. GPOS: generic action/outcome checker useful in software automation; needs proof against another application.

## 4. MEASUREMENT, DATA AND SAFETY
- **Evidence truth ladder:** Proposed ≠ coded ≠ compiled ≠ simulation-passed ≠ Windows-tested ≠ Diablo-tested ≠ learned ≠ portable ≠ approved release.
- **Learning evaluation:** Timestamp fidelity; identity accuracy; action precision/recall; missed events; unsafe actions; confidence calibration; recovery; CPU/RAM/disk; model performance before/after; reproducibility across sessions.
- **Avoid train/test contamination:** no adjacent frames from same encounter split across train/test as if independent.
- **No false labels:** screenshot/video of attack is an *observed animation*, not proof of exact keystroke or damage outcome.
- **Safety:** Offline/local-first; consent for any input capture; no credentials, background spying or unrelated windows; explicit action approval; hard emergency stop; safe missing/stale observation; comply with game mode/service rules.
- **Disk hygiene:** Per-session folders, quota preview, protected evidence and explicit review before destructive cleanup. Session Fairy later can propose inventory/cleanup via a qualified worker—not automatically delete evidence.
- **Learning isolation:** Candidate models cannot auto-replace Last Known Good (LKG). Version all models, labels, tests and policies, with hashes and rollback.
- **Cost:** No new recurring paid services, surprise quotas, cloud servers or unapproved deployment.
- **System reuse:** Never give Diablo-specific training data general GPOS authority. Check existing modules before any generic API, worker, Fairy or numbered tool is added.

## 5. DIRTY THIRTEEN — MINIMUM GATES PER MATERIAL RELEASE
1. Correct source / version / Owner scope.
2. Protected predecessors and rollback.
3. Correct capture, frame content and timeline.
4. Foreground/minimize/fullscreen/window replacement cases.
5. Session privacy / no unrelated capture.
6. Label correctness; attempted vs observed vs confirmed.
7. Dataset provenance, dedupe and train/test leakage.
8. Proper baseline comparison and honest generalization.
9. Runtime latency and CPU/RAM/disk bounds.
10. STOP / EMERGENCY STOP, stale state and loss-of-target handling.
11. Action adapter permissions / no unapproved I/O.
12. Independent non-game proof for any **portable** claim.
13. Independent QA-of-QA, evidence receipt, Spike HOLD/RELEASE decision.

Select additional 13×13 adversarial lenses proportionately; never pretend a test ran or count an unexecuted Windows binary as a Windows PASS.

## 6. PROJECT CHECKPOINT / CURRENT RESUME CARD
**NOW:** Watchtower v0.3 must prove actual Diablo II recording. v0.2.1 Notepad PNG test passed earlier; v0.3 release remains HOLD. Companion simulation is useful but not a trained or live bot. Recovery of Grandpa files continues independently; preserve all existing work.

**NEXT SINGLE TASK:** On Grandpa, conduct authorized v0.3 Diablo flight test: game visible; start capture; move, turn, attack; switch focus and return; stop; inspect saved PNG and pause/resume events; verify EMERGENCY STOP in a separate bounded test. Keep a *real* result receipt, including any failure.

**AFTER THAT:** choose a separately authorized hybrid video/PNG/JPEG/JSONL recording slice (M2), with timestamp and session-format contract. No generic learning-engine rewrite.

**PARKED:** Fairies/Workers/RPG skills discussion after Diablo recording proof; Session Fairy as optional future session organizer; deeper self-learning and live game control at later gates.

### Cold-start message for a future chat
> GPOS REACTIVATE. Continue **Diablo II LoD 1.14d learnable independent companion**, using the **GPOS_Diablo_Companion_Dual_Learning_Roadmap_DRAFT_2026-10-13.md**. One project, TWO TRACKS: each Diablo learning milestone MUST yield an evidence-based GPOS reuse assessment, even when the result is NOT TRANSFERABLE. Retrieve current project/GPOS records, check the cellar/source first, do not build duplicate agent or learning machinery, preserve Watchtower v0.2.1/v0.3 and simulation source. First prove real v0.3 Diablo recording and Focus Guard on Grandpa; do not confuse Notepad capture or Agent Core 84/84 simulated results with live gameplay/learning. Recovery chat runs separately. Report exact next action, Owner gate, Diablo proof, GPOS candidate, Bone Watch, and Marusya. No modifications/deployment without a scoped Owner GO. RUSH SLOWLY.

## 7. DISPOSITION
- **Architecture and roadmap:** owner-requested draft only; not canonical integration.
- **Application builds:** none made by this roadmap.
- **Source provenance:** October 9 Diablo handoff, Watchtower v0.3 receipt, existing Diablo two-frame observation receipt, GPOS Learning Runtime v0.3 checkpoint, and earlier conversation’s Mission Lab simulation report; statuses remain deliberately separate.
- **Immediate decision:** Owner review of this roadmap; then v0.3 real-game flight test.

**ONE DIABLO LESSON → ONE GPOS REUSE ASSESSMENT → TWO HONEST RECEIPTS → NO FALSE PROMOTION.**
