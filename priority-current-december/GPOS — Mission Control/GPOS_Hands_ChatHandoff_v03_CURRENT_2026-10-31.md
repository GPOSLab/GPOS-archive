# GPOS — Grandma Hands v0.3 | CHAT→LOCAL COMMAND HANDOFF | CURRENT

**Date:** 2026-10-31 (America/Toronto). **Existing home:** GPOS / Grandma Hands / Tool Room; additive workstream checkpoint, not a new department or authority.

## OWNER PURPOSE / MY ENGLISH
Owner predominantly speaks to GPOS through the ChatGPT app microphone on Samsung Galaxy S8 Android 9 (Grandma). Phone touchscreen is becoming unreliable; repeated ZIP downloads, lengthy shell typing, small taps and asking Owner to type GO are unacceptable burdens. Grandpa/laptop mic and Pocket Helm are NOT prerequisites. Owner prefers our own machinery, no Supabase/GitHub idle traffic, and minimal additional external services.

## What actually changed

Recovered existing locally tested Grandma Hands v0.2 candidate, including pinned **`gpos_files_v1_1.py`** and `voice_controls_v0_2.js`. Reused both byte-for-byte. Created new **`hands_panel_v0_3.py`** alongside the originals; NO mutation to originals.

New local *chat handoff* URLs: `http://127.0.0.1:8765/handoff/scan`, `/plan`, `/status`, `/help`, `/home`.

1. Once an Owner has installed this local panel and opened its **private authenticated dashboard URL** in a browser, that visit creates a time-limited HttpOnly SameSite=Lax cookie, scoped to `/handoff/`.
2. After that, a link from ChatGPT can navigate to an allowed local `/handoff/<command>` path without ChatGPT knowing Grandma's private session token.
3. **GET is inert**: SCAN and PLAN display an exact command preview and an explicit read-only confirmation button; status/help/home only display benign local text. No operation executes on opening a link.
4. Confirmation uses the **existing** token-protected POST route and origin/referrer + CSRF checks, unchanged safety restrictions. `move`, `copy`, `delete`, `install`, `sign`, `shell`, `folders`, unknown paths, query tricks and path traversal are rejected on handoff.
5. No WAN listener: binds 127.0.0.1 only; no Supabase/GitHub, persistent cloud polling, generic remote shell or external RPC. No purchased service. This is ONE local control surface, not separate per-command workers.

**Full voice-to-Termux zero-touch execution is NOT achieved:** The ChatGPT mobile app cannot presently use its chat/tool channel to invoke private Termux operations directly, and a purely local server cannot be reached from a remote ChatGPT cloud tool without an authorized transport. A chat link requires a **user-initiated open** and local confirmation; Android Voice Access could sometimes help with navigation only if separately enabled and verified. ChatGPT-to-Chrome cookie sharing, phone browser result and Termux background persistence are not yet field-proven.

**No on-phone installation yet.** Local v0.2 is also a tested candidate, not independently confirmed installed. Existing Supabase five-minute Job003 worker remains on HOLD and is NOT installed; its previous queued harmless PING is not claimed done or cancelled by this work. The prior manual Job002 real phone PING/receipt proof remains GREEN only at manual execution scope.

## Local verification and receipts

- 21/21 existing `test_hands_v03_regression.py` — original file/HTTP/CSRF/overwrite/preview/move safety still PASS.
- 13/13 new `test_handoff_v03.py` — pairing, cookie scope, no-cookie/host rejection, inert GET, allowed SCAN/PLAN/status/help/home, refusal of mutating commands/traversal, explicit POST scan receipt, external-origin rejection — PASS.
- 3/3 exact `test_delivery_v03.py` — no-ZIP one-paste installer first-run + authenticated link, missing shared GPOS root HOLD, tampered source SHA HOLD, reinstallation/no-overwrite collision handling, preserved BACKUPS — PASS.
- **Total 37/37 local** (source/Linux HTTP fixture), **zero native S8 installation or voice-driven field test**.
- Independent source invariants: file-engine SHA256 `f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e`; voice JS SHA256 `af0ac21b2dbbd019b1a91b1d085025cf1c9a8253318a88189dd8fcf64c65c931`; both unchanged.
- New panel SHA256 `41501f85a4343151ab8109f198a583899a71bf13cea20620c6608d1fb71ddcd2` (21,544 bytes).
- New no-ZIP one-time installer SHA256 `3dab60f737fa45426f5482b246cb8d8c7769f3e8296972fbc80587959bb348bc` (20,415 bytes).
- Exact local installer command `GPOS_HANDS_CHAT_V03_ONE_PASTE_NOZIP.txt`: 19,459 bytes, SHA256 `4d538964cfa23ef7259c3dd4de5cfbc0ba7e07ff356125b9a3f8920f8e21ca32`. It is a **candidate, not a painless delivery solution**; do not impose this long clipboard paste without acknowledging accessibility risk.
- `QA_ACCEPTANCE_RECEIPT.json` and all 3 test-suite output logs preserved.

## Actual permission and platform limits

Termux official `RUN_COMMAND` Intent can execute a command on behalf of another **Android app** that has `com.termux.permission.RUN_COMMAND` plus Termux `allow-external-apps=true`; this is not an API accessible directly through a generic ChatGPT chat response or browser hyperlink. Granting such rights broadly would be risky. Source: https://github.com/termux/termux-app/wiki/RUN_COMMAND-Intent (read 2026-10-31). No such helper APK was created/installed here.

The new chat handoff consumes no Supabase quota and avoids constant requests, but does **not** satisfy full no-touch automation. A remotely initiated operation requires an authenticated transport or compatible client integration. Android browser may run speech recognition using external cloud service; this upgrade deliberately reuses the Owner's already-working ChatGPT mic and does not require new browser STT.

## Contract for NEXT ChatGPT handoff — after real phone setup only

- Spoken `SCAN FOLDERS` → one local link `http://127.0.0.1:8765/handoff/scan`, with on-phone confirmation.
- `PREVIEW PLAN` → `http://127.0.0.1:8765/handoff/plan`.
- `STATUS` / `HELP` → same `/handoff/status` or `/handoff/help`.
- **NEVER generate ChatGPT deep links for `move`, `delete`, `install`, signer/key operations, broad arbitrary shell.** The server rejects these through the bridge; normal local UI still has its own separate protected confirmation gates.
- If cookie/browser does not match, the server returns 403 **without exposing the private token**. Restore the existing private local Hands dashboard context; no repeated guessing or disabling auth.
- No automatic claim of device execution from link-open, HTTP response, tests, or chat status. Inspect actual Termux/browser receipt.

## Stage / whose turn / next

**CURRENT STAGE:** Stage 9 new local handoff source + Stage 10 isolated HTTP and exact-loader QA GREEN; Stage 10 native Android 9 / browser-cookie / install / voice navigation field test YELLOW; end-to-end zero-touch chat command ORANGE OPEN. Stage 15 continuity saved; not final release-ready.

**WHOSE TURN:** GPOS completed source, unit/integration QA, source preservation and delivery preparation. Next meaningful field qualification requires ONE genuine Owner S8 setup interaction; do not imply GPOS keeps operating after this turn. Owner's accessibility requirements mean that 19k copy/paste cannot be called convenient. Investigate already-installed accessibility/transport before asking for this paste if feasible; no blind extra manual attempts.

**NEXT:** (1) Establish the least painful one-time source-to-Termux installation method; (2) native S8 browser authenticated pairing; (3) invoke read-only /handoff/scan from ChatGPT and observe actual local receipt; (4) only then consider further handoff abilities, guarded by existing authorization gates.

**GPOS OPINION:** GREEN bounded local bridge and test, YELLOW device install, ORANGE true zero-touch bridge. **DM OPINION:** agrees; it is an accessibility improvement but not the requested complete direct control. No Supabase polling resurrection or gratuitous new APK.

**JERRY:** Terminology guard: *voice through ChatGPT* ≠ *local voice engine* ≠ *direct ChatGPT tool execution*. Count user gestures, not just code features.

**MARUSYA:** This checkpoint supersedes v0.2 as newest **source candidate only**, not a device installation or changed last-known-good app. Earlier sources, SHA custody and frozen product data preserved.

**BONE WATCH / MINING FINDINGS:** Candidate: a cookie-paired inert local chat command card can reduce remote-delivery work without granting generic local shell power. The original user failure remains: even one very long copy/paste can be impractical on a broken touchscreen; require actual usability field acceptance. No Bone ID/XP created.
