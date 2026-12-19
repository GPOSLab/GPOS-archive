# ST-DIAG-001 — WHEEEEE BLACK BOX
Type: Special Diagnostic / Inspection Tool
Cabinet: A — Diagnostic / Inspection
Nicknames: Pocket Multimeter; Weird-Shit Recorder
Status: ACTIVE / OWNER-AUTHORIZED 2026-09-16

## Job
Catch and preserve weird behavior before GPOS changes anything.

## Trigger examples
- Image Creator appears when not expected.
- A plugin/tool wakes unexpectedly.
- UI behavior contradicts the requested work order.
- Routing lands in the wrong capability.
- External behavior cannot yet be attributed to GPOS, assistant, app UI, project, or provider.

## Five-step field use
1. FREEZE — do not press/accept the unexpected action if evidence would be destroyed or cost incurred.
2. CAPTURE — preserve the immediately preceding Owner request plus screenshot/log/receipt when possible.
3. CLASSIFY — expected vs actual; identify candidate layer without pretending certainty.
4. REPRODUCE — only if safe, bounded, useful, and authorized where required.
5. HANDOFF — route evidence to existing owner/tool; do not self-repair.

## Output states
GREEN: layer/failure mechanism evidenced enough for handoff.
YELLOW: evidence useful but attribution incomplete.
ORANGE: reproduction/action could cause cost/data/system impact; Owner gate applies.
RED: unsafe/unauthorized reproduction; HOLD.
PURPLE: hypothesis only.

## First field target
Unexpected Image Creator appearance. ST-DIAG-001 must distinguish assistant-side image-tool invocation from ChatGPT app/UI suggestion or unknown external behavior. TOOL001 remains the specialized routing guard; ST-DIAG-001 is the incident recorder/locator.
