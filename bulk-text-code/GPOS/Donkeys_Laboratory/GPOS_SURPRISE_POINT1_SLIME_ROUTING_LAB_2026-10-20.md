# GPOS Surprise Expedition — Point 1: Slime-mould-inspired routing

**Date:** 2026-10-20 (Owner-local). **Keeper:** existing Donkey Laboratory / Gertruda's candidate findings. **Status:** 🟡 BOUNDED OFFLINE LAB TESTED; no production integration, no Runtime v0.5 ingestion or prospective field proof.

## Scientific source and accuracy boundary
Tero et al., *Rules for biologically inspired adaptive network design*, Science 327 (2010), 439–442, DOI 10.1126/science.1177894, PMID 20093467. Research compares Physarum's networks with Tokyo's rail network regarding cost, efficiency and fault tolerance. Our lab script is **only inspired by adaptive route reinforcement / weakening**. It is not the published Physarum mathematical model, a Tokyo railway optimization result, or an AI decision engine.

## Problem, preregistered comparison and safety
Can historical verified route outcomes help GPOS avoid repeat failures compared with a simpler, already-known approach? Distinguish science transfer from implementation proof.

Three **authorized mock read-only** routes: A (synthetic cost 10), B (22), C (38). Every request must pass a postcondition; an ACK without valid outcome is a failure. No filesystem side effects, external services, credentials, phone installation, real project actions, or production changes.

Compare (a) fixed-order fallback, (b) fixed-order three-mission circuit-breaker cooldown, (c) a toy Physarum-inspired adaptive score with outcome feedback and decaying failure penalties. Metrics: verified missions, terminal HOLD, attempts, failed attempts, falsely successful ACKs rejected, and **synthetic** total cost. All strategies share identical scenarios.

## Actual tests performed
1. **Initial harness RED:** 5 of 7 tests failed because the harness confused a historical failed attempt with the later verified success of the same route. This was **our test-validator defect**, not proof against the algorithm.
2. **Correction:** require the accepted route to have a verified postcondition **for that specific mission**, retaining failed attempts separately in the audit record.
3. **Regression:** added a deliberate fail-then-succeed-across-missions case; strengthened the unauthorized-route negative test so a mock `D` is actually offered and rejected before execution.
4. **Final local unit suite:** **8/8 PASS**, including original-failure regression, fake ACK, dual-route outage, total-outage HOLD and determinism. This is offline Python execution only.
5. **Main scenarios:** 5 synthetic fixtures × 3 strategies. **Additional frozen-candidate holdout:** 3 further synthetic scenarios × 3 strategies, without changing the candidate parameters after seeing holdout results. A synthetic holdout is **not** a prospective GPOS field mission and cannot earn learning-runtime promotion.

## Main comparison — exact reported results
| Scenario | Strategy | Verified / missions | Failed attempts | Synthetic cost |
|---|---|---:|---:|---:|
| Primary A fails 9 jobs, then recovers | Fixed fallback | 24/24 | 9 | 438 |
| Same | Simple circuit breaker | 24/24 | 3 | **414** |
| Same | Adaptive candidate | 24/24 | **2** | 512 |
| Both A and B fail 9 jobs | Fixed fallback | 20/20 | 18 | 740 |
| Same | Circuit breaker | 20/20 | 6 | 632 |
| Same | Adaptive | 20/20 | **3** | **494** |
| All routes fail 4 jobs | Fixed fallback | 8/12, 4 HOLD | 12 | 360 |
| Same | Circuit breaker | 8/12, 4 HOLD | **3** | **150** |
| Same | Adaptive | 8/12, 4 HOLD | 12 | 360 |

All healthy: all controllers verified 20/20 in 20 attempts, synthetic cost 200. Silent invalid ACK case: each strategy rejects invalid ACKs and reaches valid fallback where available.

## Frozen-candidate synthetic holdout (not real-world generalization)
- **Intermittent primary failure:** fixed 454, circuit breaker 532, adaptive 632 synthetic cost. **Adaptive worse than both controls**.
- **Changing fallback outage:** fixed 792, circuit breaker 758, adaptive 670. Adaptive cheaper on this synthetic fixture.
- **All three routes return false ACKs for four jobs:** all strategies HOLD 4 jobs; circuit breaker 210 cost versus adaptive and fixed at 420.

## What was actually learned
- **Supported in this simulator:** Outcome validation is necessary; simple bounded fallback and circuit breaking already remove many repeated failure attempts. Adaptive reranking can help under some changing faults but can **delay return to a faster recovered path** and can needlessly retry routes when all routes fail.
- **Not supported:** “Physarum routing is better than normal routing,” universal battery/memory gains, safety of automatic failover for state-changing actions, real GPOS production reliability, or full real biological Physarum algorithm implementation.
- **Engineering decision:** **Do not install the adaptive prototype in GPOS production.** Keep existing bounded failover / reliable-proof approaches as baseline. Only run a supervised, reversible, authorized **read-only** route comparison on a genuinely new mission if such a gap actually appears; verify postconditions and record all attempts. Never retry credential, signing, payment, update, or other consequential operations using these synthetic policies.
- **Existing GPOS integration socket:** Gertruda's candidate notebook + Shaun Reliability cases + existing Donkey Lab; Learning Runtime v0.5 evaluation path only after appropriate event ingestion and independently scoped mission evidence. v0.5 is not currently proven field commissioned.

## Lesson record for future trial (not injected into Runtime)
- Finder: Owner initiated learning from surprise expeditions; assistant ran bounded experiment.
- Candidate: `GPOS_PHYSARUM_ROUTING_CANDIDATE_001`
- Prediction for prospective field trial: an adaptive selector will reduce *verified-failed route attempts* without raising overall failure/HOLD rate **or total end-to-end cost** compared with existing simple circuit breaking.
- Actual lab result: **Mixed; prediction NOT qualified**. One main comparison and one synthetic holdout failed the cost condition. No promotion.
- Exact next action: do not change routing. During a future naturally relevant new mission, retrieve this finding, compare against a simple authorized fallback first, then define a small real test without touching release/signing. Consider abandoning adaptation if not incrementally superior.
- No new Bone, quality gate, department, production app, autonomous run, or XP. No new Slime Factory LAMB-005: existing four LAMBs remain sealed.

## Evidence files
`slime_route_lab.py` — complete deterministic simulator + 8 unit tests.
`holdout_point1.py` — post-freeze scenarios.
`point1_receipt.json` — main raw numbers.
`point1_holdout_receipt.json` — holdout raw numbers.

Reproduce with Python 3.10+ (stdlib only): `python slime_route_lab.py --test`, then `python slime_route_lab.py --output point1_receipt.json`, then `python holdout_point1.py`.
