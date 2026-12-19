# BEERLICITY WIN95 UPDATER — SAFETY CONTRACT v0.1

Status: ACTIVE DESIGN CONTRACT
Program: WIN95 Updater
Owner: WIN95
Independent checker: Professor Farnsworth
Final authority: Ilya / Publican

## Purpose
WIN95 Updater checks whether Beerlicity automation, scripts, rules, tests, and operating practices have meaningful improvements available.

It must help the system improve without silently changing project law or breaking known-good behavior.

## Core rule
DISCOVER -> VERIFY -> COMPARE -> RISK CHECK -> CELLAR REVIEW -> APPROVAL -> CONTROLLED UPDATE -> TEST -> RECORD -> ROLLBACK READY

## Allowed automatically
1. Read current WIN95 program registry.
2. Read current script/program versions.
3. Compare versions and hashes.
4. Detect missing or stale program metadata.
5. Detect duplicate/deprecated program entries.
6. Check authoritative release notes or documentation when a real connected source is available.
7. Produce GREEN / YELLOW / RED / HOLD recommendations.
8. Produce compatibility and dependency reports.
9. Prepare an update candidate in a safe staging area.
10. Run non-destructive self-tests against the candidate.
11. Record evidence and proposed changes.
12. Recommend rollback points.
13. Notify the cellar table that a review is needed.

## Never automatic
1. No silent production migration.
2. No automatic Ledger modification.
3. No automatic payout execution.
4. No automatic permanent bans or financial penalties.
5. No automatic policy/consent acceptance.
6. No destructive production cleanup.
7. No automatic replacement of Beerlicity law/rules.
8. No automatic major-version upgrade of critical dependencies.
9. No update that bypasses Professor/Farnsworth self-test.
10. No GREEN/PROVEN result without current evidence.
11. No deletion of the previous known-good version before validation.
12. No update that cannot identify what changed.
13. No final approval without Ilya/Publican when the change is important or risky.

## Decision states
GREEN  = safe candidate; evidence supports compatibility.
YELLOW = useful candidate; human review required.
RED    = dangerous/incompatible/security-sensitive candidate.
HOLD   = insufficient evidence, unresolved dependency, or unclear impact.

## Required update record
For every proposed change:
- program/tool
- current version
- proposed version
- reason
- source/evidence
- dependencies affected
- compatibility result
- security/financial impact
- recommendation
- approval status
- test result
- rollback version
- final outcome

## Reality boundary
A proposal is not an installed update.
A staged candidate is not a production update.
A passing test is not a release approval.
Uncertainty never becomes GREEN.

## Motto
Put it on the cellar table. Show us the evidence.
