# GPOS Donkey Laboratory — Four Specimens — 2026-10-24

**Authority:** Owner instructed four bounded disposable tests, and requested results before beginning a fresh Key Generator production chat. No production application change, install, remote access, CI run, release, or GPOS CURRENT replacement authorized by this receipt.

**Existing routes:** Donkey Test #1 = GPOS machinery; Test #2 = idea testing. These are **four NEW DISPOSABLE SPECIMENS**, **not** a renumbering of the existing 13-specimen qualification harness.

**Environment:** host Chromium headless + Playwright (preinstalled), page content injected entirely in-memory due browser navigation policy. Touch emulation at 390×844 and pointer input; temporary localStorage shim inside browser memory only. Python deterministic contract test. No physical Galaxy S8, iPhone, Windows app launch, KeyGen binary, internet calling or actual GPOS worker dispatch.

## Receipt

| Case | Claim | Actual executed proof | Disposable result | Field/production status |
|---|---|---|---|---|
| A — damaged touchscreen | App's video control can become unreachable and can be relocated safely | Simulated top 25% unresponsive (211px); tap at old video control produced 0 actions; user moved control to bottom-left; subsequent real emulated touch produced 1 action | **PASS** | **HOLD** — device validation |
| B — Кирилл Owner Stress Test | Floods, STOP-before-ready and repetitive SAVE don't create duplicate work | 35 PLAY events produced one accepted start; STOP before start completion produced zero stale completions; one later PLAY completed; 35 SAVE events made 1 mock commit | **PASS** | **HOLD** — actual application state/filesystem, UX-under-stress |
| C — Maya → design → Donkey → Maya → Marusya contract | Contract detects missing acknowledgments | Valid four-envelope sequence accepted; intentionally broken three-envelope sequence rejected with `missing_ack=true`; case ID and evidence preserved | **PASS (contract simulation)** | **HOLD** — real autonomous specialist dispatch, independent scenario generation and actual handoff |
| D — Customizable UI | Freeform movement, profiles, restore and damaged-zone safety | Pointer drag +95px / −110px; in-document reinitialization restored position; portrait/landscape configs stayed distinct; dragging toward dead top was clamped to y=219px; safe restore kept video touchable and click succeeded | **PASS** | **HOLD** — real storage across process restart, mobile OS touch and production code |

**Aggregate verdict:** Four of four **disposable synthetic specimens passed**. This is NOT four of four live product integrations. Entire Key Generator, cross-chat auto-crew, Android 9 device and iOS field claims remain **HOLD / NOT RUN**. A lab prototype is not an approved application change.

## Actual failures and targeted corrections during this run

1. Initial test launch under `file://` and even loopback HTTP failed with Chromium `ERR_BLOCKED_BY_ADMINISTRATOR`. Classified **INFRASTRUCTURE_FAIL**, not product defect. Adapted to isolated `page.set_content` with ephemeral in-memory storage; this limits persistence proof to in-document reinitialization, not reload/restart or phone storage.
2. D's strict negative check caught a **real prototype input defect**: the drag did not finish when the pointer crossed the disabled-zone overlay; the original weak test had falsely treated “not in dead zone” as sufficient. Repaired **only the disposable UI prototype** with document-level pointer move/up fallback; retested.
3. D also exposed a dangerous design seam: a naïve **Restore default** could put the control back into a dead zone. Repaired **only the prototype** so that reset under active damage yields a reachable bottom-left layout while preserving normal-screen defaults elsewhere; retested with actual emulated touch.

## Scope / character-method application

- **Maya:** pre-build real-life scenario framing applied by test author; independent creative QA operation **not proven**.
- **Кирилл:** repeated boundary-pushing scenario executed against a synthetic button state machine; no child involved.
- **Jerry:** usability seam checked through unreachable-to-reachable actions, blocked overlay, reset safety.
- **Marge / UI Forge:** disposable control-layout concept; no production design changed.
- **Donkey:** executed four bounded specimens and retained logs/screenshots.
- **Marusya:** receives this dated, scoped evidence; no canonical in-place merges claimed.
- **Dobby / Gertruda / Bone Smuggler:** candidate findings separated from production truth; no new Bone/XP fabricated.

## Next actions and unresolved gates

- Evaluate whether the proven **pattern** (not the prototype) fits Browser, Player, Calling, Key Generator and other applications, with application-specific guards and frozen-design gates.
- Maya's independent What-If generation and real GPOS auto-dispatch remain **HOLD**; this batch demonstrated a message **contract**, not a working multi-agent system.
- Android 9 actual touch, iOS gestures, real persistent settings, orientation with keyboard/safe insets, screen-reader behavior, and calls over networks remain **NOT RUN**.
- The fresh Key Generator chat should find its newest project CURRENT, exact source/LKG/Termux LAB04 evidence, actual blocking gate and latest Donkey results, then resume bounded product work; no restart from an obsolete baseline, no GitHub as default production road, no imaginary permanent-key acceptance.

**Caution:** The local browser harness deliberately contains a mock `Grandma` video button. No call is ever placed, and no network, microphone or camera is accessed.

## 🦴 Bone Watch / Mining Findings

Candidate 1: safe-zone personalization + accessibility-preserving restore; actual prototype PASS, production applicability not appraised.
Candidate 2: combine repeated-action idempotency with STOP cancellation and human-frustration tests; synthetic PASS, field HOLD.
Candidate 3: require evidence + acknowledgement for horizontal specialist handoffs, with a negative missing-ack control; contract PASS, live orchestration HOLD.
Candidate 4: assert test instrumentation actually exercises intended failure, not just a trivially satisfied postcondition; caught and fixed a weak test.

**No Bone ID, XP, release or implementation promotion is claimed.**
