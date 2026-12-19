# GPOS PERFORMANCE TUNE --- INTEGRATED v0.1

**Status:** INTEGRATED OPTIMIZATION LAYER / NO NEW AUTHORITY\
**Purpose:** Improve speed, precision, and state discipline by tuning
the existing five-part internal computer map as one operating pass.

## SINGLE OPERATING PASS

**MISSION IN → HOT STATE → SHORTEST QUALIFIED ROUTE → PROPORTIONAL
VERIFICATION → RESULT + RECEIPT**

### CPU --- Fast Route Selection

Identify the mission and select the lightest already-qualified route
that can complete it correctly. Escalate to deeper machinery only when
ambiguity, consequence, conflict, or evidence requires it.

### RAM --- Hot State Packet

Keep only the minimum verified working state active: - project /
subproject - active version - current mission - Owner's latest
instruction - last verified step / last-good state - frozen decisions
and important DON'Ts - active tool / route - unresolved issue - exact
next action - evidence references

Do not reload full history when the minimum packet is sufficient.

### STORAGE --- Minimum Sufficient Retrieval

Retrieve CURRENT/authoritative material needed for this mission only.
Exclude stale, historical, wrong-project, and superseded records from
active control. Deeper retrieval is demand-driven.

### BUS --- Direct Qualified Handoff

Prefer the shortest qualified handoff between active machinery. Avoid
duplicate retrieval, redundant tool bouncing, and repeated
reconstruction. Preserve specialist ownership and all hard gates.

### ECC --- Proportional Integrity

Verification depth follows consequence and uncertainty: - lightweight:
routine/read-only/low-consequence work - standard: normal mutations and
artifact work - deep: version conflict, destructive action, credentials,
money, production, legal/consequential state, or unresolved ambiguity

Hard gates, safety guards, authoritative postconditions, and
unresolved-conflict HOLD are never optimized away.

## PERFORMANCE CONTRACT

Optimize: - fewer unnecessary retrievals - smaller active working
state - fewer redundant handoffs - faster route selection - less
stale/context contamination - equal or stronger result verification

Never optimize away: - Owner authority - CURRENT/version discipline -
specialist ownership - safety/runtime guards - required postcondition
evidence - HOLD on material unresolved conflict

## ANTI-EXPANSION

This is one integrated tuning layer over existing GPOS machinery. It is
not five new tools, a new database, a new department, or new autonomous
authority.

**RUSH SLOWLY. STOP OF MADNESS remains active.**
