# TOOL006 — Grandpa llama-ui correction and integration seam

**Date:** 2026-11-28 (America/Toronto)  
**Home:** existing `/GPOS/Tool Room/TOOL-006 Mission Control/`  
**Class:** additive continuity correction; no installation, source modification, inference, or release performed.

## Owner correction and direct evidence
Owner supplied a screenshot from Grandpa (Windows 10) showing the browser tab titled `llama-ui`, address `127.0.0.1:8091`, a friendly chat input, file-upload control, and model selector displaying `./Qwen3` with a `4B` marker. This is the existing Grandpa-local human-facing Qwen interface. It is not Grandma's interface and must not be confused with Grandma Hands.

## Corrected current understanding
- Grandpa already has a friendly local chat UI at `127.0.0.1:8091` (screenshot evidence).
- Existing Qwen3-4B local engine is historically recorded at the same loopback endpoint; the screenshot shows the UI/model selection, but does not independently attest current process identity, API route, or source/binary hashes.
- Existing TOOL006 Owner Desk V2 is a separate console interface. The 2026-11-28 JOIN01 guarded apply reported `JOIN01_APPLY_PASS; 44 BASELINE_PINS_CHECKED; TWO_TARGETS_VERIFIED; NO_QWEN_CALL`; it did not connect llama-ui to TOOL006.
- The `Ask GPOS:` route is currently entered at the Owner Desk `OWNER >` prompt. The screenshot does not prove that llama-ui messages pass through the Librarian, Ant Farm, shared dispatcher, or JOIN01 route.
- Earlier TOOL006 continuity explicitly required inspecting/reusing the existing local Qwen web UI only if its input can be shown to reach TOOL006 through a verified interface; never claim that the chat UI is already such a route.

## Correct next engineering objective
Reuse the existing Grandpa llama-ui as the Owner-facing cockpit. Inspect the exact current llama-server/UI request path and the installed JOIN01 Owner Desk/API contracts. Determine the smallest localhost-only adapter or supported configuration that routes chat submissions through the existing TOOL006/Librarian/Ant Farm/qualified dispatcher flow and returns the answer to the same UI.

Do not create a replacement GUI, new department, new Qwen instance, remote listener, cloud relay, or unrestricted shell/tool execution. Do not modify the existing UI/server or TOOL006 until the request/response contract and rollback are source-verified and Owner-approved.

## Status
- Existing Grandpa llama-ui visible: **GREEN, screenshot evidence only**.
- Existing Qwen model selected in UI: **GREEN, screenshot evidence only**.
- llama-ui → TOOL006/Librarian/Ant Farm integration: **ORANGE, not demonstrated**.
- JOIN01 guarded installation: **GREEN, screen-reported install result; no Qwen call**.
- End-to-end friendly UI → GPOS mission → Qwen → UI receipt: **YELLOW/HOLD pending inspection and field proof**.
- Production release / automatic learning: **PURPLE HOLD**.

**GPOS opinion:** reuse the existing Grandpa llama-ui; the missing seam is backend routing, not the absence of a GUI.  
**DM opinion:** agree. First map the actual HTTP contract, then add the smallest reversible local adapter only if necessary.

**Owner action now:** none. Do not run another console mission merely to demonstrate the UI.  
**No autonomous characters or Fairies are claimed to have executed. No Bone or XP awarded.**
