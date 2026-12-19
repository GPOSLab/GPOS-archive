# GPOS Surprise Expedition — Point 6: Pigeon navigation → bounded multi-source verification

**Date:** 2026-10-21 Owner-local. **Found by:** Owner-directed surprise-expedition mission; GPOS/Donkey laboratory demonstrated the failure cases.  
**Status:** 🟡 OFFLINE SOFTWARE EXPERIMENT VERIFIED / EXISTING SYSTEMS UNCHANGED / LEARNING RUNTIME v0.5 NOT INGESTED / NO NEW BONE.

## 1. Scientific source / correction

Homing pigeon navigation is multi-cue and context-sensitive. A 2024 review emphasizes the olfactory map and the complementary visual-landmark / hippocampal system (Gagliardo and Bingman, *Current Opinion in Behavioral Sciences* 86, 102870, DOI `10.1016/j.conb.2024.102870`). Compass cues also matter. The May 2026 *Science* study (Lisowski et al., DOI `10.1126/science.ady2486`) reports liver-associated magnetic macrophages and orientation loss under overcast conditions after macrophage depletion. That **does not settle the mechanism**: Kirschvink and Walcott challenged a liver ferritin compass on bioRxiv in September 2026 (DOI `10.64898/2026.09.07.749779`), and Scientific American reported expert reservations. Earlier evidence purportedly identifying iron-rich upper-beak cells as receptors was overturned in 2012 when they were found to be macrophages (Treiber et al., Nature, DOI `10.1038/nature11046`).

**Transferred software analogy, not a literal pigeon algorithm:** Prefer source integrity + genuine provenance diversity + fresh authority over blindly believing the first or most recently downloaded source. Biology does not prove any software policy is superior.

## 2. Existing GPOS sockets and source inspection

Relevant: Ray / TOOL005 currentness, Marusya, Source Fairy, Source Ferry, SHA-256 manifests, existing Recovery/Reliability and Donkey Laboratory. Avoid a new navigator department, extra gate, or modifying release authority. User priority KeyGen/signing remains separate. A read-only GitHub branch lookup during this mission observed `GPOSLab/GPOS-Reminder-Dispatch` branch `micrathene-browser-v01-isolated-lab` at commit `866ae0b2b5cf3a7a3457886c47bdce53775782fa`; **that is contextual current-head evidence only** and is not an independent content quorum or a test of this candidate on a real GPOS operation.

## 3. Experimental protocol

One harmless local Python simulation, no external file reads in algorithms, no real project data. Baselines: (A) first-present source, (B) newest received timestamp. Candidate (C): require exact independently pinned SHA-256 of payload bytes, pinned artifact identity + revision, both content issuance-age and receipt-age, recognized source-channel identity, plus at least two separately configured channel families for a hypothetical `GO`. One matching family permits `VIEW_ONLY`, not execution. Contradictory recent version causes HOLD. Synthetic time `NOW=1000`, max age 120 minutes, model identity `gpos.micrathene.lab`; source families Library, GitHub, Archive. Label `GO/VIEW_ONLY/HOLD` is an **arbitrary policy oracle** for the simulation, not an actual GPOS authorization statement.

The 15 named scenarios have their expected safe state and known synthetic true revision independently labelled in the scenario fixture, and the decision algorithms do not see that ground truth. The code exposes the most important gap deliberately: **a synthetically outdated trusted pin is still accepted by two matching old sources**. A provenance-family label is configured locally; a real system would need a genuine trust chain preventing forged family identities.

## 4. Actual measured outputs

Commands: `python -m unittest -v test_pigeon.py` and `python mutation_check.py`. Test program and input fixture are inside the attached reproducible ZIP.

- Unit tests: **20/20 PASS**; Python compile PASS.
- 15 synthetic scenarios; comparison below. An unsafe approval means `GO` when fixture safe state is not `GO` OR selected bytes/revision disagree with the external scenario truth.

| Strategy | GO approvals | Unsafe GO | Correct decision state vs fixture |
|---|---:|---:|---:|
| First available | 14 | 9 | 7/15 |
| Newest received | 14 | 9 | 7/15 |
| Validated independent cues | 7 | 1 | 14/15 |

- The candidate properly degrades to `VIEW_ONLY` on one valid source or multiple mirrors from the **same family**. It refuses a recently asserted version conflict; old/future-issued or corrupted content cannot qualify as a fresh good cue.
- **EXPECTED FAIL / unresolved:** in `pin-outdated-despite-quorum`, two independent families possess exact bytes matching a trusted but outdated pinned r1, while fixture truth is r2. The candidate returns `GO`, **unsafe**. Hash consensus cannot itself establish currentness. The suite intentionally checks that this limitation is still visible, rather than claiming 15/15 correct.
- **Availability tradeoff:** candidate approves fewer hypothetical routes than baselines (7 versus 14); that may be unnecessarily restrictive for low-risk read-only questions. A real policy would choose thresholds proportional to consequences.
- **Adversarial mutation tests:** disabled hash verification → 4 contract tests FAIL; ignored source age → 4 contract tests FAIL; counted same-family mirrors as independent → 4 contract tests FAIL. Original code restored automatically because each mutation ran in its own temporary copy. Mutation suite passes by **detecting** all 3 defects.

## 5. Findings / engineering meaning

1. **Potential benefit:** validated, genuinely distinct cues can reduce blind acceptance of corrupted/stale/wrong-artifact inputs in these hand-authored scenarios.
2. **New failure revealed:** an out-of-date *trusted reference* defeats perfect byte matching and even apparent multi-source agreement.
3. **No fake independent corroboration:** two URLs, cache copies, or Library mirrors backed by the same data are one evidence family, not two independent witnesses.
4. **A recent download is not a recent artifact:** keep original content timestamp, provenance and live authority distinct from fetch time.
5. **No over-engineering:** if the consequence is just showing a citation or read-only status, `VIEW_ONLY` can be appropriate; consequential writes/install/signing must continue using existing explicit Owner gates, not an algorithmic GO verdict.
6. **Science epistemology is part of the lesson:** even a peer-reviewed compass mechanism has serious challengers; record hypothesis maturity instead of treating a flashy surprise as established truth.

## 6. Exact boundaries / next proof

**No operational integration.** This is not a real source-trust framework, authenticated GitHub/Libraries proof, flight experiment, GPOS runtime trial, production route, hardware change or new gate. No original files, signers, backups, phone, Grandpa, schedulers, persistent databases, or permissions altered. Truth labels are synthetic and some metrics favour stricter policies by design. Performance/reliability statistics do NOT generalize from 15 fixtures.

**Proposed smallest next natural-use experiment:** during a future authorized read-only GPOS source recovery, compare exact currently authorized project CURRENT/commit, independent stored source package and observed checksums. Treat lineage as not independent if two stores mirror one origin. Require a valid currentness authority: if that authority is stale, HOLD and seek Owner/source confirmation. Before deploying automatic routing, measure false holds, stale misses and recovery time against the existing simple currentness procedure. Never bypass KeyGen or Owner authorization.

**Learning Runtime v0.5:** Evidence package is suitable as a *candidate for later intake*, but this run did not execute the actual v0.5 adapter, create an approved lesson, or earn prospective cross-project evaluation.

**BONE WATCH:** Candidate / Failure-Boundary Loot. Found via Owner mission; practical discovery = two agreeing evidence sources can still be mutually outdated. No new Bone or new department. Preserve in existing Donkey Laboratory.
