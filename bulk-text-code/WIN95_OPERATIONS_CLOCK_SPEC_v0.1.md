# WIN95 OPERATIONS CLOCK / SHIFT SCHEDULER SPEC v0.1

Status: PLANNED — DO NOT MARK ACTIVE_VERIFIED
Depends on: Generic Test Execution Framework, Chef, Registry, handoff schemas.

## Purpose
One scheduler controls Morning, Day, Night and Sunday Table.
Do not build one scheduler per shift.

## Responsibilities
- resolve configured schedule windows;
- launch one shift job at a time;
- load prior handoff;
- enforce previous-shift verification;
- call Generic Runner for selected checks;
- write immutable shift result/handoff artifact;
- update integration counter transactionally;
- prevent duplicate concurrent shift execution;
- support missed-run recovery;
- support manual read-only `EVENING STATUS`;
- run Sunday Table weekly;
- expose health/status to Morning Opening Health.

## Concurrency
A project/shift lock prevents overlapping runs for the same project.
Missed shift does not fabricate evidence.
Next shift receives continuity HOLD and may do safe read-only work.

## Scheduling semantics
Exact clock times are configuration, not hard-coded policy.
Default conceptual cadence:
- Morning: active weekdays, after latest Night handoff;
- Day: active weekdays during work period;
- Night: existing configured unattended window;
- Sunday Table: once weekly after the evidence window closes.

No permanent Evening schedule.

## Failure behavior
- scheduler crash -> recorded FAILED_RUN;
- missing previous handoff -> continuity HOLD;
- Runner failure -> preserve partial evidence, no GREEN;
- specialist unavailable -> HOLD affected conclusion only;
- no material change -> lightweight no-change handoff, not empty silence.

## Integration threshold behavior
Scheduler reads integration counter:
- on 5th threshold -> request I5;
- on 13th threshold -> request I13/CC13;
- overlap -> composite gate, no duplicate test storm.

## Stop rule
Scheduler orchestrates existing controls. It must not become a second Chef, second Registry, or second test engine.
