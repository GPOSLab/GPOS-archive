# WIN95 BUILD ROADMAP — AFTER v0.17

Status date: 2026-09-07
Current base: BEERLICITY_WIN95_CD_v0.17
Next build target: Marusya Account / Lifecycle Adapter

## ACTIVE_VERIFIED / integrated

1. Updater — ACTIVE_VERIFIED
2. Program/Test Registry & selector — integrated
3. Chef Dispatch & Correlation Engine — ACTIVE_VERIFIED
4. Jenny Architecture / Migration Guard — ACTIVE_VERIFIED
5. Tom Front Door / Auth / RLS Lab — ACTIVE_VERIFIED
6. Koshey Treasury / Ledger / Pints / Payout Proof Lab — ACTIVE_VERIFIED
7. Scammer Devil's Workbench — ACTIVE_VERIFIED
8. Jerry + Kirill Patron / Tiny-Mouse Lab — ACTIVE_VERIFIED
9. Professor + CC13 + Michelin Star Gate — ACTIVE_VERIFIED
10. Generic Test Execution Framework / Runner v0.3 — ACTIVE_VERIFIED
    - false-GREEN regression 13/13
    - I5 5/5
    - Deep 52/52
    - I13/CC13 GREEN
    - Jerry external package seal CLEAN

## Integrated routines; executable scheduler still pending

11. Shift Operations System — INTEGRATED ROUTINES
    - Night Shift / NS
    - Morning Shift / OPEN
    - Day Shift / WORKING
    - Sunday Table / WEEKLY
    - every shift verifies previous shift handoff
    - Sunday full staff + Angry Jury P1-P13 + WIN95 round table
    - Sunday next-week planning
    - I5 every 5th meaningful integration
    - I13/CC13 every 13th meaningful integration
    - no permanent Evening Shift; EVENING STATUS only

The routines are Registry-integrated and policy-wired.
They are not yet automatically scheduled because Operations Clock is not built.

## Remaining finite pre-backend build

12. Marusya Account / Lifecycle Adapter — NEXT
    Scope:
    registration, verification, account-state transitions, consent/account lifecycle,
    correction/deletion, restriction/suspension/appeal handoffs, recovery initiation.
    Must cooperate with Tom and Maya without duplicating them.

13. Maya Support / Recovery Adapter
    Scope:
    support tickets, Missing Pints, disputes, communications, escalation,
    recovery evidence, patron-visible resolution.
    Must cooperate with Koshey, Tom, Marusya and Jerry/Kirill.

14. WIN95 Operations Clock / Shift Scheduler
    One scheduler for Morning / Day / Night / Sunday.
    Uses Generic Runner.
    Enforces handoffs, locks, missed-run behavior and integration thresholds.
    Does not become a second Chef.

15. Whole-machine final integration / reusable Gold Master
    Registry -> Runner -> specialists -> shifts -> Chef -> I5/I13 as applicable
    -> Professor/CC13 -> Michelin -> Jerry external seal.
    Rebaseline C1/C2/C3/C4/C5/ALLC/XC5/FR/SRC/LIVE/NS/NG/NS+NG.
    Freeze only with 0 RED / 0 HOLD and documented intentional residual yellows.

## Stop rule

After step 15, stop pre-building infrastructure and return to the Beerlicity backend.

Future WIN95 changes should be driven by real backend/project evidence, not by inventing more layers.
