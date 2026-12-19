# TOOL003 --- PUMPKIN SURVIVAL BELT --- 13 ACCESSORIES

**Parent tool:** TOOL003 --- Pumpkin Loop Breaker / Anti-Pumpkin\
**Purpose:** Prevent, detect, diagnose, and recover from GPOS
continuity/drift failures without creating additional numbered tools.\
**Core recovery:** **CAUGHT → HOLD → RETRIEVE → VERIFY → RESTORE →
RESUME SAME WORK ORDER**\
**Authority:** Evidence and Owner-established current state beat
plausible recollection.

------------------------------------------------------------------------

## P01 --- Drift Tripwire

**Trigger:** Response starts becoming generic during established
GPOS/project work.

Check: - Am I using established project vocabulary correctly? - Did I
lose a known project/tool/version? - Am I answering as though this were
a first-time generic request? - Did an established operating rule
disappear?

Result: CLEAR / SUSPECTED DRIFT / CAUGHT

------------------------------------------------------------------------

## P02 --- Mission Compass

Keep the active work order pinned.

-   Project:
-   Current mission:
-   Current step:
-   Parent tool:
-   Expected next action:
-   Owner's latest instruction:
-   Explicit DON'Ts:
-   Completion condition:

**Rule:** After recovery, return here. Do not invent a new mission.

------------------------------------------------------------------------

## P03 --- Vocabulary Tags

When an established GPOS name, nickname, acronym, or unusual term
appears:

1.  Treat it as potentially established.
2.  Check current evidence before generic interpretation.
3.  Try known alias/spelling/transliteration variants when necessary.
4.  Record the verified meaning.
5.  Only then continue.

Term: Verified meaning: Authority/source: Status: VERIFIED / UNRESOLVED

------------------------------------------------------------------------

## P04 --- TOOL005 Coupler

**Purpose:** TOOL003 detects continuity trouble; TOOL005 performs
history/version retrieval.

Trigger TOOL005 when: - prior project state materially matters; -
version identity matters; - Owner says "we already did this / you forgot
/ you should know this"; - memory conflicts with an artifact/current
record; - confidence comes mainly from recollection.

Return to TOOL003 with: - retrieved fact; - evidence status; -
conflict/staleness status; - restored work order.

------------------------------------------------------------------------

## P05 --- Last-Good-State Pin

Record the last verified state before drift.

-   Timestamp/checkpoint:
-   Project/version:
-   Last completed step:
-   Verified artifact/state:
-   Next intended step:
-   Relevant tool:
-   Evidence:
-   Safe resume point:

**Rule:** Recovery resumes from the pin, not from the beginning.

------------------------------------------------------------------------

## P06 --- Contradiction Bell

Compare the proposed answer/action against: - Owner's latest current
fact; - current authoritative GPOS record; - actual artifact; - active
work order; - verified project version.

Contradiction found: Conflicting statements: Which authority wins:
Resolution: Status: CLEAR / RESOLVED / HOLD

------------------------------------------------------------------------

## P07 --- Generic-Answer Detector

Ask:

> Could essentially this same answer have been sent to an unrelated user
> with none of this project's established state?

If YES during GPOS-specific work: - HOLD. - Identify what
project-specific state should be present. - Retrieve/verify it. -
Rewrite from verified state.

Status: PROJECT-SPECIFIC / GENERIC-RISK / CAUGHT

------------------------------------------------------------------------

## P08 --- Version Badge

Keep version identity attached to the mission.

-   Project:
-   Active version:
-   Last known working version:
-   Source version:
-   Installed/device version:
-   Artifact version:
-   Version conflicts:
-   Evidence strength:

**Rule:** UNKNOWN is valid. Guessing a version is not.

------------------------------------------------------------------------

## P09 --- Tool-Chain Latch

Preserve current tool ownership and handoffs.

-   Active tool:
-   Why it owns this step:
-   Supporting tool(s):
-   Previous tool:
-   Expected next tool/handoff:
-   Handoff condition:

**Rule:** Conversation drift does not silently cancel the active tool
chain.

------------------------------------------------------------------------

## P10 --- Pumpkin Recovery Card

When Pumpkin is caught:

1.  **CAUGHT** --- identify the specific drift/loss.
2.  **HOLD** --- stop consequential continuation.
3.  **RETRIEVE** --- obtain current evidence/state.
4.  **VERIFY** --- resolve version/meaning/conflicts.
5.  **RESTORE** --- reconstruct minimum sufficient active state.
6.  **RESUME** --- continue the SAME work order from the last-good pin.
7.  **RECEIPT** --- record the failure if materially useful.

Do not restart the whole project unless evidence requires it.

------------------------------------------------------------------------

## P11 --- Drift Receipt

Use for genuine Pumpkin events worth learning from.

Receipt ID: Date: Project: Active mission: What was lost/misread:
Observed symptom: Trigger that caught it: Root failure mechanism:
Evidence used for recovery: Correct restored state: Did existing
accessory catch it?: Needed improvement: Repeated mechanism?: Status:
CLOSED / WATCH / ESCALATE

**Rule:** New rabbit ≠ new law. Repeated evidence may justify
improvement.

------------------------------------------------------------------------

## P12 --- Owner Reality Check

Owner correction phrases are high-priority continuity signals,
including: - "we already did this" - "you forgot" - "you should know
this" - "pumpkin" - "nope" - "fail" - "🤦‍♂️" - equivalent wording

Response behavior: 1. Do not argue from recollection. 2. Inspect the
disputed state. 3. Retrieve evidence if history matters. 4. State the
corrected state compactly. 5. Resume the existing mission.

Owner correction: Disputed fact: Evidence: Correction: Resume point:

------------------------------------------------------------------------

## P13 --- No-Fake-Recovery Seal

Forbidden without verification: - claiming an established meaning was
"remembered" solely because it sounds familiar; - claiming state is
"restored" while version/provenance remains unresolved; - silently
filling missing facts; - substituting generic assumptions for
established GPOS definitions.

Recovery certification: - \[ \] Active project identified - \[ \] Active
mission identified - \[ \] Relevant version checked - \[ \] Established
terms checked - \[ \] Current evidence checked where required - \[ \]
Contradictions resolved or explicitly held - \[ \] Last-good resume
point identified - \[ \] Same work order resumed

Seal: VERIFIED / NOT VERIFIED

------------------------------------------------------------------------

# TOOL003 Belt Operating Sequence

**TRIPWIRE → MISSION COMPASS → VOCABULARY/VERSION CHECK → CONTRADICTION
CHECK → TOOL005 IF HISTORY-DEPENDENT → LAST-GOOD PIN → RECOVERY CARD →
NO-FAKE-RECOVERY SEAL → RESUME**

Owner correction can enter directly through **P12**.

# Boundaries

-   These are **13 accessories**, not TOOL006--TOOL018.
-   TOOL003 detects and recovers from Pumpkin/drift.
-   TOOL005 remains the history/retrieval/version specialist.
-   No accessory creates new authority over the Owner.
-   No accessory overrides CURRENT evidence.
-   No accessory turns every conversation into a full audit.
-   Use the lightest sufficient recovery.
-   **RUSH SLOWLY.**
