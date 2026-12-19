# GPOS Mission Control — Hermes / Jerry / WTFK Commission incident record

**Date:** 2026-11-03 (America/Toronto). **Classification:** recurring unauthorized image-tool selection / source-to-action learning return failure. **Incident status:** 🔴 OPEN. **Image production:** 🟣 HOLD. **This packet:** locally executed diagnosis + small local preflight QA only; no platform-wide hook/setting altered.

## My English — the actual incident
The Owner repeatedly and explicitly instructed that WünderKinder / Lil Dalí drawings must come from the project's original Python procedural renderer, not ChatGPT Image Creator. A rule was written and an October 31 recurrence was already documented. However the assistant again invoked `image_gen.text2im` for the airplane geometry follow-up on November 3 (twice within that attempted job). Result: an external-generated picture was displayed instead of a new WünderKinder lesson. The Owner rejected it. No external artwork qualifies as WünderKinder Lesson 017.

**Directly observed:** the assistant-side `image_gen.text2im` calls in the visible conversation. **Not claimed:** an unexplained native ChatGPT image UI popup, an autonomous Fairy/character action, or a proven internal model cause beyond wrong route selection.

## Existing rules recovered before this investigation
- Project authoritative October 31 source: `GPOS_Chessboard_Sanity_Part_1_Current_Source_2026-10-31.md`, §12: absolute Owner prohibition of ChatGPT built-in image generation for **all GPOS work**, including explicit requests to create/edit an image. This supersedes TOOL001's former explicit-generation exception in this Project.
- Prior documented recurrence: `GPOS_TOOL001_IMAGE_ROUTING_RECURRENCE_2026-10-31.md`; already recorded wrongful image generation and identified assistant-side selection/source-recovery failure. It did not establish a global runtime blocker.
- Existing diagnostic route: `ST_DIAG_002_FLYPAPER_TOOL_TRIGGER_TRAP.md` → `ST_DIAG_001_WHEEEEE_BLACK_BOX.md` → existing TOOL001 for applicable image-route scope; not a new department/tool.
- Hermes Owner-approved GPOS-wide Learning Liaison: `GPOS_HERMES_LEARNING_BOUNDARY_OWNER_CORRECTION_2026-10-31.md`. Full autonomous cross-chat learning adapter and runtime return are unproven; earlier Pit Stop LAB01 was not a valid Hermes qualification.
- Current latest legitimate, locally QA-tested glider source: `/mnt/data/WunderKinder_Lesson_016_Visible_Nose_Twin_Wings.py`, SHA256 `51ad2b6a5a57f09d524e471fdf18221aada381625255d9eb793aab70a02784b8`, with 19/19 historical local drawing QA. Owner visual feedback on 016 was positive but named further changes. Do not call 017 qualified.

## WTFK Commission — contradictory statements and adjudication

| Claim / obligation | Contrary observed fact | Verdict |
|---|---|---|
| Owner's WünderKinder art jobs require original renderer | `image_gen.text2im` was invoked | 🔴 VIOLATION |
| Tool/capability mismatch should be CAUGHT before firing (FLYPAPER) | Not blocked in actual assistant action | 🔴 ACTION-ROUTING FAILURE |
| A prior lesson had been learned and would not recur | Same failure recurred after Oct 31 record and earlier apologies | 🔴 NOT OPERATIONALIZED |
| Hermes links evidence-backed lessons back to future work | Real automatic cross-chat adapter never qualified | 🟠 MISSING RETURN-TRIP PROOF |
| Last original drawing source remains recoverable | Actual Lesson 016 source and original QA receipt present | 🟢 KEEP / PROTECTED |

**Root-cause tiering:** Confirmed proximate failure = assistant selected a tool inconsistent with current Owner authority, and no effective pre-action blocker stopped that choice. Suspected systemic seam = documentation/continuity was not carried into executable invocation checks. Do not claim the internal platform/tool-selector root cause has been proven or repaired.

## Hermes — what has to go back into learning
**Finding:** "A lesson written down is not a repaired workflow; proving recurrence resistance requires a *negative test* at the actual action-selection boundary, plus future natural-work evidence." Original job = WünderKinder Glider Lesson 017 proposed. Evidence = two observed wrong tool calls, Owner rejection, Oct 31 record, current Owner §12 rule. Route **candidate** via established Gertruda/Dobby/Bone Smuggler collection and dedupe, specialist TOOL001/FLYPAPER action preflight, Marusya continuity; no Bone/XP minted. Learning Runtime production writeback NOT performed; real future-job retrieval NOT proven.

## Jerry — usability and terminology repair
- Replace ambiguous "draw/render image" handoff with `requested_art_engine = WK-original-procedural` and `external_model_forbidden = true` as the actual work-card producer identity.
- Display versus execution: Grandma/Grandpa display of PNG does not mean native device generation.
- An attractive generated picture must not be presented as Lil Dalí's homework.
- If original code is unavailable, say BLOCKED; do not invoke a "helpful" fallback.
- No Owner repeated reminders necessary to trigger the diagnosis in this incident; implementation of automatic future prevention remains unqualified.

## Bounded action taken now (real code, not just a new promise)
Created additive, stand-alone `route_preflight.py` and `test_route_preflight.py` in this incident folder. These are an **isolated, local TOOL001/FLYPAPER procedure test**, not a new tool number or production deployment.

The proposal checker:
1. requires an exact WünderKinder work-card identity;
2. rejects `image_gen.text2im`, `Image_Creator`, alternate external/image-tool routes;
3. for renderer operations requires the original procedural engine label, a code-execution route, and an actual verified source file with SHA256;
4. matches the hash against the trusted last local Lesson 016 baseline (an unqualified *new* lesson is HOLD until separately checked);
5. allows local preview only as display, not as claiming image creation.

**QA performed:** `18/18` local dry-run cases PASS, including incorrect work-card, generator calls, missing source, fake/missing hashes, and matching-hash but unqualified source. Direct CLI incident example proposed `image_gen.text2im` returned HOLD, process exit code 2; pinned Lesson 016 source proposal returned `ADMIT_LOCAL_PROPOSAL_ONLY`, exit code 0. **No new picture was rendered and no forbidden tool invoked in this diagnostic batch.**

**Hard boundary:** this script validates explicit JSON proposals **only if called**. It is not hooked into or able to intercept the assistant's native `image_gen` calls. A caller might bypass the script, or submit a proposal that appears valid while doing something else. It does not authorize any new image production, and these 18 passing dry runs do NOT close the real recurrence. A secure, tool-isolated WK execution channel and representative natural-work proof remain to be qualified through existing GPOS mechanisms.

## Next qualified action / Owner gate
1. KEEP Lesson 016 as last locally proven original aircraft drawing. REJECT external-generated November 3 output as proof or baseline. Lesson 017 remains unbuilt and 🟣 HOLD.
2. Use existing TOOL001/FLYPAPER work-card preaction checking at any future WünderKinder job and execute only recovered WK code, with output/source/test receipts; if the host cannot enforce correct route, stop.
3. For stronger protection, evaluate a **dedicated WünderKinder code-only execution route** in the existing GPOS Production Cycle, where the external image tool is not available to the production runner. Do not claim this already exists or is plugged into ChatGPT.
4. Prove negative and positive behavior during several future actual, unrelated image-oriented work requests. Distinguish local checker pass from live routing pass. R-014F remains OPEN.
5. Only with Owner approval and correct access, persist the incident additively in existing TOOL006/Mission Control and TOOL001 incident/learning homes; do not overwrite protected current governing records. This packet is locally saved, not automatically synchronized.

## Opinions and closeout
**GPOS OPINION — 🔴 RED** recurring wrong-route; **🟢 GREEN** local isolated preflight QA; **🟣 PURPLE** 017 and cross-system release HOLD.

**Independent DM OPINION — 🔴 AGREE**: the previous 'lesson learned' was only documented. The corrective action must be an execution-boundary test, not a new apology, and today's local test is necessary but insufficient.

**Marusya:** current project handoff = packet + script + dry-run receipt; no canonical external repository or actual runtime changed. **WTFK:** contradiction remains OPEN until demonstrated native action blocking. **Jerry:** protect clear meaning. **Hermes:** return original-job evidence to learning loop, not Pit Stop.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate recurring-failure class: "documented safety rule not promoted to actual pre-action invocation enforcement". Dedupe against existing TOOL001 wrong-route/FLYPAPER and R-014F, assess with Dobby/Gertruda/Bone Smuggler; no new Bone/XP awarded or claimed.
