# WIN95 SHIFT OPERATIONS POLICY v0.2

Status: DESIGN FROZEN / EXECUTION PENDING OPERATIONS CLOCK
Scope: Morning Shift, Day Shift, existing Night Shift, Sunday Table
Owners: Chef + WIN95
Final authority: Ilya / Publican

## 1. Operating objective

The shift system exists to maintain engineering continuity while the Publican is away without multiplying audits.

Each shift has a distinct job:
- MORNING = establish current truth and prioritize.
- DAY = supervise active change and targeted verification.
- NIGHT = perform deeper risk-selected hunting.
- SUNDAY TABLE = correlate the week and produce the next-week plan.

The system must never become "run everything several times per day."

## 2. Runtime continuity chain

NIGHT -> MORNING -> DAY -> NIGHT

Every shift MUST verify the previous shift's handoff before claiming operational continuity GREEN.

Sunday Table is a weekly correlation/planning process, not a fourth daily shift. It consumes the week's handoffs/reports and produces a Monday planning artifact.

### Why shifts are not direct Registry dependencies

The operational chain is cyclic. Direct Registry dependencies would create a dependency cycle.

Therefore:
- program dependencies remain acyclic;
- shift continuity is expressed through evidence-backed runtime handoffs;
- a missing/invalid prior handoff produces continuity HOLD;
- safe read-only inspection may continue under HOLD;
- no shift may silently reconstruct or assume the missing prior result.

## 3. Mandatory previous-shift verification

Current shift must verify:

1. previous_handoff_id exists;
2. previous_shift matches the configured chain;
3. prior handoff is current;
4. prior completed-job claims have evidence_refs;
5. unresolved RED/HOLD/ORANGE items are carried forward;
6. no blocker disappears without resolution_evidence_refs;
7. contradictions are explicitly preserved and routed to Chef;
8. changed scope is declared;
9. integration counter state is carried forward;
10. deferred work has an explicit reason;
11. current shift records what it did NOT re-run and why;
12. handoff identifies next-shift priorities;
13. new handoff is emitted before continuity can be GREEN.

One evidence-backed RED overrides many GREEN results.
Uncertainty never becomes GREEN.

---

# 4. MORNING SHIFT — OPEN

Purpose:
Verify Night, establish current truth, and create a small, evidence-backed Day work queue.

Default cadence:
Weekdays when active project work is expected.

Depth:
LIGHT.

## M1 — Night Handoff Verification
- Validate Night -> Morning handoff against the handoff schema.
- Confirm Night's claimed checks have evidence.
- Carry unresolved RED/HOLD/ORANGE.
- Detect disappeared blockers, stale evidence, contradictions, or incomplete deep-hunt claims.
- Confirm the integration counter carried forward correctly.

## M2 — Opening Health
Read-only health checks only:
- Registry scanner state;
- failed/aborted WIN95 jobs;
- stale evidence;
- changed package/Registry hashes;
- broken evidence references;
- new RED/HOLD since Night;
- scheduler/runner health once those programs exist.

Morning does NOT rerun Night's deep checks.

## M3 — Material Change Delta
Compare current state to the last verified handoff:
- source/config/migration/adapter/contract/report/Registry/package changes;
- changed risk classification;
- newly resolved or newly introduced blockers.

No material change = do not manufacture work.

## M4 — Priority Triage
Chef creates a compact Day queue ordered:
RED -> ORANGE -> YELLOW -> BLUE -> GREEN.

Default:
- maximum 5 active priorities;
- additional work remains backlog;
- known defects outrank speculative improvements;
- dependencies/blockers are made explicit.

## M5 — Day Brief
Morning -> Day handoff contains:
- verified Night outcome;
- unresolved blockers;
- change delta;
- top priorities;
- likely specialists;
- integration counter status;
- exact evidence refs;
- checks intentionally not rerun.

### Morning prohibitions
Morning must NOT automatically run:
- C2 / 13x13;
- I13 / CC13;
- ALLC;
- every specialist;
- production changes;
- Ledger/Pints/payout mutation.

---

# 5. DAY SHIFT — WORKING

Purpose:
Verify Morning, observe actual active construction, and test only the affected scope plus immediate risk neighbors.

Default cadence:
Weekdays while active work may occur.

Depth:
TARGETED.

## D1 — Morning Handoff Verification
- Validate Morning -> Day handoff.
- Confirm Morning did not drop Night blockers.
- Confirm Day queue is evidence-backed and still relevant.
- Reclassify only when new evidence exists.

## D2 — Active Work Watch
Identify actual material changes:
- code/scripts;
- adapters/contracts/policies;
- migrations/schema;
- Auth/RLS;
- financial invariants;
- provider/reward logic;
- account lifecycle;
- support/recovery;
- frontend/user flow;
- Registry/package/evidence machinery.

No material change = no test storm.

## D3 — Risk-Selected Specialist Dispatch
Chef selects the smallest sufficient brigade:

- architecture / migration -> Jenny;
- Auth / access / session -> Tom;
- account / consent / lifecycle -> Marusya;
- Ledger / Pints / payout / financial invariants -> Koshey;
- replay / abuse / tampering / hostile paths -> Scammer;
- support / recovery / dispute communication -> Maya;
- patron comprehension / regression / parity -> Jerry + Kirill;
- test machinery / checker integrity -> Professor;
- cross-system result correlation -> Chef.

Unknown HIGH/CRITICAL domain = HOLD until routed.

## D4 — Targeted Regression / Integration
Test:
- changed area;
- immediate dependencies;
- immediate consumers;
- prior defect regressions relevant to changed area.

### Integration gate rule
Project maintains a meaningful integration_event_counter.

Every 5th meaningful integration:
- run I5 for the relevant handoffs.

Every 13th meaningful integration:
- run I13 / CC13 for the relevant integrated scope.

Milestone/CRITICAL evidence may trigger gates earlier.
Trivial edits do NOT increment the counter.

At overlap events (e.g. integration #65), run one coordinated composite gate:
- I5 handoff proof;
- I13/CC13 independence proof;
- no duplicate re-running merely to satisfy two counters.

## D5 — Chef Correlation
Chef:
- deduplicates symptom reports using explicit root causes;
- preserves contradictions;
- threat-orders findings;
- retains evidence provenance;
- prevents majority voting from hiding one proven RED;
- decides whether work continues, is held, or is ready for handoff.

## D6 — Night Attack List
Day -> Night handoff states:
- exact changed scope;
- tests already run;
- unresolved items;
- suspicious edges;
- integration counter state;
- what Night should attack;
- what has current evidence and should NOT be re-run without reason.

### Day prohibitions
Day must NOT:
- run ALLC automatically;
- run I13/CC13 for every small change;
- wake all specialists;
- convert Morning assumption to proof;
- hide unresolved RED/HOLD;
- approve release;
- mutate production financial state.

---

# 6. NIGHT SHIFT — DEEP HUNT

Purpose:
Perform the heavier unattended risk-selected inspection while respecting work already proven by Day.

Night remains the existing deep shift.

## N1 — Day Handoff Verification
Before deep work:
- validate Day -> Night handoff;
- preserve unresolved blockers;
- confirm changed scope;
- confirm integration counter;
- verify Day's claimed completed checks.

## N2 — Risk-Selected Deep Hunt
Night may use:
- NS;
- NS+NG;
- stale-evidence hunting;
- contradiction hunting;
- regression hunting;
- adversarial proof;
- tiny-leak proof;
- deeper specialist checks selected by risk.

Night does NOT blindly re-run low-risk Day checks with current evidence.

## N3 — Morning Handoff
Night -> Morning handoff:
- what was attacked;
- what was proven;
- new findings;
- unresolved blockers;
- contradictions;
- stale evidence;
- recommended Morning priorities;
- evidence refs;
- integration counter.

---

# 7. SUNDAY TABLE — WEEKLY REVIEW + NEXT-WEEK PLAN

Sunday Table is NOT another daily shift and is NOT a weekly ALLC.

Purpose:
Correlate the prior week, detect patterns the daily shifts cannot see, verify closure integrity, and create the next-week plan.

## S1 — Weekly Evidence Completeness
Verify:
- expected Morning/Day/Night handoffs exist for active days;
- no RED/HOLD/ORANGE disappeared without resolution evidence;
- deferred items remain traceable;
- integration counter continuity is intact.

Missing evidence -> HOLD for the affected weekly conclusion.

## S2 — Weekly Root-Cause Correlation
Aggregate the week's findings by explicit root_cause_key.

Identify:
- repeated root causes;
- recurring symptoms from one root cause;
- contradictions between specialists;
- reopened defects;
- areas repeatedly consuming audit effort.

Repeat frequency alone is not severity, but repeated material failures increase next-week priority.

## S3 — Closure Audit
For every item claimed fixed:
- resolution evidence exists;
- relevant exact regression was rerun;
- affected integration boundary was rechecked when required;
- no stale success/fake green remains.

## S4 — Stability / Trend Review
Compare beginning-of-week vs end-of-week:
- Registry scanner state;
- GREEN/YELLOW/HOLD/RED counts;
- verified programs;
- evidence freshness;
- integration count;
- repeated blockers;
- change volume;
- test failures;
- deferred work.

Stable areas are explicitly marked so next week does not waste effort rechecking them without a trigger.

## S5 — Integration Forecast
Report:
- current integration_event_counter;
- next multiple of 5;
- next multiple of 13;
- likely integration gates during the coming week;
- milestone gates expected for known planned work.

## S6 — Next-Week Priorities
Create at most:
- 5 PRIMARY priorities;
- 3 SECONDARY priorities;
- explicit DEFERRED list.

Priority scoring considers:
1. unresolved RED/HOLD;
2. dependency/blocker impact;
3. repeated root cause;
4. integration/milestone proximity;
5. user/business risk;
6. evidence staleness;
7. effort/benefit.

No priority receives a fake numerical precision score unless the inputs justify it.

## S7 — Weekly Work Plan
Produce an adaptive week plan:
- Monday: opening/highest blocker;
- Tuesday: next highest-value work;
- Wednesday: integration/checkpoint if evidence warrants;
- Thursday: build/fix/cleanup based on current state;
- Friday: consolidation / regression / handoff;
- weekend: only if necessary.

These are planning slots, not immutable promises.
New RED evidence may replan the remaining week.

## S8 — Monday Planning Handoff
Sunday Table emits WEEK_PLAN_ID consumed by Monday Morning.

Monday Morning must combine:
- latest Night handoff;
- Sunday WEEK_PLAN_ID;
- any newer evidence.

Latest evidence outranks Sunday assumptions.


## S9 — Full Sunday Round Table

After evidence completeness, closure, stability and root-cause correlation are established, Sunday Table opens a structured full-team discussion.

### Participants

The roster is resolved from the current authoritative WIN95 staff/role Registry and staff rule rather than being hard-coded permanently.

Required participation classes:
- every current Beerlicity/WIN95 staff specialist;
- Chef;
- Professor Farnsworth;
- Jerry;
- Kirill;
- WIN95;
- Angry Jury P1–P13.

Michelin Star Guest participates only when a milestone, freeze, release, or material quality-gate question is actually in scope. Michelin is not converted into permanent Sunday staff merely to increase attendance.

### Required contribution from every participant

Each participant must return one structured Sunday statement containing:

1. `department_emergency`
   - highest-severity current emergency from that participant's responsibility;
   - must be RED / ORANGE / HOLD / NONE;
   - RED/ORANGE/HOLD requires evidence_refs;
   - `NONE` is a valid answer and is preferred over inventing an emergency.

2. `most_important_next`
   - the single most important next action from that participant's perspective;
   - includes reason, affected domain, dependencies, and evidence/observations.

3. `improvement_suggestion`
   - at most one concrete improvement to existing process/system;
   - must state expected benefit and likely cost/complexity.

4. `future_idea`
   - at most one future idea;
   - explicitly marked `NOW`, `LATER`, or `PARK`;
   - future ideas do not enter next week's plan automatically.

5. `do_not_do`
   - optional warning about waste, duplication, unsafe sequencing, or overengineering.

### Angry Jury contribution

P1–P13 do not imitate specialists.

Each Jury seat contributes from its configured patron/risk lens:
- biggest patron-facing concern;
- biggest confusing/fragile area;
- what should be tested or improved next;
- one future patron idea if genuinely useful.

Jury opinion is advisory unless supported by evidence.

### WIN95 contribution

WIN95 reports system-level operating concerns:
- Registry/scheduler/Runner health;
- stale or missing evidence;
- recurring failed jobs;
- integration-counter anomalies;
- excessive/redundant testing;
- unused or overlapping programs;
- suggested automation opportunity.

WIN95 may recommend work but cannot approve policy/release.

### Discussion order

The Round Table is threat-first:

1. RED emergencies;
2. HOLD / unresolved evidence gaps;
3. ORANGE material problems;
4. YELLOW improvements;
5. GREEN/stable areas worth preserving;
6. future ideas.

A future idea can never outrank an evidence-backed current RED merely because it is exciting.

### Correlation

Chef performs a mandatory Round Table correlation:

- deduplicate overlapping opinions;
- separate symptom from root cause;
- identify agreement and disagreement;
- preserve minority evidence-backed objections;
- group suggestions into NOW / LATER / PARK;
- identify cross-department dependencies;
- identify ideas that should NOT be built;
- flag overengineering proposals;
- produce a single ranked candidate list.

Voting/majority is not proof.
One evidence-backed RED may override unanimous enthusiasm.

### Professor check

Professor Farnsworth performs a meta-review of the correlated discussion:
- was any evidence-backed objection dropped?
- did Chef merge unrelated root causes?
- did popularity substitute for evidence?
- did future ideas contaminate current emergencies?
- did Sunday planning exceed defined priority limits?

### Output

Round Table produces:

- `sunday_roundtable_id`;
- participant roster actually consulted;
- individual structured contributions;
- department emergency map;
- agreements;
- contradictions;
- deduplicated recommendations;
- NOW / LATER / PARK idea backlog;
- explicit `do_not_do` list;
- Professor meta-review;
- evidence_refs.

Only the correlated output may feed S6/S7 next-week planning.

### Anti-noise / anti-overengineering rules

- One emergency, one next priority, one improvement, one future idea per participant.
- `NONE` is acceptable.
- No one must invent an idea to fill a field.
- Similar suggestions are merged before planning.
- Future ideas do not become tasks automatically.
- The Round Table does not trigger ALLC/C2/CC13 by attendance alone.
- Deep checks are escalated only from evidence/risk.
- Discussion has no authority to modify production, Ledger, payouts, Auth/RLS, policy, or release state.
- Publican remains final decision authority.

### Sunday prohibitions
Sunday Table must NOT automatically:
- rerun C2;
- rerun ALLC;
- rerun CC13;
- wake all specialists;
- invent work to fill the calendar.

Sunday may request a deeper test only when weekly evidence reveals:
- repeated RED;
- contradiction;
- unresolved high-risk drift;
- milestone/freeze condition;
- stale critical evidence.

---

# 8. EVENING STATUS

No permanent Evening Shift.

Optional command:
EVENING STATUS

Purpose:
Human-facing read-only summary:
- Day findings;
- unresolved blockers;
- Night attack list;
- next expected integration threshold.

It creates no new audit layer and does not increment integration_event_counter.

---

# 9. Integration event counter

A meaningful integration event occurs when two or more previously separate components/boundaries are connected or materially changed together.

Examples that increment:
- Auth + profile persistence;
- provider callback + Ledger;
- payout request + financial reservation;
- Runner + specialist adapter;
- Scheduler + shift handoff;
- Marusya + Tom account/session boundary.

Examples that do NOT increment:
- typo;
- comment;
- formatting;
- report wording;
- rerunning same test with no change;
- packaging-only checksum regeneration without behavior change.

Counter is project-scoped and monotonic.
Counter correction requires evidence and Chef review.

---

# 10. Anti-overengineering rules

1. Three daily operational shifts only: Morning, Day, Night.
2. Sunday Table is weekly correlation/planning, not a fourth shift.
3. No permanent Evening shift.
4. Every shift verifies previous handoff.
5. No material change -> no test storm.
6. Chef selects smallest sufficient brigade.
7. I5 every 5th meaningful integration.
8. I13/CC13 every 13th meaningful integration.
9. Critical/milestone evidence can trigger gates earlier.
10. ALLC is exceptional only.
11. Existing current evidence should be reused, not ceremonially regenerated.
12. Missing evidence is HOLD, not assumed PASS.
13. Stop adding scheduling layers here unless production evidence proves a new need.

## Final operating loop

SUNDAY TABLE
  -> WEEK PLAN

MONDAY MORNING
  -> verify latest NIGHT
  -> consume WEEK PLAN
  -> OPEN

DAY
  -> verify MORNING
  -> WORKING

NIGHT
  -> verify DAY
  -> DEEP HUNT

repeat through active weekdays

SUNDAY TABLE
  -> correlate week
  -> verify closure
  -> forecast I5/I13
  -> plan next week.
