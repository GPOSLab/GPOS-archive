# WIN95 JERRY + KIRILL — PATRON / TINY-MOUSE LAB CONTRACT v0.2

Status: RELEASE CANDIDATE
Implementation: Jerry + Kirill v0.5
Shortcut: JK
Parent: WIN95

## Purpose
This lab proves that a user-facing path is understandable, reachable, truthful, recoverable and consistent across declared device variants.

Kirill asks:
> Could a normal patron understand what happens next?

Jerry asks:
> What tiny contradiction could make a technically passing screen practically wrong?

## Evidence chain
A HIGH/CRITICAL patron proof cannot rely on one happy-path screenshot.

The lab structurally binds:
FLOW -> PERSONA -> TARGET ACTION -> VISIBLE STATE -> FAILURE -> RECOVERY -> PARITY -> CHEF

Every flow, recovery, state and parity case requires its own unique proof_id.
Cross-type proof-ID reuse is HOLD.

## Flow proof
Each flow requires:
- known persona
- known start state for the surface
- expected_next
- observed_next
- specific target_ref
- target_action_ref matching expected_next
- instruction_text
- instruction_action_ref matching expected_next
- reachable next control
- current evidence

Missing next control is RED.
Disabled next control is ORANGE.
Instruction/target mismatch is ORANGE.
A blocker message contradicting an enabled next control is ORANGE.

## Persona coverage
Coverage is risk-selected, not every-persona x every-state combinatorics.

HIGH currently requires flow evidence for:
- returning_patron
- confused_patron
- mobile_patron

HIGH also requires:
- state evidence for those personas
- recovery evidence for returning + confused patrons
- parity evidence for mobile patron

CRITICAL broadens the required persona set.

This is deliberate coverage without audit explosion.

## Visible state proof
Beerlicity surfaces define required visible states.

Each state is bound to:
- exact flow
- exact persona
- state_name
- message_kind
- current evidence

Message semantics are structured.
Examples:
- success -> success message kind
- failure/validation_error/expired -> error
- loading -> loading
- pending -> pending
- empty/default -> neutral

Semantic contradiction is RED.
Stale success is RED.
Missing/misleading visible state is ORANGE/HOLD depending on evidence.

Repeated state names are legitimate across different flow/persona contexts.
Only duplicate exact state context is invalid.

## Recovery proof
Recovery is bound to a real tested failure state for the same flow/persona.

It proves:
- error understandable
- retry/back/recovery path exists
- no stale/false success remains
- intended patron state/data survives
- current evidence exists

No recovery path or false success -> RED.
State/data loss -> ORANGE.
Unproven HIGH recovery -> HOLD.

## Parity proof
Parity is bound to a real flow/persona/state.

Known variants:
- desktop
- tablet
- mobile

HIGH/CRITICAL currently require desktop/tablet/mobile coverage.

Functional mismatch -> ORANGE.
Content/guidance drift -> YELLOW.
Unreachable next action on one variant -> RED.

## Routing
Surface/domain routing is explicit.

Examples:
- auth/session -> Tom
- account lifecycle/registration -> Marusya
- rewards/till/financial -> Koshey
- support/recovery -> Maya
- architecture/state-machine -> Jenny
- security/abuse misleading state -> Scammer
- correlation -> Chef
- high/critical checker integrity -> Professor

Unknown HIGH/CRITICAL patron domains -> HOLD.

## Safety
Jerry + Kirill are read/report-only.

They may NOT:
- modify Ledger/Pints/payouts
- change Auth/RLS
- mutate production data
- accept policy/consent
- approve release

Jerry may never modify the Ledger.

## Integration gates
I5:
instruction -> action -> truthful state -> recovery -> parity -> Chef correlation

I13:
4 blind random groups x3 unique reviewers + Senior #13 under CC13 independence rules.

I5 and I13 are evidence gates, not ceremonial counts.

## Stop rule
Passing current I5 + deep matrix + I13 + final package seal means no unresolved release-blocking defect was found in the declared scope.

It does not mean every future UI state is automatically proven.

## Motto
If the patron has to guess, it is not done.
