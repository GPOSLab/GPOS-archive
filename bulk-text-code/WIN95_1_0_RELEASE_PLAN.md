# WIN95 1.0 — CLEAN BASELINE RELEASE PLAN

Status: PRE-1.0 BUILD
Current base: WIN95 / Beerlicity CD v0.17
Goal: a finite, reusable engineering-control baseline before returning to Beerlicity backend.

## Versioning decision

The current 0.x series is the construction history.

The first clean reusable baseline will be named:

**WIN95 1.0**

After 1.0:
- 1.0.x = fixes with no architectural expansion;
- 1.1 = meaningful backward-compatible capability;
- 2.0 = only a genuine architecture/boundary change.

Do not create version bumps merely because a report was rerun.

## 1.0 inclusion boundary

### Already complete / integrated

1. Updater / governed change control
2. Program/Test Registry
3. Evidence/provenance machinery
4. Chef Dispatch & Correlation
5. Jenny Architecture/Migration
6. Tom Auth/Access/RLS
7. Koshey Financial/Ledger/Pints/Payout proof
8. Scammer adversarial proof
9. Jerry + Kirill patron/tiny-regression proof
10. Professor / CC13
11. Michelin Star Gate
12. Generic Runner v0.3
13. Shift Operations policies:
    - Morning
    - Day
    - Night
    - Sunday Table
    - Sunday full crew round table
    - weekly plan
    - I5/I13 integration counter

### Must still be built before WIN95 1.0

14. Marusya Account / Lifecycle Adapter
15. Maya Support / Recovery Adapter
16. Operations Clock / Shift Scheduler
17. Standards Baseline Pack
    - security verification requirements
    - secure-development process mapping
    - software-supply-chain/provenance mapping
    - SBOM/component-inventory guidance
    This is a POLICY/REFERENCE PACK, not another execution engine.
18. Whole-machine integration and old-audit rebaseline
19. Final Michelin release gate
20. Final external Jerry package seal

## Explicitly NOT required for 1.0

- a permanent Evening shift;
- another audit layer above Michelin;
- a new persona merely to fill a role;
- arbitrary plugin execution;
- a deployment engine inside Runner;
- automatic production mutation;
- every possible future website/mobile/desktop adapter;
- speculative future-domain checkers.

Those belong to project adapters or future evidence-driven releases.

## Build order

### STEP A — Marusya
Process:
Account lifecycle state machine and transition proof.

Interfaces:
Tom <-> Marusya <-> Maya
Scammer attacks lifecycle transitions.
Jerry/Kirill verify patron-visible lifecycle states.

### STEP B — Maya
Process:
Support, recovery, dispute, Missing Pints, escalation and resolution proof.

Interfaces:
Maya <-> Koshey for financial disputes
Maya <-> Tom/Marusya for account recovery
Maya <-> Jerry/Kirill for patron comprehension

### STEP C — Operations Clock
Process:
Schedule Morning/Day/Night/Sunday using Generic Runner.

Responsibilities:
- load previous handoff;
- acquire project/shift lock;
- run correct shift;
- record missed/deferred shift;
- enforce 5th/13th integration thresholds;
- never select risk independently of Chef;
- never mutate production.

### STEP D — Standards Baseline Pack
Process:
Map existing WIN95 controls to current external engineering/security practices.
Only gaps that materially improve our work become actions.
Do not build duplicate controls just to match a checklist name.

### STEP E — Whole-machine integration
Process:
Registry -> Chef -> Runner -> specialists -> shift handoffs -> weekly planning
-> I5/I13 where applicable -> Professor/CC13 -> Michelin -> Jerry.

Rebaseline:
C1 / C2 / C3 / C4 / C5 / ALLC / XC5 / FR / SRC / LIVE / NS / NG / NS+NG.

### STEP F — Freeze WIN95 1.0
Pass criteria:
- 0 RED
- 0 HOLD
- all residual YELLOW explicitly classified and intentional
- exact package inventory and hashes
- rollback base retained
- final Michelin GREEN
- final Jerry external 13/13 CLEAN
- current roadmap says backend is next

Then STOP infrastructure work and return to Beerlicity backend.

## Reuse model after 1.0

WIN95 1.0 Core:
change control + registry + evidence + runner + orchestration + shifts + gates.

Project adapters:
Beerlicity-specific Auth, finance, account, support, provider, frontend, etc.

Future project:
reuse only relevant Core + relevant adapters.
Do not force Beerlicity assumptions onto mobile apps or unrelated software.

## Next immediate step

**Marusya Account / Lifecycle Adapter.**
