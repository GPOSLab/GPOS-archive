# WIN95 INTEGRATION COUNTER POLICY v0.1

## Purpose
Make the Publican's 'every 5th and every 13th integration' rule explicit and machine-checkable.

## Counter
`integration_event_counter` is:
- project-scoped;
- monotonic;
- incremented only by meaningful integration events;
- carried through every shift handoff;
- reviewed by Chef when corrected.

## Meaningful integration
Increment when a change connects or materially changes two or more engineering boundaries/components.

Do not increment for cosmetic edits, comments, documentation-only wording, or repeated test execution with unchanged behavior.

## Gates
At counts 5,10,15,...:
- run I5 across the relevant integration boundary.

At counts 13,26,39,...:
- run I13 / CC13 across the relevant integrated scope.

At overlapping counts such as 65:
- perform one coordinated composite gate;
- do not duplicate identical checks;
- preserve both I5 handoff proof and I13 independence proof.

High-risk/milestone/release evidence may trigger either gate earlier.

## Shift behavior
Morning:
- verifies counter continuity.

Day:
- increments for meaningful integrations;
- triggers scheduled I5/I13 thresholds.

Night:
- verifies the counter and may challenge questionable increments/omissions.

Sunday:
- audits weekly counter continuity and forecasts the next 5th/13th thresholds.
