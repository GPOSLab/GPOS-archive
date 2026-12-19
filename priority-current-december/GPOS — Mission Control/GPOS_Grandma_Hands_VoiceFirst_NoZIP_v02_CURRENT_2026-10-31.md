# GPOS Grandma Hands — Voice-first no-ZIP v0.2 / CURRENT candidate
**Date:** 2026-10-31, Toronto. **Workstream:** EXISTING Grandma Hands / Tool Room, not new department, factory, worker or Pocket Helm.

## Owner intent, critical correction
Owner's Samsung Galaxy S8 (Android 9) touchscreen is intermittently nonfunctional; repeated tapping, file downloads, ZIP hunting and typing are physically burdensome or impossible. Prior suggestion to download v0.1 ZIP then paste a command repeated the very obstacle Hands is meant to remove. Prior `gpos_files_v1_1.py` Termux file-tool work was BUILT, LOCAL QA GREEN, SAVED IN LIBRARY, **NOT FIELD-INSTALLED** on Grandma; do not say Termux has already been upgraded. Original Termux and past manually executed shell commands are real verified device capabilities.

The real desired chain is spoken Owner request -> constrained recognition -> Grandma Hands -> existing Termux file tools -> verified receipt. ChatGPT voice transcription alone is NOT an authenticated bridge into Termux. Without a phone-side receiver or direct OS integration, a human/bootstrap boundary remains. No cloud/GitHub polling or paid remote desktop; no Grandpa or Pocket Helm for local folders.

## Actual reusable artifacts built here
- Source-only v0.2 `hands_panel_v0_2.py`: the previously tested authenticated localhost 127.0.0.1:8765 browser panel with additive local read-only voice UI and narrowly served pinned JS. Original `gpos_files_v1_1.py` copied byte-for-byte; no overwrite of original. Runtime native Android field unproven.
- `voice_controls_v0_2.js`: browser Web Speech API, fallback input compatible with Android keyboard microphone, optional read-back using SpeechSynthesis. Exact allowlisted phrases map only to `scan` and `plan` existing read-only forms; `status` and `help` local. No spoken move, copy, delete, folders creation, stop, installer, shell or secrets. Invalid phrases HOLD. Browser mic permission needs user action; voice and TTS capabilities dependent on actual Android9 browser.
- Speech-recognition PRIVACY BOUNDARY: browser `SpeechRecognition` may transmit audio to a third-party recognition service even if GPOS backend uses ZERO network. Therefore **NOT fully offline speech recognition**, and not verified on real S8. See MDN https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition. To achieve genuinely self-owned/offline speech, need separately qualified on-device recognizer / model, storage, microphone capture and battery tests; DO NOT promise that current v0.2 achieves it. Android Voice Access is a possible existing-accessibility workaround, but not our own GPOS speech engine, may require separate app/setup, and its presence on Grandma is UNKNOWN.
- `install_v0_2_nozip.py` + `GPOS_HANDS_VOICE_V02_ONE_PASTE_NOZIP.txt`: packages the exact three source files in a compressed/integrity-pinned single **clipboard command** (not ZIP), then stages versioned private `~/GPOS/LocalTools/Hands_v0_2/`, refuses existing modified files and symlinks, boots localhost HTTP server, attempts to open Android browser. The one-paste command is 18,412 characters: a real friction/clipboard compatibility risk on this failing S8, **NOT field-qualified**. Do not require repeated attempts; no actual copy/paste performed. Uses no HTTP download or cloud. No persistent boot start or Android background guarantee. v0.1 original remains untouched; if port 8765 is already used, HOLD rather than kill/replace.

## Evidence, precise proof levels
- `test_hands_v02_regression.py`: original 21/21 isolated Linux local HTTP/file/security test cases PASS. Protected files intact; wrong token, cross-site, symlink and overwrite refusal, preview-confirm, hash receipts, STOP.
- `test_voice_controls.js`: 17/17 mocked browser voice grammar tests PASS, including rejected risky phrases, text fallback and read-only form routing. Not actual microphone recognition or native Android.
- `test_delivery_voice.py`: 3/3 exact **no-ZIP** shell paste source/deployment tests PASS in disposable Linux Termux-like HOME. Correct first run and repeated run, wrong source SHA HOLD, missing shared storage HOLD, changed installed source collision HOLD, local JS served only at authenticated path and localhost. No actual S8 installation.
- `test_voice_visual.py`: Chromium desktop 360x740 mobile viewport rendered no horizontal scroll and all buttons >=52px. UI appearance not phone browser speech proof.
- Total 41/41 local automated tests plus 1 mobile-width visual check. The original v0.1 33/33 local proof stands; v0.2 adds voice without changing file engine. The native field proof remains 🟡. No GPOS native Disposable Teen host or actual app/hardware was fired.

## Source SHA-256 manifest
- `hands_panel_v0_2.py`: `80291e11aebd1fd4e2a506129bc3faf2dd445d16b43d513d12c238d12cd7f57f`
- `voice_controls_v0_2.js`: `af0ac21b2dbbd019b1a91b1d085025cf1c9a8253318a88189dd8fcf64c65c931`
- `gpos_files_v1_1.py`: `f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e`
- `install_v0_2_nozip.py`: `0de67be6fc838da9e9c80e9547e7f61686b307802331352e8afcd30207d389f2`
- `GPOS_HANDS_VOICE_V02_ONE_PASTE_NOZIP.txt`: `0dc37c5b99b812c77f5cbb9541d098194a4bf8c570d35bf43149d7a4fd23efa7`

## Supersession, status and gates
- v0.1 ZIP is historical LKG of locally tested ZIP path; **do not re-offer ZIP as preferred installation**, because Owner's Android downloads and touchscreen are failing. v0.2 no-ZIP source is a candidate for field testing, NOT a verified installed supersession.
- Old Supabase S8 Hands v5 remains a previously deployed independent cloud road; JOB003 five-minute worker remains 🟠 HOLD and NOT installed. Do not silently activate, modify or consume its queued `PING`. No GitHub or Remote Desktop Commander used for v0.2.
- No signed APK, no local source installation, no Termux package manager changes, no signers, backups, protected apps, folder moves, Android permissions or account settings changed.
- Explicit communication boundary: even a web-voice UI requires opening the local browser and granting microphone permission. To start entirely from ChatGPT voice with no tap, a correctly authorized phone-side OS bridge/Accessibility service is still missing. Do not call it direct voice-to-Termux.

**GPOS OPINION:** 🟢 Recover existing file engine and test voice/clipboard no-ZIP locally; 🟠 user-touch friction and nonoffline Web Speech API; 🟡 Android field proof required; 🟣 no protected writes without Owner gate.
**Independent DM OPINION:** Agree with refusing another ZIP, but caution: an 18k clipboard paste is still poor accessibility and not a complete hands-free solution. Prioritize reliable first ingress (existing accessibility/voice configuration, OTG pointer if already owned, or another explicitly approved minimal bridge) over repeated large-code pastes. Do not conflate a browser speech API with wholly owned offline STT.

## Stage / whose turn / next
**CURRENT STAGE:** P0 + Stage9 v0.2 source/delivery prepared; Stage10 local 41/41 plus visual PASS; native phone mic/paste install HOLD; Stage15 continuity checkpoint saved.
**WHOSE TURN:** GPOS has completed all currently available local code/tests and records; Owner action becomes necessary only to establish a viable initial device interaction or OS voice/accessibility route. Avoid requesting repeated GO or ZIP downloads.
**NEXT:** Determine the least painful single physical ingress on the S8; if clipboard paste is feasible, one self-contained no-ZIP setup command exists (unqualified field). If it is not feasible, STOP—do not make Owner repeatedly touch broken display. Investigate a voice-accessibility method already present on Android, or an owned USB-C OTG mouse, without making either mandatory. After actual installation, verify browser microphone availability without authorizing transfers and return to folder inventory.

**Jerry:** previous ZIP/typing recommendation was a real usability/routing defect, not merely a product preference. **Marusya:** retain exact status/no false install. **Dobby/Gertruda/Bone Smuggler:** candidate reusable “first physical ingress / accessibility gate” before offering any phone artifact; no Bone IDs or XP fabricated.

### BONE WATCH / MINING FINDINGS
Candidate: offline local automation can eliminate cloud polling but not the initial device ingress; require explicit proof of a manageable accessibility route. Candidate: Web Speech text may depend on third-party speech even when HTTP backend is loopback-only. No promoted Bones or XP.
