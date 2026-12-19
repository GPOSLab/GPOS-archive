# GPOS REANIMATOR v2 — CURRENT PROJECT ARCHITECTURE

**Date:** 2026-09-28  
**Status:** 🟢 OWNER-AUTHORIZED ARCHITECTURE / 🟡 IMPLEMENTATION + FIELD PROOF PENDING  
**Classification:** GPOS_SYSTEM  
**Owner decision:** Merge the previously discussed **Reanimator School** into **Reanimator v2** as its educational/R&D wing. Do not create a competing standalone school/project.

## 1. MISSION

Reanimator exists to recover useful mechanisms from existing software, tools, project remains, prototypes, abandoned branches, and other technical specimens without dragging unnecessary machinery into GPOS.

Reanimator v2 turns each real salvage job into three outputs when justified:

1. a useful recovered/adapted mechanism,
2. evidence/provenance about what was found and why it is trusted,
3. a reusable learning lesson for future GPOS work.

The objective is **understand -> isolate -> prove -> adapt -> transplant**, not blind copying.

## 2. INSTITUTION LAYOUT

### A. Reanimator Operating Theatre
Real project/specimen surgery.

Purpose:
- inspect a specimen;
- identify useful mechanisms;
- isolate candidate organs;
- extract or reimplement them;
- prove them independently;
- transplant only when justified.

### B. Reanimator School
Educational/R&D wing inside Reanimator v2.

Purpose:
- teach the Owner/GPOS how the specimen actually works;
- turn real surgery into structured reverse-engineering lessons;
- improve future diagnosis, extraction and transplant skill;
- preserve lessons without confusing a lesson with promoted doctrine.

The School is not a separate top-level GPOS factory station and is not compulsory for every job. It activates when a salvage mission has genuine learning value.

### C. Reanimator Lab
Isolated proving area for extracted candidate organs.

Nothing moves from specimen directly into a live project when a bounded isolated proof is possible.

### D. Organ / Bone Catalogue
Records candidate reusable findings with provenance, dependencies, proof state and possible sockets.

Collection does not equal promotion.

### E. Gear Shop Exit
A candidate mechanism may leave Reanimator as a reusable GPOS gear only after applicable proof, provenance and promotion gates are satisfied.

## 3. CANONICAL SURGERY ROUTE

**INTAKE -> ARCHAEOLOGY -> AUTOPSY -> ORGAN MAP -> EXTRACT/REIMPLEMENT -> QUARANTINE -> LAB PROOF -> ADAPT -> TRANSPLANT -> VERIFY -> BONE/GEAR DECISION -> SCHOOL LESSON -> CLOSE**

This is a conditional specialist sub-chain. It does not replace the main GPOS mission spine.

## 4. STAGE DEFINITIONS

### 4.1 Intake
Record:
- specimen identity;
- source/location;
- mission question;
- requested target mechanism;
- current owner/safety boundaries;
- whether destructive actions are allowed.

### 4.2 Archaeology
Answer before surgery:
- what is this specimen?
- where did it come from?
- what version/state is it?
- what evidence is current versus historical?
- what depends on it?
- is it unique, duplicate, stale, live, abandoned, or unknown?

Archaeology establishes provenance and context. It does not itself authorize organ extraction.

### 4.3 Autopsy
Inspect architecture and behavior:
- entry points;
- modules;
- dependencies;
- protocols/interfaces;
- data flow;
- algorithms;
- assets/configuration;
- runtime assumptions;
- failure points.

### 4.4 Organ Map
Candidate findings are classified as:
- **COPY** — direct reuse is technically and legally appropriate;
- **ADAPT** — mechanism is reusable after modification;
- **REIMPLEMENT** — preserve behavior/idea, build a clean implementation;
- **LEARN ONLY** — useful understanding but no transplant;
- **REJECT** — unsafe, unnecessary, incompatible, unproven, or otherwise unsuitable.

### 4.5 Extraction / Reimplementation
Take the smallest useful mechanism possible. Avoid importing an entire application when one bounded organ is sufficient.

### 4.6 Quarantine
Unknown, dependency-heavy, suspicious, incompatible, licensing-unclear, or insufficiently understood material remains isolated.

Quarantine is not rejection; it is a proof hold.

### 4.7 Lab Proof
Prove the organ outside the recipient project where practical.

Minimum questions:
- does it actually perform the claimed function?
- what are its dependencies?
- what are its failure modes?
- does it reproduce the useful behavior independently?
- does it introduce unacceptable complexity or coupling?

### 4.8 Adaptation
Reduce coupling and fit the mechanism to GPOS/project interfaces without preserving needless source architecture.

### 4.9 Transplant
Integrate only after proof. Recipient project testing remains mandatory; Reanimator proof does not substitute for the recipient project's own proving pipeline.

### 4.10 Verify
Confirm the transplanted mechanism works in real recipient conditions and has not broken existing behavior.

### 4.11 Bone / Gear Decision
Possible outcomes:
- local project-only mechanism;
- candidate Bone;
- reusable Gear candidate;
- lesson only;
- rejected/retired.

Extraction alone never promotes anything.

### 4.12 School Lesson
When the mission produced genuine understanding, preserve the smallest useful lesson:
- mechanism;
- why it works;
- signals that revealed it;
- dependency/failure pattern;
- reusable diagnostic or design principle;
- source/provenance;
- confidence/proof state.

Do not turn every observation into a lesson.

## 5. SURGERY RECEIPT

Each substantive Reanimator operation should be able to answer:

- SPECIMEN
- MISSION
- SOURCE / PROVENANCE
- WHAT WAS INSPECTED
- WHAT WAS FOUND
- WHAT WAS EXTRACTED OR REIMPLEMENTED
- WHAT WAS REJECTED / QUARANTINED
- DEPENDENCIES
- PROOF PERFORMED
- TRANSPLANT DESTINATION
- RESULT
- REUSABILITY DECISION
- SCHOOL LESSON, if any
- NEXT PROOF / OPEN RISKS

## 6. SCHOOL CURRICULUM — LEARN THROUGH REAL CORPSES

Reanimator School uses actual GPOS work rather than detached theory where possible.

Core lesson families:
1. **Anatomy** — files, modules, processes, entry points, data flow.
2. **Dependency tracing** — what calls what; what is essential versus baggage.
3. **Interfaces and protocols** — APIs, IPC, network routes, file contracts, intents, CLI contracts.
4. **Behavior reconstruction** — determine what a mechanism actually does from evidence.
5. **Isolation** — reproduce the smallest useful mechanism.
6. **Failure analysis** — discover why something breaks and where assumptions live.
7. **Adaptation** — convert an organ to a clean GPOS-compatible mechanism.
8. **Proof design** — create bounded tests that can falsify the transplant claim.
9. **Provenance and licensing discipline** — know where material came from and what reuse is allowed.
10. **Transplant verification** — confirm recipient behavior after integration.
11. **Bone/Gear judgment** — distinguish one-off salvage from genuine reusable machinery.
12. **Postmortem** — what the operation teaches future missions.

## 7. CROSS-PROJECT MATCHING

After a useful organ is proven, Reanimator may inspect whether the mechanism has plausible value for other projects.

Examples of possible recipients include Download Manager, APK Builder, BPM Counter, UI Forge, File Recovery, Grandma/Grandpa infrastructure, or later GPOS projects.

A possible match is only a candidate socket; it does not trigger automatic transplantation.

## 8. HARD BOUNDARIES

- Preserve current GPOS authority and Owner gates.
- Reverse engineering remains an insertable specialist sub-chain, not a mandatory factory station.
- Preserve provenance; do not rewrite history to make a candidate appear cleaner than it is.
- Do not equate extraction with proof.
- Do not equate repeated use with universal promotion.
- Do not perform destructive surgery on a unique specimen without an applicable preservation/backup route.
- Do not move a quarantined organ into Gear Shop merely because it is interesting.
- Do not import large dependency trees when a smaller clean implementation can satisfy the mission.
- Licensing/usage uncertainty is a HOLD condition for direct code/assets reuse; learning from observable architecture/behavior remains separately classified.
- Recipient-project proving and real-use verification remain required.

## 9. CREW / GPOS INTEGRATION

Use the smallest qualified dynamic crew required by the mission.

For archaeology/provenance-heavy work, the current established archaeology/search crew may fire where applicable: Gertruda + Jerry + Dobby + Bone Smuggler. Other specialists join only when their method has a concrete live effect.

Reanimator integrates with:
- current GPOS mission routing;
- Reverse Engineering Jack/sub-chain;
- Study Kit / School behavior when useful;
- Proving Pipeline;
- Bone Watch / Dinosaur Bone Yard;
- Gear Shop;
- Learning Runtime where an evidence-first lesson path is applicable.

## 10. FIRST MAJOR v2 SPECIMEN

`C:\CHA` remains the planned major Reanimator archaeology/surgery specimen, but current migration authority places a hard prerequisite before that operation:

**Finish applicable migration work -> create and verify fresh organized-GPOS backup excluding C:\CHA -> only then hand C:\CHA to Reanimator surgery.**

Do not bypass that gate merely because Reanimator v2 architecture now exists.

## 11. IMPLEMENTATION STATE

### GREEN
- Owner approved Reanimator v2 direction.
- Reanimator School is merged conceptually as the educational/R&D wing.
- Canonical surgery route and boundaries are defined.
- Existing Reanimator remains preserved; this is an evolutionary upgrade, not a rebuild-from-zero decision.

### YELLOW
- Physical Reanimator v2 folder/module layout on Grandpa is not yet verified.
- Automated organ catalogue is not yet implemented.
- Automated cross-project socket matching is not yet implemented.
- School lesson templates/runtime integration are not yet implemented.
- v2 has not yet completed a full real specimen operation under this architecture.

## 12. NEXT BOUNDED BUILD ROUTE

1. Preserve the existing Reanimator project and inspect its current physical contents before restructuring.
2. Map existing working Reanimator machinery to the v2 stages; do not duplicate functionality.
3. Add only missing folders/templates/modules needed for Intake, Autopsy, Quarantine, Lab, Receipts and School lessons.
4. Choose a small non-critical specimen for the first v2 proving operation before the major CHA surgery.
5. Run one complete surgery and record evidence.
6. Repair the architecture from observed failure before expanding automation.
7. When migration + verified backup gates are satisfied, use the proven v2 route on C:\CHA.

---

**Owner-facing short form:**  
**REANIMATOR v2 = Operating Theatre + School + Lab + Organ/Bone Catalogue + Gear Shop exit.**  
**Archaeology tells us what the corpse is. Reanimator finds what can live again. The School makes sure we actually learn why.**
