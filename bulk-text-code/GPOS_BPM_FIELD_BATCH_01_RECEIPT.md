# GPOS BPM FIELD BATCH 01 — INTAKE & FIRST-LEARNING RECEIPT

**Date:** 2026-09-14  
**Source:** 9 owner-recorded live concert samples  
**Format:** AAC/M4A, mono, 44.1 kHz  
**Total audio:** ~4 min 33 sec  
**Status:** 🟢 ACCEPTED AS BOUNDED FIELD-TEST BATCH / 🟡 GROUND-TRUTH BPM LABELS NOT YET VERIFIED

## Scope and boundary

This receipt records a first computational baseline. The displayed BPM ranges are **algorithm observations**, not verified song tempos. No candidate below is promoted to a proven Bone, production rule, or final application requirement.

## Sample intake

| Sample | Duration | Baseline pulse observation | Behavior | Initial confidence |
|---|---:|---|---|---|
| Clean drums.m4a | 30.7s | 118–123 BPM | Stable lower pulse; competing fast-layer candidates | 🟡 Medium |
| Clean.m4a | 29.8s | 118–123 BPM | Stable baseline; moderate pulse clarity | 🟡 Medium |
| Ex3 me talking.m4a | 30.1s | 112–136 BPM | Speech/interference case; strong competing 185–235 candidates | 🟠 Low |
| Example.m4a | 34.3s | 123–129, then ~162 BPM | Clear within-clip change/section transition | 🟠 Low as one-number BPM |
| Exmpl2.m4a | 30.1s | 118–129 BPM | Stable lower pulse but weak clarity and fast alternatives | 🟡 Low–medium |
| Exp 4.m4a | 31.6s | ~108, then 123–129 BPM | Early/late disagreement; likely transition or ambiguity | 🟠 Low |
| Exp5.m4a | 30.3s | 123–136 BPM | Moderate drift; competing ~185–215 layer | 🟡 Low–medium |
| Exp6.m4a | 33.8s | ~136 after startup BPM | Strongest stable lock after first window | 🟢 Medium–high baseline |
| Exp7.m4a | 23.0s | 103–136 BPM | Short, variable, multiple plausible pulse layers | 🟠 Low |

## What GPOS actually learned from Batch 01

### 1. A one-number-immediately design is unsafe
Several clips produce a stable lower pulse near 118–136 BPM while an alternative detector simultaneously prefers roughly 172–235 BPM. This is direct evidence of half-time/full-time or rhythmic-layer ambiguity in live concert audio.

**Candidate logic:** do not lock a displayed BPM until candidate pulse layers have been compared.  
**Maturity:** 🟡 candidate gate; first-batch evidence only.

### 2. Rolling stability matters more than one global estimate
Some clips remain stable across six-second windows, while Example, Exp 4, and Exp7 materially change or disagree across the recording. A single estimate over the entire clip hides transitions.

**Candidate logic:** estimate in rolling windows; lock, unlock, and relock when stability changes.  
**Maturity:** 🟡 candidate gate; first-batch evidence only.

### 3. Startup needs a settling period
Exp6 becomes consistently close to 136 BPM after its first analysis window, while its opening estimate is materially different. Similar opening instability appears elsewhere.

**Candidate logic:** require a short warm-up/evidence window before presenting a confident BPM.  
**Maturity:** 🟡 candidate gate; first-batch evidence only.

### 4. Speech/crowd contamination needs a confidence response, not forced output
The “Ex3 me talking” clip shows a plausible lower pulse but extremely weak pulse clarity and strong high-tempo alternatives. The correct product behavior may be “uncertain/listening” rather than a confident number.

**Candidate logic:** low rhythmic clarity or strong interference should lower confidence, delay lock, or suppress the number.  
**Maturity:** 🟡 candidate gate; first-batch evidence only.

### 5. Simple drum-presence separation is not enough
A basic harmonic/percussive energy split did not reliably distinguish the file named “Clean drums” from the other live samples. Phone compression, venue acoustics, vocals, guitars, and crowd energy contaminate that shortcut.

**Disposition:** 🟠 RESTRICT — do not use a simple percussive-energy ratio alone as the drum/no-drum decision.

## Preliminary sample roles

- **Baseline/control pair:** Clean + Clean drums.
- **Speech/interference challenge:** Ex3 me talking.
- **Transition/change challenges:** Example, Exp 4, Exp7.
- **More stable lock reference:** Exp6 after startup.
- **Additional dense/ambiguous live cases:** Exmpl2 and Exp5.

## Next proof needed

1. Assign a human reference BPM or song/section reference to each clip.
2. Mark whether the musical pulse should be interpreted at half-time, beat level, or double-time.
3. Compare at least two independent detector approaches using the same rolling windows.
4. Test whether the candidate confidence/lock gates reduce confident wrong answers without making the app too slow.

## Verdict

**🟢 KEEP:** all nine clips as Field Batch 01.  
**🟡 LEARNED:** five candidate design/gate findings gained real first-batch evidence.  
**🟠 RESTRICT:** no exact BPM is treated as ground truth yet; no gate is promoted from one batch.  
**🔴 BLOCK:** a production design that always emits one immediate confident BPM.

**LAST CALL:** preserve the batch and its provenance; continue with ground-truth labeling before algorithm selection or gate promotion.