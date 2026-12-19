# BEERLICITY — 7% READINESS RULE

Status: ACTIVE STANDING POLICY
Owner: Ilya / Publican
Applies to: Beerlicity staff, WIN95 programs/scripts/tools, build stages, audits, policies, practices, integrations, releases and future reusable project frameworks.

## Core definition

**7% Ready** means: sufficiently current, equipped, bounded, tested and evidenced for the specifically defined next job under current conditions.

7% is **not a numerical score** and must never be averaged mechanically. It is a decision state.

A thing is never simply "7% ready" in the abstract. It must always be stated as:

> **7% ready for [defined next job/stage], under current conditions, based on current evidence.**

## Purpose

The rule prevents both opposite failures:
1. Under-readiness — moving forward while a material capability, boundary, dependency, safety control or proof is missing.
2. Over-pouring — continuing to add roles, checks, scripts, policies, meetings, layers or complexity after the next job is already sufficiently protected and prepared.

The target is the smallest sufficient readiness that preserves all necessary safety, authority boundaries and evidence.

## The 13 readiness checks

1. Next-Pour Check — define exactly what the next actual job/stage is.
2. Current-State Check — establish the current version, duties, tools, architecture, policies, known limitations and relevant live/source state.
3. Necessity Check — identify only capabilities materially needed for the next job.
4. Ownership Check — every material responsibility has a clear owner; no accidental competing authority.
5. Boundary Check — define what the role/system/process must NOT do.
6. Current-Knowledge Check — confirm relevant rules, provider/platform requirements, architecture assumptions and practices are still current enough.
7. Tooling Check — required scripts, programs, plugins, access, harnesses, documentation and evidence sources exist and work sufficiently. PLANNED is not READY.
8. Dependency & Handoff Check — inputs, outputs, dependencies and receiving owners are clear; avoid self/circular/conflicting dependencies.
9. Normal-Path Check — prove the expected job/path can be performed.
10. Failure-Path Check — check relevant failures such as stale/missing data, denial, timeout, duplicate/replay, malformed input, unavailable tool or patron mistake.
11. Safety & Damage Check — failure cannot escape permitted boundaries or create unacceptable security, financial, privacy, production or patron harm.
12. Evidence/Freshness Check — current evidence supports every required claim. Uncertainty never becomes GREEN.
13. 7% Stop Check — ask whether one more addition would materially reduce a real risk or close a real gap for the defined next job. If no, STOP.

## No averaging rule

Do not convert these checks into a percentage score. A critical failure cannot be cancelled by many passing minor checks. Critical checks are selected by the risk and nature of the defined next job.

## Readiness states

- RED — BELOW 7%: a concrete required capability, boundary, dependency, safety control or proof is missing. Fix the specific deficiency.
- YELLOW — 7%-BOUND: close, but current evidence is incomplete, stale, contradictory or materially uncertain. Investigate the uncertainty only.
- GREEN — 7% READY: everything materially necessary for the defined next job is sufficiently current, bounded, safe, functional and evidenced. Stop preparing and perform the next stage.
- YELLOW — OVER-POURED: a proposed addition has no demonstrated material benefit, substantially duplicates existing protection or has poor value relative to burden. Challenge/defer/remove.
- RED — OVERENGINEERED: added machinery creates conflicting authority, unnecessary risk, excessive burden, fragility or harmful complexity. Reject/simplify.

## Recheck triggers

Recheck 7% when the next job changes materially; architecture/interfaces change; a relevant provider/platform/tool/policy requirement changes; a prior assumption is disproven; a significant incident/bug/regression appears; or the checker/tool itself changes materially.

Do not rerun the full process after every trivial edit. Necessity and risk select depth.

## Staff application

For each staff member, 7% readiness asks whether current duties, boundaries, handoffs, knowledge, tools and evidence are sufficient for upcoming work. Do not add theoretical responsibilities merely because capacity remains.

When additional responsibility no longer materially improves the next job:

> **7% READY — ROLE FREEZE FOR CURRENT STAGE**

The freeze is conditional, not permanent.

## WIN95 application

WIN95 must understand the target next stage, current tool/program status, evidence freshness, missing-vs-optional capability, 7% states, and the 7% Stop Check. It must never treat PLANNED as READY or missing proof as GREEN, and must stop recommending additions after the stop check is satisfied. Professor Farnsworth remains the independent checker of WIN95/checker obsolescence.

This rule does not authorize silent production changes, financial authority changes, bypass of human approval or replacement of existing safety-stop rules.

## Relationship to existing rules

This is a readiness/stopping principle, not a replacement audit layer. It works with:
- IF NOT SAFE, DO NOT DO.
- Necessity/risk selects the smallest sufficient brigade and test depth.
- Uncertainty never becomes GREEN.
- Evidence before confidence.
- C1/C2/C3/C4/C5 when risk/necessity calls for them.
- BUILD CHECKPOINT after meaningful build chunks.
- Ilya / Publican final authority for important or risky decisions.

## Standing formula

> **Define next job -> inspect current state -> close real gaps -> prove safety and boundaries -> prove current evidence -> run the 7% Stop Check -> STOP PREPARING -> BUILD.**

## Cellar motto extension

> **Put it on the cellar table. Show us the evidence. Pour to 7%. Then work.**
