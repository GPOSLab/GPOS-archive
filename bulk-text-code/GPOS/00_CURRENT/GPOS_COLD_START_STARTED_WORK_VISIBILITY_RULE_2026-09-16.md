# GPOS COLD-START STARTED-WORK VISIBILITY RULE

**Date:** 2026-09-16
**Owner authorization:** Explicit
**Status:** GREEN — Owner-authorized continuity/routing requirement
**Scope:** GPOS cold start, re-entry, project resumption, and overlap checks
**Core effect:** None. This record preserves an Owner operating requirement; it does not automatically activate parked work or create new authority.

## 2026-09-19 CURRENTNESS REFRESH

The visibility rule remains ACTIVE, but it now uses the current GPOS routing machinery rather than a broad memory sweep.

**Current route:** `FRONT DOOR / ACTIVE JOB → TOOL005 CANONICAL-CURRENT CHECK WHEN HISTORY/IDENTITY MATTERS → SURFACE RELEVANT STARTED/PARKED/UNFINISHED WORK → TOOL006 EXISTING-MACHINERY + ROAD CHECK WHEN MATERIAL → REUSE / RESUME / MERGE / HOLD BEFORE INVENTING`.

- Visibility is **relevance-ranked**, not a requirement to dump or scan the whole warehouse.
- A semantic-search hit, remembered filename, or old `CURRENT` label is not enough to revive work; canonical currentness must be resolved when material.
- Existing work being visible does **not** authorize it to run. PARKED remains PARKED; YELLOW/ORANGE/RED boundaries remain controlling.
- Owner naming is not required: GPOS owns the burden of noticing materially overlapping existing projects, tools, roads, tests, characters/functions, or partially built machinery.
- If an established route already exists, execute that relationship instead of merely listing both ends and inventing parallel architecture.

## Owner requirement

The Owner wants visibility into work GPOS has already started, registered, designed, parked, partially implemented, or left unfinished. The Owner must not have to remember every existing project, mission, tool, architecture, or test before GPOS notices an overlap.

## Required behavior

At GPOS cold start/re-entry, and whenever a proposed job may overlap previous GPOS work:

1. Retrieve applicable CURRENT Library records before creating overlapping machinery.
2. Surface the relevant existing work to the Owner.
3. State its honest status, distinguishing at minimum:
   - actually active/started;
   - designed or registered but not built;
   - parked;
   - applied but not yet proven;
   - completed/sealed where applicable.
4. State what was actually done, what remains unfinished, and the next real step.
5. Reuse/resume/merge existing work before proposing a duplicate.
6. GPOS owns the inventory and routing burden. The Owner may add remembered items collaboratively but is not expected to reconstruct the warehouse.
7. Do not silently hide half-started work and later unknowingly begin the same job again.

## Important boundary

Visibility does NOT mean automatically starting everything simultaneously.

Existing Owner authority, evidence gates, priorities, STOP OF MADNESS, LAST CALL, safety boundaries, and parked-state conditions remain in force. A PARKED item remains PARKED unless its reopen conditions are satisfied or the Owner explicitly changes its state where applicable.

## Cold-start receipt requirement

The cold-start/re-entry package should make relevant unfinished work visible enough that the Owner can tell:

**WHAT ALREADY EXISTS → WHAT REALLY STARTED → WHAT DID NOT START → WHAT IS UNFINISHED → WHAT IS NEXT**

The list should be compact and relevance-ranked rather than dumping the entire GPOS warehouse on every startup.

## Current example that triggered this rule

During Image Creator reconnaissance, GPOS began discussing a future independent Image Workshop architecture before surfacing that an existing CURRENT project record already existed for **CROOKED HANDS IMAGE CREATOR (CHIC)**. That record already defined an independent image-generation target and frozen architecture/test boundaries. This demonstrated the need to surface existing started work before overlapping design begins.

## Handoff rule

When resumed work reaches an actionable step:

- **MY TURN** — GPOS can perform the next real step independently and performs it.
- **YOUR TURN** — Owner input/device action/authorization/observation is genuinely required; GPOS gives exact steps, reason, required evidence, and what happens next.
- **HOLD** — evidence, authority, or prerequisite is missing; stop and identify the blocker.

No simulated progress or filler work.

## 2026-09-19 OWNER APPROVAL RECEIPT — REFRESH BATCH 7 / ITEM 2
Owner explicitly confirmed: **ACCEPT.** The 2026-09-19 Started-Work Visibility refresh is accepted as current. Relevance-ranked visibility, TOOL005 canonical-current checking, TOOL006 existing-machinery/road execution, reuse/resume/merge-before-invent behavior, and parked-state/authority boundaries remain integrated. Existing authority boundaries remain unchanged.
