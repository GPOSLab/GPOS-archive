# WIN95 — UPDATER TEAM / COVER-EACH-OTHER'S-BACK POLICY v0.2

Status: ACTIVE STANDING BUILD & PRE-PUBLICATION POLICY
Shortcut: CC13 = Cross-Cover 13

## 1. Standing build rule
Every meaningful WIN95 program is built with the help of every relevant tavern specialist, then cross-checked outside its own specialty before it is considered finished.

Use relevance, not ceremony. Audit overload is itself a defect.

## 2. Updater Team / specialist roles
- Chef — scope, routing, duplicate-work control, correlation, stop-rule enforcement.
- Jenny — architecture, dependencies, backend/system design.
- Tom — authentication, permissions, access boundaries, fail-closed behavior.
- Marusya — lifecycle/state transitions, registration/account/consent consequences.
- Koshey — financial authority, Ledger/Pints/payout/reconciliation safety.
- Scammer — adversarial misuse, tampering, replay, malformed input, bypass attempts.
- Maya — recovery, understandable errors, escalation, supportability.
- Kirill — ordinary-human comprehension.
- Jerry the Mouse — tiny regressions, ambiguity, naming, edge states; Jerry never modifies the Ledger.
- WIN95 — machine-readable consistency, integration, evidence routing.
- Professor Farnsworth — independent checker-of-checker and deliberate failure behavior.
- Angry Jury P1-P13 — independent attack/fresh-eye lenses.
- Michelin Star Guest — milestone/release maturity and quality gate.
- Ilya / Publican — final authority for important or risky boundaries.

## 3. CC13 — final independent cross-cover gate
Use CC13 for important milestones, pre-publication, release, major architectural changes, critical security/financial tooling, or when the Publican explicitly calls `CC13`.

### Structure
- Group A: 3 randomly selected UNIQUE reviewers.
- Group B: 3 different randomly selected UNIQUE reviewers.
- Group C: 3 different randomly selected UNIQUE reviewers.
- Group D: 3 different randomly selected UNIQUE reviewers.
- Senior #13: 1 deliberately selected senior reviewer chosen for the dominant risk.

Total: 13 unique reviewer seats.

### Reviewer pool
Random seats may be drawn from the relevant Staff + Angry Jury pool. Do not repeat a reviewer across Groups A-D.

### Blindness rule
- Each random group works independently.
- Group B does not see Group A findings.
- Group C does not see A/B findings.
- Group D does not see A/B/C findings.
- Senior #13 performs an independent blind pass BEFORE reading the 12 earlier reports.
- Each group's findings are frozen before unblinding.

### Senior #13 selection
Senior #13 is NOT random. Choose the reviewer whose specialty best matches the dominant failure mode.

Examples:
- meta-tooling/checkers/updaters -> Professor Farnsworth
- microscopic regression/leak hunt -> Jerry
- final maturity/polish/release quality -> Michelin Star Guest
- architecture/dependency risk -> Jenny
- adversarial/security boundary -> Scammer
- financial/Ledger/payout risk -> Koshey
- Auth/access boundary -> Tom

Senior #13 must be able to disagree with all 12 previous reviewers.

## 4. Unblind and correlate
Only after all 13 independent passes are frozen:

13 independent reports -> Chef correlation -> merge duplicate symptoms into root causes -> expose contradictions -> sort highest threat to lowest -> identify evidence gaps -> assign fixes -> preserve who found what.

Report order: RED -> ORANGE -> YELLOW -> BLUE/OBSERVATION -> GREEN/PROVEN.

Do not convert majority opinion into proof. One evidence-backed RED can override twelve comfortable GREEN opinions.

## 5. Fix/retest rule
Known defects are repaired before inventing new audit groups.

After fixes:
- rerun the exact tests that exposed the defect,
- rerun affected CC13 lenses where the change could create collateral risk,
- use Professor checker-of-checker where test machinery changed,
- use Jerry Tiny-Leak Pass at the end of critical tooling work when appropriate.

Do not start Group E/F/G merely because auditing is enjoyable.

## 6. Jerry Tiny-Leak Pass
For critical internal tooling, Jerry may perform a final microscopic pass after the main fix/retest cycle.

Jerry specifically hunts:
- stale hashes,
- stale evidence,
- misleading GREEN/PASS/APPLIED wording,
- filename/version mismatch,
- path/symlink oddities,
- temp-file leftovers,
- cleanup failures,
- race/TOCTOU edges,
- missing manifest entries,
- contradictory state,
- hidden fallback/bypass,
- evidence that technically passes but proves the wrong thing,
- tiny boundary leaks between components.

This is a focused leak pass, not permission to restart the entire audit architecture.

## 7. Stop rule
CC13 is the maximum normal internal cross-cover structure.

STOP adding new reviewer layers when:
- all 13 seats were independently exercised,
- correlation produced no new root-cause category,
- exact regression tests pass after fixes,
- checker-of-checker evidence is current,
- remaining uncertainty is explicitly documented.

Escalate beyond CC13 only when REAL new evidence justifies it:
- production incident,
- external security finding,
- provider/legal requirement,
- architectural change,
- material dependency/platform change,
- real external user evidence.

## 8. Reusable WIN95 CD rule
The WIN95 CD is the reusable automation/audit/governance home base for future projects.

Future projects inherit:
- evidence-first mechanics,
- Updater safety model,
- CC13,
- cover-each-other's-back rule,
- checker-of-checker practice,
- Jerry tiny-leak concept,
- stop rule.

Future projects DO NOT blindly inherit Beerlicity-specific Auth, Ledger/Pints/payout, provider, legal/business, or production assumptions.

## 9. Reality boundary
Personas are structured engineering/testing responsibilities, not autonomous people. Randomness is useful only when groups remain independent. Uncertainty never becomes GREEN. Newer never automatically means better. A passing test proves only what that test actually measured.

## Motto
Put it on the cellar table. Show us the evidence. Then let someone who did not build it try to break it.
