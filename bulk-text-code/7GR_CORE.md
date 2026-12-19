# 7%GR CORE — Golden Standard Governance Engine

Status: UNIVERSAL CORE FOUNDATION — v0.1
Scope: Cross-project governance layer for software, backend/database, websites/UI, documents/PDFs, research, tools, scripts, workflows, audits, builds, releases, and future reusable systems.

## 1. Identity

7%GR is not a project persona, not a Beerlicity-only rule, and not another audit team.

It is a compact universal governance kernel that defines:
- how work is classified;
- what evidence is required;
- how remediation is handled;
- how priorities are ranked;
- when progression is allowed, held, or blocked.

Project-specific requirements belong in profiles/adapters. The core itself stays small.

## 2. Authoritative operational states

Only four colors are governance states:

- 🟢 GREEN — safe, compliant, verified, approved, or eligible for normal progression/automation.
- 🟡 YELLOW — caution, uncertainty, incomplete evidence, or bounded concern; investigate and improve toward GREEN where practical.
- 🟠 ORANGE — significant concern or elevated risk; focused review/remediation is required before normal progression.
- 🔴 RED — blocked, failed, unsafe, or requires explicit escalation/authorization.

Secondary annotation colors are not governance states:
- 🟣 PURPLE — future idea, optional upgrade, design thought, or note worth preserving.
- 🔵 BLUE — neutral information, architecture note, or context.

Supporting symbols such as ✅ ⚠️ ⛔ may be used visually but do not create extra status levels.

## 3. Evidence law

Evidence before confidence.

No evidence = no GREEN.

Evidence must be appropriate to the domain and can include tests, diffs, logs, inspections, source references, reproducible checks, hashes, screenshots, measurements, visual QA, or other concrete proof.

Unknown, stale, incomplete, or contradictory evidence must remain visible and may force YELLOW, ORANGE, or RED.

## 4. Separation of powers

- 7%GR CORE defines the standard.
- A Bouncer/enforcement gate applies the standard.
- Auditors/tests gather findings.
- A Remediator performs eligible repairs.
- Evidence proves the resulting state.

No component may invent evidence, silently downgrade risk, or bypass a higher-risk state.

## 5. Execution semantics

### 🟢 GREEN
- Proceed.
- Automate eligible work inside established boundaries.
- Preserve proven-good behavior.

### 🟡 YELLOW
- Investigate first.
- Automate only the portion that can be made safe, bounded, reversible, and evidenced.
- Work toward GREEN where practical.
- Carry residual uncertainty explicitly.

### 🟠 ORANGE
- Hold normal progression of the affected work.
- Perform focused diagnosis/remediation.
- Require stronger evidence before reclassification.
- Do not treat as routine automation.

### 🔴 RED
- Block normal progression.
- Do not silently execute or override.
- Escalate or require explicit authorization where appropriate.
- Reclassify only after the blocking condition is actually resolved and evidenced.

## 6. Universal assessment contract

Every meaningful 7%GR assessment should answer:

1. What is the work item?
2. What profile/domain applies?
3. What action is requested?
4. What evidence is available?
5. What was checked?
6. What passed?
7. What failed or remains unknown?
8. What was remediated?
9. What residual risk remains?
10. What is the final GREEN/YELLOW/ORANGE/RED state?
11. Is progression/release ALLOW, HOLD, or BLOCK?

## 7. Ranked opinion / priorities rule

Where ranking is useful, findings and recommendations are ordered from most important to least important.

Default order:
1. 🔴 RED blockers/emergencies.
2. Evidence gaps that prevent a trustworthy decision.
3. 🟠 ORANGE material problems.
4. 🟡 YELLOW improvements/uncertainty.
5. 🟢 GREEN strengths worth preserving/automating.
6. 🟣 PURPLE future ideas/optional upgrades.

Rules:
- A future idea never outranks an evidence-backed current RED/ORANGE issue.
- Deduplicate overlapping findings.
- Separate root causes from symptoms.
- Preserve evidence-backed minority objections.
- Where useful, organize work as NOW / LATER / PARK / DO NOT DO.
- Prefer at most 5 PRIMARY and 3 SECONDARY priorities plus DEFERRED unless the task genuinely needs more.
- Avoid fake numerical precision.

## 8. Remediation cycle

Detect -> classify -> investigate -> remediate eligible work -> retest -> reclassify -> record evidence -> ALLOW/HOLD/BLOCK.

A finding is not closed merely because a change was made. The resulting state must be verified.

## 9. Profiles / adapters

The core remains universal. Domain requirements live in profiles/adapters.

Initial profile families:
- software/build
- backend/database
- security
- website/UI
- documents/PDF
- research
- data
- tooling/scripts
- deployment/release

Profiles may add checks but may never weaken the evidence law or redefine RED as safe.

## 10. Certification output

A 7%GR result should record:
- status;
- profile/domain;
- evidence summary;
- findings;
- remediation performed;
- residual concerns;
- progression/release decision;
- source/revision where available.

## 11. Inheritance

Future projects inherit 7%GR by reference.

A new project should not reimplement 7%GR philosophy independently. It should declare:
- the 7%GR core version;
- relevant profile(s);
- local boundaries/exceptions;
- evidence sources;
- enforcement level.

## 12. Future interfaces

Possible future interfaces:
- `7gr check`
- `7gr audit`
- `7gr remediate`
- `7gr status`
- `7gr certify`

These are optional future interfaces, not a requirement to build runtime machinery immediately.

## 13. Self-governance and anti-overengineering

Changes to 7%GR CORE must themselves be reviewed for impact, compatibility, evidence, and versioning.

Do not turn 7%GR into:
- a giant monolithic application;
- another fictional staff member;
- a duplicate of existing tools;
- a mandatory ceremony that blocks productive work.

Use small profiles, gates, evidence contracts, and adapters only where they add real value.
