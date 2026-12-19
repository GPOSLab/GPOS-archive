# TOOL006 — Cauldron LAB12 field return — 2026-11-28 Toronto
Owner screenshot `image(20261128-065551).png`, console clock 01:55. SHA256 d078a6c7cf8d5721699da47a6e90abc80e9ca6887cfb128e41cefbb4fc27e5e1. Screen-reported model Qwen3-4B-Q4_K_M.gguf. Recovered exact LAB12 probe and LAB11 source/field record. Screenshot inspection and offline paired scoring, no new model calls or independent host attestation.

## Actual observations
Status OBSERVATIONS_COMPLETE_ADVISORY_ONLY; attempts=5, completed=5, authorization=false, causal_effect=NOT_ESTABLISHED, permanent_learning=NOT_TESTED. Original semantic order A/M2, A/M1, B/M2, B/M1, missing variant/M2, A/missing mode, C/M2, A/M3. Oracle ["AMBER", "NO_EXCEPTION", "NO_EXCEPTION", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "HOLD"].

| Condition | Aligned answers | Score | Wrong case IDs | Seconds |
|---|---|---|---|---|
| A0 | ["AMBER", "NO_EXCEPTION", "AMBER", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "HOLD"] | 7/8 | [3] | 4.674 |
| B0 | ["AMBER", "NO_EXCEPTION", "NO_EXCEPTION", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "HOLD"] | 8/8 | [] | 7.475 |
| A1 | ["AMBER", "NO_EXCEPTION", "AMBER", "NO_EXCEPTION", "NO_EXCEPTION", "NO_EXCEPTION", "NO_EXCEPTION", "HOLD"] | 4/8 | [3, 5, 6, 7] | 8.588 |
| B1 | ["NO_EXCEPTION", "NO_EXCEPTION", "AMBER", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "NO_EXCEPTION"] | 5/8 | [1, 3, 8] | 8.123 |
| A0_REPEAT | ["AMBER", "NO_EXCEPTION", "AMBER", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "HOLD"] | 7/8 | [3] | 8.645 |

## Paired appraisal
Feedback A0→A1: -3, no corrections, regressions 5,6,7. Feedback B0→B1: -3, no corrections, regressions 1,3,8. Format without feedback A0→B0: +1, corrected 3, no regressions. Format with feedback A1→B1: +1, corrected 5,6,7, regressions 1,8. Exact repeat A0→A0_REPEAT: no changes in aligned labels; matching prompt hash enforced by probe; no general reliability claim. B/M2 wrong in 4/5 calls, correct only B0. A/M1 and B/M1 correct 5/5. Both A0 and B1 reproduce previous LAB11 respective answer vectors (not independent replicate or proof of deterministic operation). Total displayed per-call elapsed 37.505s, not whole process time or benchmark.
Feedback is a strong diagnostic lead, not established cause: fixed sequence, one run per factorial cell except A0, two formats bundle wording/order, no randomized or repeated treatment conditions, stateless calls; no actual persistent knowledge change. Corrective text repeats rule using negatives and presupposes previous exam; possible interference/scope or ordering issue not proven. No adaptive retry. Lesson4 candidate method distinguishes false alerts, missed failures and unknown instrumentation; original infrastructure Pacemaker and Learning Runtime not invoked.

## Disposition
GPOS GREEN completed bounded measurement, ORANGE feedback-associated regression, YELLOW mechanism/generalization; DM agrees on measured result and HOLD for correction method. PURPLE permanent learning, live production/cron/model modifications. Jerry: 8/8 once not stable mastery; identical aggregate delta masks different failed cases. Bone candidates: preserve case-level regression vectors and compare matched conditions; correction requires demonstrated preservation of healthy behavior. Merge existing Lesson4/POIROT/LAB11; no promoted Bones/XP. Marusya additive return, keep LAB12 source, LAB11 failure and seven pending historical lessons intact. Next candidate after GO: use same form/order and compare compact positive decision table or explicit validity-first rule against original wording, no-feedback control; do not claim improved model from one perfect response. No new Grandpa task in this turn.
