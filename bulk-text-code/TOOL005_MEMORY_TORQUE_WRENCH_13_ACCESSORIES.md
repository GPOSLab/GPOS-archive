# TOOL005 --- MEMORY TORQUE WRENCH --- 13 ACCESSORIES

**Parent tool:** TOOL005 --- Memory Torque Wrench\
**Purpose:** Retrieve, compare, validate, and restore established
project state without creating a second memory database.\
**Core rule:** Evidence precedence beats plausible recollection. UNKNOWN
remains UNKNOWN.

------------------------------------------------------------------------

## T5-A01 --- Project ID Collar

Before historical retrieval: - Project: - Subproject: - Active
mission: - Similar projects that must NOT contaminate retrieval: -
Identification confidence:

**Gate:** Do not retrieve broadly until the project is sufficiently
identified.

------------------------------------------------------------------------

## T5-A02 --- Version Torque Gauge

Track separately: - Owner-stated active version - Last known working
version - Source/artifact version - Installed/device version -
Historical version(s) - Superseded version(s) - Unknown/unresolved
version claims

Result: ALIGNED / CONFLICT / UNKNOWN

**Rule:** Never collapse different version dimensions into one label.

------------------------------------------------------------------------

## T5-A03 --- Currentness Stamp

Every retrieved material fact may be marked: - CURRENT - HISTORICAL -
SUPERSEDED - UNKNOWN

Fact: Source: Date/version: Stamp: Reason:

**Rule:** Valid historical evidence is not automatically current truth.

------------------------------------------------------------------------

## T5-A04 --- Artifact Reality Probe

When a claim concerns an actual file/archive/source/build: 1. Locate the
artifact. 2. Inspect the actual artifact when feasible. 3. Distinguish
filename/metadata from contents. 4. Record what is directly proven. 5.
Do not substitute remembered descriptions for artifact evidence.

Artifact: Claim: Observed contents/state: Result: PROVEN / DISPROVEN /
INCOMPLETE / UNAVAILABLE

------------------------------------------------------------------------

## T5-A05 --- Owner-Latest Override Tag

When the Owner supplies a newer valid current fact: - Preserve older
evidence as historical. - Mark the newer fact as current for the active
work unless contradicted by stronger applicable evidence requiring
resolution. - Do not silently rewrite history.

Older fact: New Owner fact: Conflict: Current operational fact: Reason:

------------------------------------------------------------------------

## T5-A06 --- Conflict Comparator

For contradictory claims:

  ----------------------------------------------------------------------------
  Candidate   Source      Date/version   Evidence    Currentness   Notes
  fact                                   type                      
  ----------- ----------- -------------- ----------- ------------- -----------

  ----------------------------------------------------------------------------

Resolve using evidence precedence: 1. Newest valid Owner-supplied
current fact 2. Current authoritative GPOS rules/definitions 3. Actual
artifact/source evidence for its contents/state 4. Immediate active work
order 5. Older valid records marked historical/superseded 6. Unresolved
→ HOLD

Resolution: Remaining uncertainty:

------------------------------------------------------------------------

## T5-A07 --- Retrieval Scope Limiter

Define before retrieval: - Exact question to resolve: - Project: -
Version if known: - Likely evidence class: - Maximum reasonable search
scope: - Stop condition:

**Rule:** Retrieve the minimum sufficient evidence. Do not excavate
unrelated history.

Result: SUFFICIENT / EXPAND ONCE / HOLD

------------------------------------------------------------------------

## T5-A08 --- Alias Keyring

For established names/shorthand: - Canonical term: - Alias: -
Nickname: - Spelling variants: - Transliteration variants: - Verified
meaning: - Evidence:

**Rule:** Alias matching assists retrieval; it does not invent
equivalence.

------------------------------------------------------------------------

## T5-A09 --- Evidence Strength Gauge

Classify evidence explicitly: - ARTIFACT-PROVEN - CURRENT AUTHORITATIVE
RECORD - OWNER-CURRENT FACT - CURRENT CONVERSATION WORK ORDER -
HISTORICAL VALID RECORD - INFERENCE - UNKNOWN

Claim: Evidence class: Limitations: Confidence appropriate to evidence:

**Rule:** Strong wording requires strong evidence.

------------------------------------------------------------------------

## T5-A10 --- Stale-State Fuse

Before restoring retrieved state ask: - Is there newer Owner evidence? -
Is there a newer CURRENT record? - Is this record explicitly
historical? - Has a newer artifact superseded it? - Does its version
match the active mission?

Result: RELEASE / STALE / CONFLICT / HOLD

**Rule:** A perfectly accurate old document can still be wrong for
today's job.

------------------------------------------------------------------------

## T5-A11 --- Resume Packet Builder

Restore only the minimum sufficient active state:

-   Project:
-   Active version:
-   Current mission:
-   Last verified completed step:
-   Last-good state/artifact:
-   Active tool:
-   Relevant supporting tools:
-   Owner's latest instruction:
-   Important DON'Ts:
-   Known unresolved issue:
-   Exact next action:
-   Evidence references:

**Rule:** Resume the job; do not rebuild the entire history.

------------------------------------------------------------------------

## T5-A12 --- Cross-Tool Handoff Socket

TOOL005 supports other tools without taking ownership of their
specialist jobs.

Possible handoffs: - TOOL003 → continuity/history recovery → TOOL005 →
verified state → TOOL003 resumes - TOOL004 →
source/version/design-reference question → TOOL005 → evidence → TOOL004
resumes - TOOL002 → current Android artifact/version question → TOOL005
→ evidence → TOOL002 resumes - TOOL001 → frozen/current asset identity
question → TOOL005 → evidence → TOOL001 resumes

Requesting tool: Question: Evidence returned: Uncertainty: Return
control to:

------------------------------------------------------------------------

## T5-A13 --- Torque Calibration Receipt

Record after material retrieval/recovery:

Receipt ID: Date: Project: Question resolved: Search scope:
Artifacts/records checked: Owner-current facts applied: Version
resolved: Currentness stamps: Conflicts found: Conflict resolution:
Evidence-strength classification: What remains UNKNOWN: Resume Packet
produced?: Returned to tool/work order: Result: VERIFIED / PARTIAL /
HOLD

**Rule:** "Memory checked" is not a receipt. State what was actually
verified.

------------------------------------------------------------------------

# Operating Sequence

**PROJECT ID → VERSION GAUGE → BOUNDED RETRIEVAL → CURRENTNESS STAMP →
ARTIFACT REALITY → OWNER-LATEST → CONFLICT COMPARATOR → EVIDENCE
STRENGTH → STALE FUSE → RESUME PACKET → HANDOFF → RECEIPT**

Alias Keyring is used whenever naming ambiguity exists.

# Boundaries

-   TOOL005 is **not** a second memory database.
-   It does not create a competing CURRENT TRUTH.
-   It does not invent missing state.
-   It does not overrule the Owner's authority or hard gates.
-   It does not replace TOOL003, TOOL004, TOOL002, or TOOL001.
-   Actual artifact contents beat remembered artifact descriptions.
-   Historical evidence remains useful but must be stamped.
-   Unresolved material conflict → HOLD.
-   Use the lightest sufficient retrieval.
-   **RUSH SLOWLY.**
