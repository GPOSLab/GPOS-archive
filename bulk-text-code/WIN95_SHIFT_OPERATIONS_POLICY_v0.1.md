# WIN95 SHIFT OPERATIONS POLICY v0.1

Status: WIRED / SCHEDULER-NOT-YET-ACTIVE
Scope: Morning Shift + Day Shift + existing Night Shift
Owner: Chef + WIN95
Rule: Every shift verifies the previous shift before doing its own work.

## Core continuity rule

Previous shift -> HANDOFF REPORT -> Current shift verifies handoff -> Current shift performs its own narrow job -> New handoff report.

The shift chain is:

NIGHT -> MORNING -> DAY -> NIGHT

There is deliberately NO permanent Evening Shift.

An optional evening/manual status request may be used by the Publican, but it does not become a fourth audit layer.

## Why handoffs are NOT Registry dependencies

Morning, Day, and Night form a repeating operational cycle. Encoding them as direct Registry dependencies would create a circular dependency.

Instead, continuity is runtime evidence:
- each shift declares previous_shift
- each shift consumes previous_handoff_id
- each shift verifies the prior report
- unresolved RED/HOLD/ORANGE items must be carried forward
- completed claims require evidence_refs
- missing prior handoff means continuity is HOLD, not GREEN

## Mandatory previous-shift verification

Before a shift may call its continuity GREEN it must check:

1. Previous handoff exists.
2. Handoff belongs to the expected previous shift.
3. Handoff evidence is current.
4. Every claimed completed job has evidence_refs.
5. Every unresolved RED/HOLD/ORANGE item is carried forward.
6. No blocker disappeared without resolution evidence.
7. Any contradiction is sent to Chef.
8. Current shift records a new handoff for the next shift.

A missing/invalid handoff does NOT stop safe read-only inspection, but the shift may not report full operational GREEN.

---

# MORNING SHIFT — OPEN THE PUB

Purpose:
Verify Night Shift, establish the current truth, and create a small work queue for Day Shift.

Morning is LIGHT. It does not repeat Night's deep audit.

## Morning jobs

M1. Night Handoff Verification
- Verify Night report and evidence.
- Confirm Night actually ran the checks it claims.
- Carry every unresolved RED/HOLD/ORANGE forward.
- Flag stale or contradictory Night conclusions.

M2. Opening Health
- Registry health.
- Failed/aborted WIN95 jobs.
- Missing/stale evidence.
- Broken package/hash references if a package changed.
- New blocker since Night finished.

M3. Change Delta
- Identify what materially changed since the prior Day/Night cycle.
- No change = do not manufacture work.
- Material change = route only relevant specialists.

M4. Priority Triage
Chef creates a short Day queue ordered:
RED -> ORANGE -> YELLOW -> BLUE -> GREEN.
Default maximum: 5 active priority items.
Anything else remains backlog rather than waking the entire pub.

M5. Day Brief / Handoff
Produce the Morning -> Day handoff:
- what Night proved
- what remains unresolved
- what changed
- top Day priorities
- relevant specialists
- exact evidence references

## Morning must NOT
- run C2/13x13 by default
- run CC13 by default
- rerun all specialists
- make production changes
- touch Ledger/Pints/payouts
- create work merely because the queue is empty

---

# DAY SHIFT — WORKING SHIFT

Purpose:
Verify Morning, watch active construction, and test only the parts that changed.

Day is the main weekday construction/QA companion while the Publican is away.

## Day jobs

D1. Morning Handoff Verification
- Verify Morning handoff and evidence.
- Confirm Morning did not drop a Night blocker.
- Confirm priorities are still relevant.
- Reclassify only when new evidence exists.

D2. Active-Work Watch
Identify actual changed work:
- scripts
- adapters
- migrations
- backend rules
- frontend flow
- configuration
- evidence/contracts
- package/Registry changes

No material change = no unnecessary test storm.

D3. Risk-Selected Specialist Checks
Chef selects only relevant staff.
Examples:
- architecture/migration -> Jenny
- Auth/access -> Tom
- account lifecycle -> Marusya
- financial/invariants -> Koshey
- adversarial/security -> Scammer
- recovery/support -> Maya
- patron UX -> Jerry + Kirill
- checker/test machinery -> Professor

D4. Targeted Regression / Integration
- Recheck the changed area and immediate neighbors.
- Use I5 when a meaningful integration boundary is crossed.
- Do NOT use I13/CC13 for routine small changes.
- I13/CC13 is reserved for milestone/freeze/release or genuine high-risk evidence.

D5. Chef Correlation
- Deduplicate symptoms.
- Preserve contradictions.
- One evidence-backed RED overrides many Greens.
- Uncertainty never becomes GREEN.
- Produce clear root causes and next actions.

D6. Night Attack List
Prepare Day -> Night handoff:
- exact changes made/observed
- tests already run
- unresolved items
- suspicious edges
- areas Night should attack deeply
- areas already proven and NOT worth re-running

## Day must NOT
- run ALLC automatically
- wake every staff member
- promote a Morning assumption to proof
- hide unresolved RED/HOLD
- approve production/release
- touch Ledger/Pints/payouts unless an authorized future tool specifically permits it

---

# NIGHT SHIFT — DEEP HUNT (existing)

Night remains the heavy unattended shift.

New wiring rule:
N1. FIRST verify the Day -> Night handoff.

Then Night may:
- attack changed/high-risk areas deeply
- use NS / NS+NG
- hunt stale evidence, contradictions, regressions, tiny leaks
- run broader checks only when risk/necessity justifies them
- prepare Night -> Morning handoff

Night must not blindly repeat Day's already-proven low-risk checks.

---

# Optional Evening

No permanent Evening Shift.

When useful, the Publican may request:
EVENING STATUS

This is only a human-facing summary of:
- Day findings
- unresolved blockers
- what Night will check

It performs no additional audit layer.

---

# Anti-overengineering rules

1. A shift has a different purpose; shifts are not duplicate audits.
2. Previous-shift verification is mandatory.
3. No change -> no test storm.
4. Chef selects relevant specialists only.
5. I5 is meaningful-integration control.
6. I13/CC13 is milestone/high-risk/freeze control.
7. ALLC is exceptional, not routine.
8. Known defects are fixed before inventing more checks.
9. Evidence before confidence.
10. Shift continuity can be HOLD while safe read-only work continues.
11. No hidden dropped blockers.
12. No permanent Evening layer unless future evidence proves a need.
13. Stop adding shifts here.

## Operational loop

NIGHT
  -> verify DAY
  -> deep hunt
  -> handoff

MORNING
  -> verify NIGHT
  -> opening health + triage
  -> handoff

DAY
  -> verify MORNING
  -> targeted active-work checks
  -> handoff

repeat.
