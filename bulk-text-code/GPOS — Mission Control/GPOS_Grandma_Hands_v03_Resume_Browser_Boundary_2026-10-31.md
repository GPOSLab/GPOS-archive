# GPOS — Grandma Hands v0.3, local restart and browser-boundary checkpoint

**Date:** 2026-10-31 America/Toronto. **Home:** existing Grandma Hands / Tool Room and 00_CURRENT. **Action:** evidence and additional local testing only, no phone/cloud/repository deployment.

## Owner's actual need
The Owner predominantly speaks to ChatGPT using Grandma (Samsung S8 Android 9); its touchscreen and in-app file downloading are unreliable. The goal is hands-light, eventually voice-first **ChatGPT → approved GPOS action → Termux → truthful receipt**, without Grandpa, per-job worker builds, paid remote desktop, regular Supabase/GitHub use or ZIP juggling. Do not mistake a voice-grammar prototype or browser navigation for a genuine chat-to-OS execution grant.

## P0 sources / unchanged lineage
- Existing local Hands v0.3 source `hands_panel_v0_3.py`, SHA-256 `41501f85a4343151ab8109f198a583899a71bf13cea20620c6608d1fb71ddcd2`, remains **unchanged**.
- Reuses unmodified `gpos_files_v1_1.py` SHA-256 `f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e` and `voice_controls_v0_2.js` SHA-256 `af0ac21b2dbbd019b1a91b1d085025cf1c9a8253318a88189dd8fcf64c65c931`.
- Existing historical v0.3 local acceptance **37/37** reproduced this session via actual `python3 test_handoff_v03.py`, `test_hands_v03_regression.py`, `test_delivery_v03.py` in isolated Linux test homes. Original suites are not Android-device proof.
- Reused the no-ZIP one-paste v0.3 installer (19,458 characters; SHA pinned), but it remains **not installed on Grandma**. The long paste is still a severe accessibility problem and must not be represented as hands-free.
- Supabase Hands v5 exists, but Job003 five-minute polling worker **HOLD / not installed**; do not activate cloud polling. Job002 manual phone PING proof remains intact. No Remote Desktop Commander.

## Additional real test performed
Created `test_resume_browser_boundary_v03.py` (3,557 bytes, SHA-256 `ec44a2501eb100dca3428db65b19122daf4536dd0b6c8f1cbe8b9335d5f53f17`). It ran **1/1 PASS**, a new bounded end-to-end Linux fixture, not an S8:
1. The exact existing installer launches a private loopback server with a valid private token.
2. An authenticated first browser obtains a cookie scoped to the handoff path, while a separate browser without that cookie receives **403** for `/handoff/scan`.
3. A simulated authenticated STOP returns successfully; running the existing installer again restarts the service.
4. On restart the original private token and installed source bytes remain **unchanged**; authenticated handoff still works, a second unpaired browser is still denied, and protected backup bytes remain intact.

**Current local evidence total: prior 37 acceptance checks + 1 additional scenario PASS**. Never call this a 38-test real Android acceptance; all 38 are Linux/local only.

## Verified platform limitation / architecture choice
- Android's official Termux RUN_COMMAND interface for third-party apps requires the requesting app's `com.termux.permission.RUN_COMMAND`, a user-granted permission and Termux `allow-external-apps=true`. A chat text/URL alone does not confer that permission. Official source: https://github.com/termux/termux-app/wiki/RUN_COMMAND-Intent
- Google Voice Access, when installed/configured, can navigate apps by speech (`Open [app]`, `Tap [label]`, etc.). It is an optional **external** accessibility aid for unavoidable first bootstrapping, not our own GPOS execution engine and not verified on S8. https://support.google.com/accessibility/android/answer/6151854
- Browser SpeechRecognition support varies; Chrome may use server-side recognition and cannot be claimed fully offline or field-qualified without S8 test. https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition
- A localhost server can carry on-device GPOS commands once running; a chat link can request an authenticated *confirmation card*, not silently execute. The chat app may launch a separate webview/browser without the local page's cookie; field qualification of same-browser pairing is OPEN and missing cookies correctly fail closed.

## Disposition and practical next action
**🟢** Preserve v0.3 candidate and all prior successful local tests; new one-scenario process-restart and browser-boundary PASS.
**🟡** Actual phone install, browser engine, microphone support, foreground/background longevity, voice accessibility, voice-to-ChatGPT-to-Termux execution remain UNPROVEN.
**🟠** Separate ChatGPT-app versus browser cookie mismatch can make link handoff fail; do not promise one-tap operation.
**🟣** No more feature builds, cloud-polling activations, signing, protected file moves or boot-hook changes before the smallest physical accessibility/setup gate. Owner must not be asked to repeat GO simply for the same approved work, but physical input/permissions cannot be bypassed remotely.

**CURRENT STAGE:** Hands v0.3 Stage 10 Linux-only local QA PASS; phone Stage 10 HOLD; final Stage 15 release HOLD.
**WHOSE TURN:** GPOS has exhausted actual available chat/container-only execution; next is one phone-side authorization/startup, via supported voice accessibility if present or another accessible input method. Owner is not required to type or install anything merely to read this checkpoint.
**NEXT:** When phone input becomes feasible, install the previously tested no-ZIP v0.3 candidate once (without uploading APK or downloading ZIP) and field-test private localhost page and first read-only SCAN. If no workable input method is available, stop and address access first; do not manufacture direct phone control.

**Jerry:** distinction between voice-to-ChatGPT and voice-to-Termux is still material; a 19K installer is not a user-friendly access path.
**Marusya:** preserved exact version and no false activation; v0.3 source unchanged.
**Bone Watch:** additional candidate: independent browser sessions are a real integration seam even when HTTP authentication passes; keep fail-closed behavior. No Bone/XP assigned.
