# ST-DIAG-002 — FLYPAPER™ Tool-Trigger Trap

Status: ACTIVE SPECIAL DIAGNOSTIC TOOL
Cabinet: A — Diagnostic / Inspection
Owner authority: YOU → GPOS → PROJECT

## Purpose
Catch a mismatch between the Owner's current intent/authorization and an unexpected capability, tool, plugin, UI action, or routing path becoming active.

## Trigger condition
EXPECTED/CURRENT AUTHORIZATION != OBSERVED TOOL/CAPABILITY ACTIVATION.

Example: Owner asks for text-only diagnosis; Image Creator/image action appears. FLYPAPER marks the event CAUGHT rather than silently continuing.

## Catch sequence
1. READ current work order and deliverable.
2. RECORD explicitly authorized tool class/capability, if any.
3. WATCH the observable action/result for an unexpected activation.
4. On mismatch: CAUGHT — freeze continuation of that unexpected path where GPOS controls it.
5. PRESERVE immediate evidence: Owner message, expected outcome, actual outcome, screenshot/receipt if available, and sequence context.
6. HAND OFF evidence to ST-DIAG-001 WHEEEEE BLACK BOX™ for layer diagnosis.
7. ROUTE any evidenced repair to the existing responsible tool/system (e.g. TOOL001) rather than inventing a new repair mechanism.

## Boundaries
- FLYPAPER is a trap/detector, not a repair engine.
- It cannot observe or block hidden/native ChatGPT app UI behavior that is outside assistant/GPOS control; such events remain field evidence.
- It does not authorize image generation or any other capability.
- Tool availability is not tool invocation.
- It does not create a new department, Core law, or permanent global prohibition.
- Legitimate explicit Owner authorization must still pass through normally.

## Handoff
FLYPAPER CAUGHT → WHEEEEE BLACK BOX INVESTIGATES → EXISTING RESPONSIBLE SYSTEM REPAIRS IF EVIDENCE EARNS IT.

## First field target
Unexpected Image Creator/image-action activation during text-only investigation or discussion.

## Stop rule
Do not add infrared/radar/sticky-tape variants unless field evidence proves a materially different detection failure mechanism that FLYPAPER cannot catch.

LAST CALL: use in the field; reopen only on new evidence.


## 2026-10-08 — OWNER-APPROVED MISSION CONTROL INTEGRATION

**Owner instruction:** INTEGRATE FLYPAPER. **Disposition:** KEEP this existing tool, couple its pre-action/observable-action mismatch detection to the mandatory Mission Control Procedure and its WHEEEEE Black Box handoff. No new numbered tool, gate, department, global image ban, authority, or cloud monitor.

**Hook location:** Mission Control existing A01/A02 work order + intent/authority, A05 capability/method selection, A06 pre-action Fire Manifest, A07 admission, A10/A11 result/evidence. FLYPAPER is the detection method *inside* these established sockets, not a competing controller.

**Live rule:** BEFORE an observable, materially significant tool/capability activation, pin Owner's CURRENT request, intended output/medium, explicit allowed capability and prohibitions. Compare the proposed action to what is authorized. `MATCH → proceed through ordinary gates`; `MISMATCH → CAUGHT/HOLD, no wrong action where controllable`; `UNKNOWN MATERIAL AUTHORITY → HOLD and resolve`; `external UI not observable/controllable → record as EXTERNAL / UNKNOWN, no claim of blocking`.

**On CAUGHT:** capture Owner request, expected/proposed/actual action, tool class, source and timestamps/receipt if available, actual control boundary, and prior authorization evidence. Freeze the unexpected route *only within available authority*. Pass packet to WHEEEEE Black Box for layer attribution; route repair to the already-responsible subsystem (e.g. TOOL001 for its qualified image-routing scope). Then Mission Control returns to the pinned task via A09. A logged/suspected incident does not equal root-cause proof.

**Field case:** In a CHA-only image-creation work order, a proposed unrelated Image Creator action must be CAUGHT before invoking that route. This does not mean FLYPAPER can intercept native ChatGPT UI or hidden application behaviour, or that CHA itself is connected/ready.

**Qualification:** Owner authorized the *procedure integration*; source-level automatic interception, cross-chat reliability and external/native UI control remain NOT PROVEN. A small optional local/CI check harness may be used to inspect explicit proposed-call receipts; this is not always-on runtime wiring. Use real incidents for natural-use proof.
