# 7%GR CORE — Golden Standard Governance Engine

Status: UNIVERSAL CORE — v0.3
Scope: Project-neutral governance for software, tools, research, documents/PDFs, data, security, builds, releases, study systems, workflows, and future projects.

## 1. Identity and boundary
7%GR is a universal governance kernel, not a project persona and not a project-specific rulebook. Project/domain detail belongs in profiles and adapters. The core defines classification, evidence, readiness, remediation, priorities, progression, and communication.

## 2. Authoritative operational states
Only four colors are governance states:
- 🟢 GREEN — sufficiently evidenced, safe/compliant, ready, or eligible for normal progression/automation.
- 🟡 YELLOW — uncertainty, incomplete evidence, bounded concern, or improvement still needed; investigate and safely move toward GREEN.
- 🟠 ORANGE — material/consequential concern; hold normal progression and perform focused diagnosis/remediation.
- 🔴 RED — blocked, failed, unsafe, conflicting, or requires explicit escalation/authorization.
Annotations only: 🟣 PURPLE = future/optional idea; 🔵 BLUE = neutral context/architecture.

## 3. Evidence law and evidence strength
Evidence before confidence. No evidence = no GREEN. Unknown, stale, incomplete, or contradictory evidence remains visible.
Evidence strength:
- A — direct practical proof: test, measurement, observed result, reproducible run, verified artifact.
- B — strong authoritative external evidence: current official documentation, standard, mature engineering practice, high-quality research.
- C — reasoned judgment: technically supported but not yet demonstrated in the present environment.
- D — hypothesis: worth investigating; never treated as proven.
A lower-strength claim may still be useful, but its uncertainty must remain explicit.

## 4. 7% readiness and stop rule
A thing is never simply “7% ready.” State: **7% ready for [defined next job], under current conditions, based on current evidence.**
Readiness checks:
1. Define the next actual job.
2. Establish current state/version/boundaries.
3. Identify only materially necessary capability.
4. Confirm clear ownership/authority.
5. Confirm explicit must-not-do boundaries.
6. Confirm relevant knowledge/requirements are current enough.
7. Confirm required tools/evidence sources work; PLANNED is not READY.
8. Confirm dependencies and handoffs.
9. Prove the normal path.
10. Check relevant failure paths.
11. Bound safety/damage/blast radius.
12. Confirm evidence freshness and contradictions.
13. Stop Check: if one more addition would not materially reduce real risk or close a real gap, STOP PREPARING and do the work.
Critical failures do not average away.

## 5. Risk-proportional depth
Assurance depth follows consequence, uncertainty, reversibility, scope, and evidence freshness. Small reversible low-risk work gets light assurance. Security, safety, financial, privacy, irreversible, release-critical, or high-blast-radius work gets deeper proof and independent challenge where useful. Do not run maximal ceremony on trivial work.

## 6. Separation of powers
- CORE defines the standard.
- Bouncer/enforcement applies the standard.
- Auditors/tests gather findings.
- Remediator performs eligible repairs.
- Evidence proves resulting state.
No component may invent evidence, silently downgrade risk, bypass a higher-risk state, or grant itself new authority.

## 7. Execution semantics
### 🟢 GREEN
Proceed. Automate eligible bounded work. Preserve proven-good behavior.
### 🟡 YELLOW
Investigate first. Automate only the safe, bounded, reversible, evidenced portion. Carry residual uncertainty.
### 🟠 ORANGE
Hold affected progression. Diagnose/prototype/isolate. Require stronger evidence before reclassification.
### 🔴 RED
Block normal progression. Never silently execute/override. Reclassify only after the blocker is actually resolved and evidenced.

## 8. Baseline → change → measure
For meaningful changes: define what “better” means and establish a useful baseline where practical; make the smallest sufficient controlled change; then measure/verify the result against the baseline or acceptance criteria. Do not call a change an improvement merely because it was completed.

## 9. Recovery and reversibility
Consequential changes should have a practical recovery path whenever feasible: rollback, checkpoint, backup, staged release, isolation, or documented restoration procedure. If recovery is impossible, increase assurance depth before action and make irreversibility explicit.

## 10. Root-cause learning and post-change assurance
Do not only repair the symptom. Ask why the failure was possible, where else the same class can exist, and whether a test/rule can prevent recurrence. A successful change is not assumed to stay good forever.

### Standard revalidation rule
Core rules and important controls are not sacred merely because they already exist. Revalidate them when material new evidence, changed dependencies/standards/interfaces, repeated field failure, stale assumptions, or a demonstrably safer/simpler alternative creates a real reason to question them.

Revalidation must:
1. start from the currently released rule and its evidence;
2. identify the concrete trigger for review;
3. compare KEEP vs AMEND vs RETIRE;
4. require stronger evidence for any change that could weaken safety, evidence quality, reversibility, or compatibility;
5. preserve the prior released version and make rollback possible by version selection;
6. retest affected universal contracts before promotion.

Age, novelty, preference, popularity, or an AI suggestion alone are not sufficient reasons to change a proven core rule.

## 11. Universal assessment contract
Every meaningful assessment should answer:
1. Work item and next job.
2. Applicable profile/domain.
3. Requested action and authority boundary.
4. Evidence available and strength/freshness.
5. Checks performed.
6. What passed.
7. What failed/remains unknown.
8. Remediation performed.
9. Recovery/reversibility state where relevant.
10. Residual risk/uncertainty.
11. Final GREEN/YELLOW/ORANGE/RED state.
12. ALLOW / HOLD / BLOCK progression decision.
13. Recheck trigger or stop decision.

## 12. Ranked opinion / priorities
Default order: 🔴 blockers → evidence gaps/HOLDs → 🟠 material problems → 🟡 improvements/uncertainty → 🟢 strengths → 🟣 future ideas. Deduplicate overlaps, separate root causes from symptoms, preserve evidence-backed minority objections, and avoid fake numerical precision. Where useful: NOW / LATER / PARK / DO NOT DO. Prefer at most 5 PRIMARY and 3 SECONDARY priorities plus DEFERRED unless genuinely needed.

## 13. Universal communication/output rule
Technical correctness is insufficient if the owner cannot understand or act on the result. When applicable, present:
1. Evidence-based judgment/recommendation — not facts only.
2. 7%GR color/status.
3. Ranked priority.
4. Plain-language equivalent beside technical terminology when jargon could obstruct understanding.
5. A table when status, comparison, priorities, options, audit findings, or decisions become clearer.
Use the smallest presentation that preserves clarity; tiny obvious questions do not require ceremonial tables or every color.

## 14. Remediation cycle
Detect → classify → investigate → remediate eligible work → retest → reclassify → record evidence → ALLOW/HOLD/BLOCK. A finding is not closed merely because a change was made; verify the resulting state.

## 15. Profiles and adapters
Profiles may add domain checks but may never weaken evidence law, RED/ORANGE semantics, readiness boundaries, or anti-overengineering protections. Adapters connect existing evidence/tools to 7%GR; they should not duplicate domain tooling or become new authority.

## 16. Certification output
Record: core/profile version, status, evidence summary + strength/freshness, findings, remediation, recovery state where relevant, residual concerns, progression decision, source/revision, and recheck trigger/stop decision.

## 17. Inheritance and compatibility
Future projects inherit 7%GR by reference and declare core version, profiles, local boundaries/exceptions, evidence sources, enforcement level, and adapter version where used. A profile/adapter may strengthen the core for its domain but may not silently weaken it.

## 18. Core admission gate and versioning
A proposed universal-core rule does not enter the core because it sounds professional, is popular, or was suggested by a person, AI, external framework, or project team. It must earn universal status.

Before promotion, answer all eight admission questions:
1. Has it been practically useful?
2. Has it been safe in actual use or supported by sufficiently strong evidence for the risk involved?
3. Is the benefit repeatable rather than accidental?
4. Does it materially improve quality, safety, reliability, clarity, or efficiency?
5. Does it generalize beyond one project or domain-specific situation?
6. Can it coexist with stronger safety, legal, technical, and project-specific requirements?
7. Can the evidence and reasoning supporting it be explained and reproduced or independently checked where appropriate?
8. Is its process cost proportionate to its demonstrated value?

Admission decisions:
- 🟢 PROMOTE — the candidate passes the gate with adequate evidence and compatibility proof.
- 🟡/🟠 HOLD — promising, but evidence, generality, compatibility, or proportionality is not yet sufficient. Keep testing; do not silently promote.
- 🔴 REJECT/BLOCK — the candidate weakens safety/evidence boundaries, creates unacceptable conflict, or is demonstrably unsuitable as universal core.
- 🟣 PARK — useful idea, but not yet justified as universal; retain without forcing it into the core.

Project-specific excellence stays in profiles/adapters rather than being promoted merely because it works well in one project. Core changes require impact/compatibility review, explicit versioning, and preservation of prior released versions. Never silently rewrite history.

## 19. Independent challenge
For high-consequence or hard-to-reverse work, use an independent second line of verification or adversarial challenge where it materially reduces risk. Do not require independent challenge mechanically for trivial low-risk work.

## 20. Anti-overengineering / universal stop boundary
Do not turn 7%GR into a giant monolith, fictional staff member, duplicate tool suite, or mandatory ceremony. Do not build broader automation merely because it is possible. The best 7% decision may be to leave an already-good solution unchanged.
