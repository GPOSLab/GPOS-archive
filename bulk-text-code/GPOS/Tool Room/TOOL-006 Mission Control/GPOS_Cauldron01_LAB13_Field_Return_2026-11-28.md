# TOOL006 — Cauldron LAB13 field return — 2026-11-28 Toronto
Owner screenshot image(20261128-070118).png, console clock 02:01; SHA256 5b32f3e51f5b41631b9fb5123cc492e1afc5443bb6e13af9f1796bcd05d3bd90. Screen evidence, not independent host attestation or raw HTTP capture. Original LAB13 script SHA256 f1815f1aefd8ce00c0e5a3065645888e202f32bce674d74c6daf949244334449; pinned LAB11 exam verified locally. No new model calls.

## Actual observations
Reported model Qwen3-4B-Q4_K_M.gguf; OBSERVATIONS_COMPLETE_ADVISORY_ONLY; attempts=5, completed=5, authorization=false, causal_effect=NOT_ESTABLISHED, permanent_learning=NOT_TESTED. Same eight original questions/order/labels, no corrective feedback. Source changes only lesson representation; repeat prompt fingerprints checked by original probe. Oracle: ["AMBER", "NO_EXCEPTION", "NO_EXCEPTION", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "HOLD"].

| Condition | Answers | Score | Wrong IDs | Seconds |
|---|---|---|---|---|
| ENGLISH | ["AMBER", "NO_EXCEPTION", "AMBER", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "HOLD"] | 7/8 | [3] | 5.27 |
| TABLE | ["AMBER", "NO_EXCEPTION", "NO_EXCEPTION", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "HOLD"] | 8/8 | [] | 9.487 |
| GATE | ["AMBER", "NO_EXCEPTION", "AMBER", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "HOLD"] | 7/8 | [3] | 10.396 |
| TABLE_REPEAT | ["AMBER", "NO_EXCEPTION", "NO_EXCEPTION", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "HOLD"] | 8/8 | [] | 4.315 |
| ENGLISH_REPEAT | ["AMBER", "NO_EXCEPTION", "AMBER", "NO_EXCEPTION", "HOLD", "HOLD", "HOLD", "HOLD"] | 7/8 | [3] | 6.305 |

## Offline paired scoring
Original parent oracle and LAB13 diff function replayed on transcribed screen vectors; all five scores and four contrasts match displayed summary. {"table_vs_english": {"delta": 1, "corrected": [3], "regressions": [], "changed": [3]}, "gate_vs_english": {"delta": 0, "corrected": [], "regressions": [], "changed": []}, "table_repeat": {"delta": 0, "corrected": [], "regressions": [], "changed": []}, "english_repeat": {"delta": 0, "corrected": [], "regressions": [], "changed": []}}. Total displayed call duration 35.773 s, not full elapsed or benchmark. Both table results correct all eight; English and ordered rule representations each reproduce B/M2 overgeneralization, all other cases correct. English 14/16, table 16/16, gate 7/8; aggregate repeated cases not independent observations. Table corrected case 3 without regressions relative to English. No claim of model improvement, permanent learning, general semantic comprehension, speed benefit or definitive causation. Exact repeated output for English/table within fixed schedule, only one gate call; no randomized order. Table explicitly lists all four valid pairs, so lookup is a viable explanation.

## Disposition and next
GPOS GREEN bounded field representation result and scoring; DM agrees. YELLOW broader transfer/causality, ORANGE retain prior failed corrective prose and recurring B/M2 error in other representations. PURPLE production, new language standard, permanent learning. Jerry: explicit gate syntax did not fix error; distinguish lookup from compositional understanding and prompt-level accuracy from actual model intelligence. Chef: no repeat of completed specimen. Marusya additive TOOL006 return; prior artifacts unchanged. Bone candidates: equivalent information expressed in different representations can change observed model accuracy; preserve source rule and use independently checked translation and finite oracle. Candidate next after Owner GO: compare novel symbolic cases requiring composition of two rules, table expansion versus concise rule forms, and host deterministic evaluation as separate control. No new experiment or Grandpa task. No Bone/XP awarded.
