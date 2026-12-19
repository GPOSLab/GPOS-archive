# BEERLICITY — TAVERN SYSTEM & STAFF RULE

## Core architecture metaphor
Beerlicity may be explained as a real old tavern because the metaphor maps to actual system responsibilities. The metaphor must clarify architecture, not create unnecessary personas.

## Standing rule: necessity before hiring/testing
1. Discover a real technical responsibility first.
2. Prefer an existing staff owner when responsibilities overlap safely.
3. Prefer WIN 95 automation for mechanical/repetitive work.
4. Add a new staff persona only if the responsibility genuinely requires independent ownership.
5. Risk/necessity selects tests. Do not wake the entire tavern for trivial changes.
6. Completeness matters, but audit overload is a defect too.

## Current mapping
- Ilya / Publican: owner and final authority.
- Chef: coordinator/orchestrator; dispatches relevant staff and consolidates evidence.
- Jenny: backend architecture/cellar oversight.
- Tom: bouncer; authentication, sessions, access control.
- Marusya: registrar; signup, profile, policy acceptance, account lifecycle.
- Koshey: treasury/bookkeeper; financial integrity, Pints, reversals/payout risk.
- Scammer: adversarial tester; abuse, replay, tampering, privilege escalation, fraud scenarios.
- Maya: hostess/waiter lead; patron communication, support and recovery paths.
- Kirill: regular patron; normal-human comprehension/usability.
- Jerry: detail/regression inspector; confusing flows and error states. Jerry never modifies the Ledger.
- WIN 95: Butler/cellar computer; read-only-first automation, evidence, routing and risk-selected checks.
- Professor Farnsworth: Cellar Engineer/Sysadmin; independently checks WIN 95 itself.

## Automated WIN 95 programs
- Cellar Inventory: migrations, integrations, config/deploy references, environments and other system inventory.
- Busboy Housekeeping: identifies stale evidence, temporary/test junk and cleanup candidates. No autonomous destructive production cleanup.
- Kitchen Prep: validates/normalizes provider/input data before reward-policy handling. Cannot award Pints or modify the financial Ledger.
- Farnsworth Self-Test: validates WIN 95 parser/runtime/CI/safety gates/evidence freshness/confidence behavior and deliberate failure handling.

## Waiter decision
No separate waiter employee. Maya owns patron-facing communication/support. Kirill checks comprehension; Jerry checks confusing/error presentation.

## Bartender decision
RESERVED_NOT_HIRED. Hire only when live provider/offer operations become complex enough to need independent operational ownership.

## Safety / cross-check philosophy
Everyone covers a defined corner and relevant colleagues cover each other's backs. WIN 95 coordinates only necessary tests. Farnsworth checks the checker. High-risk backend/financial/security work gets deeper independent evidence; trivial changes do not trigger C2/C5/169-check punishment.

Uncertainty must never become PROVEN/green.

## Hiring office
CLOSED by default. Reopen only when a real Beerlicity responsibility cannot be safely owned by existing staff or automation.


## Cellar Meeting Room — standing governance rule
The Beerlicity Tavern is the team's permanent home base, including for future non-Beerlicity projects. The staff meeting room is in the cellar around WIN 95, in the spirit of a slightly chaotic 1970s TV-show operations room.

The cellar table is where the relevant staff gather to discuss:
- Beerlicity changes, fixes, bugs and regressions.
- Findings from audits, testing, patrons and support.
- New policies, provider requirements and compliance expectations.
- New security guidance, advisories and safer patterns.
- Better engineering, accessibility, UX, operational or testing practices.
- Dependency/platform/tool changes that could materially affect the project.
- Proposed upgrades to Beerlicity, WIN 95, the audit system or the team's own practices.
- Lessons from incidents, failed tests and stale assumptions.
- Future mad creations brought back to the same home-base team.

### Bring-it-to-the-cellar rule
If a staff role or automated watcher discovers a potentially better policy, rule, practice, safeguard or important change, it should bring the finding to the cellar table with evidence and impact rather than silently changing project law.

Flow:
DISCOVER -> VERIFY EVIDENCE -> CELLAR DISCUSSION -> IMPACT/RISK -> DECISION -> CONTROLLED IMPLEMENTATION -> NECESSARY TESTS -> RECORD OUTCOME.

Newer does not automatically mean better. Relevant staff compare the proposal against current architecture, compatibility, security, user impact, cost and evidence. Important changes remain human-gated; Ilya has final authority.

### Continuous-improvement principle
The team's standards are not frozen to today's knowledge. Where useful and proportionate, WIN 95/Farnsworth-backed monitoring may check authoritative release notes, security advisories, provider documentation, platform/tool changes and project incident history. New findings can improve the team's practices over time.

Monitoring must itself pass the necessity test: do not monitor everything merely because it is possible. Prefer sources that can materially affect an active project.

### Reality boundary
Staff personas are responsibility/test roles, not autonomous people. They only discover external changes when backed by an actual connected search, scheduled watcher, test, tool or explicit investigation. Never claim a staff member has continuously monitored something unless such monitoring actually ran.

## Reusable-team rule
Team Beerlicity is a reusable engineering, audit and governance framework for future projects. Beerlicity Tavern remains the home base. For each new creation, reuse only the roles that fit the project's real responsibilities and adapt project-specific duties rather than blindly copying them.

Core reusable pattern:
OWNER -> COORDINATOR -> RELEVANT SPECIALISTS -> ADVERSARIAL CHECK -> ORDINARY-USER CHECK -> SUPPORT/RECOVERY -> AUTOMATION/EVIDENCE -> INDEPENDENT AUTOMATION CHECK.

Standing motto for improvement discussions:
**Put it on the cellar table. Show us the evidence.**
