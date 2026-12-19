# GPOS SMARTER + FASTER PASS — CURRENT

**Date:** 2026-10-01  
**Status:** 🟢 PASS STARTED / RUNTIME REPAIR APPLIED / NATURAL-USE BENCHMARK OPEN  
**Authority:** Owner explicitly asked GPOS to work on making the system smarter, faster, and more reliable and to start the work from the assistant side.  
**Scope:** workflow/retrieval/tool orchestration/progress visibility only. No new real-world authority.

## WHY THIS PASS EXISTS

The Owner identified a repeatable performance problem: long GPOS builds can spend a very long time in retrieval, archaeology, tool retries, side defects and verification while the visible project meter advances only 0–2% or one nominal 5% block. The percentage unit therefore stopped bounding work. The Owner also reports recurring ChatGPT turn errors during heavy tool work.

The objective is not to claim faster model compute. The objective is to make GPOS **smarter about what it does not need to do again**.

## REUSED MACHINERY — NO REBUILD

This pass deliberately reuses:
- TOOL005 A07 Retrieval Scope Limiter — minimum sufficient evidence / `SUFFICIENT → EXPAND ONCE → HOLD`.
- TOOL005 A11 Resume Packet — now used operationally as the **HOT RESUME** for active work.
- TOOL005 A13 receipt discipline.
- TOOL006 Work-Order Latch, Current-State Coupler, Road Mapper, Existing-Machinery Selector, Fire Manifest and Delivery Reconciler.
- Metal Fence retrieval containment.
- R-016 execution-state truth.
- Marusya continuity delta and Shaun reliability evidence.

No TOOL008, parallel memory database, new department, new scheduler, or generic background worker is created.

## APPLIED RUNTIME CHANGES

### 1. HOT RESUME default
For active/re-entered work, restore only:
`PROJECT | EXACT TARGET | MISSION | LAST VERIFIED STEP | LAST-GOOD STATE | OWNER INSTRUCTION | DON'Ts | LIVE ROAD | CREW/MACHINERY | OPEN ISSUE | NEXT ACTION | PROOF REFS`.

If this is sufficient, **work starts**. History is not excavated merely because it exists.

### 2. FAST LANE before DEEP LANE
`HOT RESUME → VERIFY CHANGEABLE FACTS → SMALLEST ROAD/CREW → ACT → VERIFY → DELTA`.

Only a genuine currentness/provenance/failure gap opens deeper archaeology. TOOL005 may `EXPAND ONCE`; unresolved material ambiguity then HOLDs rather than expanding indefinitely.

### 3. Freshness lease
A verified state may be reused until invalidated by a material mutation, contradiction/newer Owner fact, runtime/tool failure, re-entry, or externally changeable dependency whose freshness matters.

This eliminates pointless “check the same thing again because we are nervous” loops while preserving precision.

### 4. Bounded work slices
A nominal 5% request is a work budget, not an unlimited rabbit hole. If complexity explodes, GPOS returns a truthful +1%/+2% receipt and continues in the next bounded slice.

### 5. Visible motion — GLOBAL WORK RULE
This rule applies to **every substantive work task the Owner asks GPOS to do**, across all projects and work lanes — not only long builds, Actor work, or one chat.

Every work message must begin with a live progress heartbeat in this format:
`OVERALL % | SLICE % | STATE | CURRENT MOVE | NEXT`

Example:
`GPOS 43% ████████░░ | SLICE 70% ██████████████░░ | 🟡 WORKING | current: live QA | next: evidence receipt`

Requirements:
- show the heartbeat before tool work begins;
- refresh it between real work batches;
- progress may move by +1% or +2% when that is the truthful amount;
- if blocked, show `HOLD` and the exact blocker instead of disappearing into a silent Working state;
- if a task is already complete, show 100% and the completion state;
- do not invent motion, background work, or fake percentage jumps.

Simple conversational answers that do not perform work are exempt. Any requested build, repair, research, retrieval, file work, tool use, deployment, test, audit, or multi-step execution is covered.

### 6. Tool economy
- Group independent read-only checks into one sensible batch when possible.
- Dependent steps and mutations stay serial.
- Mutation → immediate smallest-sufficient post-state proof.
- Same method/tool fails twice with no new evidence → stop hammering; reroute or HOLD.

### 7. Writeback economy
Write durable state only when there is a material delta: state, decision, defect, proof or exact next step. Do not duplicate the same unchanged memory fact across multiple records after each micro-step.

## BASELINE / WHAT WE ARE TRYING TO BEAT

Observed pre-pass symptoms:
- Owner sometimes had to ask `update` to discover whether useful progress occurred.
- A 5% block could consume an unbounded amount of investigation.
- Deep archaeology could continue after enough current state was already available.
- Tool-heavy turns could become large enough that a late failure/error wasted the visible turn and created replay uncertainty.
- Existing crew/roads sometimes had to be reminded by the Owner, creating re-retrieval and rerouting cost.

## NATURAL BENCHMARK

For the next materially different long GPOS work slices, record when observable:
1. retrievals before first useful action;
2. duplicate/stale retrievals avoided or encountered;
3. tool batches needed for one completed step;
4. repeated same-method failures;
5. Owner reminders needed;
6. failed/replayed assistant turns;
7. whether every long slice returned a visible progress receipt;
8. turns/time from re-entry to useful work when observable.

No artificial benchmark campaign is required. Natural work supplies the evidence.

## RPG / SHOW-OFF RULE

Current headline stays:
- 🧠 LOGIC 2
- ⚡ SPEED 2
- 🎯 PRECISION 3
- 🧠💾 CONTINUITY 2
- 🛡️ RELIABILITY 1

**No stat increase is claimed yet.** A future +1 requires material before→after evidence from real use. The intended “show-off” outcome is not a decorative number; it is the Owner being able to say: *GPOS re-enters faster, repeats less work, keeps moving visibly, and needs fewer reminders while preserving correctness.*

## FIRST LIVE PASS STATE

`SMARTER+FASTER PASS 20%  ████░░░░░░░░░░░░░░░░`

Completed in this first pass:
- 🟢 exact current speed/reliability machinery recovered;
- 🟢 anti-bloat decision: reuse TOOL005/006, no new memory system;
- 🟢 HOT RESUME runtime contract defined;
- 🟢 freshness lease defined;
- 🟢 FAST vs DEEP escalation defined;
- 🟢 bounded slice/progress heartbeat defined;
- 🟢 tool/writeback economy defined;
- 🟢 Reliability natural re-proof metrics defined.

Next work: exercise these rules on real GPOS work, collect natural before→after evidence, then tighten only the seams that actually remain.

## CREW FIRED
- 🏺 Gertruda: proved which current records/rules already existed so this pass did not invent duplicates.
- 🐭 Jerry: identified the semantic defect that “5%” had become an unbounded work container and protected exact current routing meaning.
- 😏 Bone Smuggler: blocked a new memory subsystem; forced reuse of TOOL005 A11/Metal Fence.
- 🔬 NDT Guy: separated model compute speed from orchestration/retrieval latency and located invalidation/retry seams.
- 🐑 Shaun: owns natural before→after reliability/performance evidence and prevents fake stat awards.
- 📝 Marusya: this file is the compact continuity delta for the pass.

## 🦴 BONE WATCH
**Reusable finding:** speed comes from *state reuse with explicit invalidation*, not from skipping verification blindly. `VERIFY ON CHANGE, NOT ON ANXIETY.`

## 2026-10-02 — OWNER CORRECTION: GLOBAL PERCENTAGE HEARTBEAT
The Owner corrected a scope regression after the Actor thread: the visible percentage/progress heartbeat is not an Actor-only rule and not merely a long-build rule. It applies to **every work task the Owner asks GPOS to perform**. Owner reminder was required again, so this is also continuity/reliability evidence.

Marusya delta: future work starts visibly with percentage/state/current/next, and each meaningful batch returns another truthful receipt until completion or HOLD.
