# GPOS — Grandma Hands Local v0.1 | CURRENT acceptance and phone handoff

**Date:** 2026-10-30 America/Toronto, build/checkpoint recorded this session.  
**Product/authority:** Existing Grandma Hands workstream and existing GPOS Tool Room. This is a local-only control surface for the existing Termux filesystem gear; not Pocket Helm, another GPOS factory, separate worker department, generic remote shell or cloud listener.

## Owner intent / plain English
- Finish the most useful part of Grandma Hands first so the Owner does not have to repeatedly type commands on a Galaxy S8 with an unreliable touchscreen.
- **Grandpa is NOT required for this version.** It operates entirely on Grandma via `127.0.0.1:8765`; the browser controls Termux through a restricted local Python HTTP service.
- **No Supabase or GitHub** used by Grandma's new local runtime, and no periodic network polling, paid service, APK, Termux package installation or independent cloud relay.
- Critical distinction: this local panel does **not** give this ChatGPT chat direct remote access to the phone. Sending new ChatGPT-selected actions without the Owner's taps still requires a separately authorized communication mechanism. Do not call this missing part complete.

## Recovered sources and preserved state
- Reuses existing `gpos_files_v1_1.py` exact SHA-256 `f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e`; does not overwrite established original Tool Room sources or existing phone files.
- Current visible root: `$HOME/storage/shared/GPOS`; protects `BACKUPS`, `LIBRARY`, `Builder`, `APKs/RELEASED`, old `APK`, private Termux, signer/key custody. Restricts transfers to named files from Downloads or Test, with destinations Test, Applications, APKs/TEST; screens disallow names suggesting protected keys/passwords/backups. `APKs/INSTALLED` is not a transfer destination: installed-app provenance gate preserved.
- Job 001 folder creation manual S8 PASS, Job 002 two real authenticated cloud PING/receipts PASS remain historical. Existing Supabase S8 Hands v5 server code remains as before; Job003 5-minute polling installer remains HOLD and **NOT installed**. Job003 test PING was queued previously; no cloud polling performed to consume it here. Job004 read-only inventory one-paste previously prepared but superseded in suggested Owner workflow by local browser scan; no Job004 on-phone execution falsely claimed.
- Pocket Helm remains the separate future GPOS remote-desktop alternative. Grandpa/Windows prototype not needed for local phone housekeeping.

## New artifacts / exact versions
- `GPOS_Grandma_Hands_Local_v01_OFFLINE.zip` (3 files: `install_v0_1.py`, `hands_panel_v0_1.py`, pinned original `gpos_files_v1_1.py`), 12,174 bytes, SHA-256 **`eb70f4ab0bd03ce1eaee61041498cc4303a1469175cecb85c1b0ef75207aa82e`**.
- `hands_panel_v0_1.py` SHA-256 `d57708046adb75a74fb4fd806a9ac2b602960553c50902d2384ca7759f394116`.
- `install_v0_1.py` checked as embedded in ZIP; executable only via ZIP-hash-pinned tiny Python loader.
- `ONE_PASTE_PHONE.txt` is the exact minimal Python3 one-liner pinning ZIP hash; expects one ZIP downloaded to Termux `$HOME/storage/downloads/` (Android's normal `Download` directory). No network use by installer after ZIP arrives.
- `GPOS_Grandma_Hands_Local_v01_Preview.png` desktop Chromium HTML-only visual preview in 360 px viewport; NOT a screenshot of running Android Chrome.
- Runtime staged to private `~/GPOS/LocalTools/Hands_v0_1` without overwrite. Creates a private persistent high-entropy token (0600); URL available via Termux or automatically opened through `termux-open-url` then Android `am start` fallback. Local browser may be bookmarked while Termux service is alive.

## Implemented capabilities
- Local read-only scan, read-only candidate plan; safe additive approved-folder creation; source/dropdown-driven copy/move after preview and explicit Owner confirmation. The file engine hash-verifies full source/destination copy before deleting source on a selected move; logs original in private receipts. No automatic move of folders, KeyGen signers or archived/released APKs.
- Strict localhost bind **127.0.0.1**, port 8765. Host and origin/referer checks, random secret path plus form token, no CORS, no external dependencies, CSP, bounded body, replay-rejected confirmation, no arbitrary shell endpoints, no auto network traffic, owner-accessible browser STOP.
- Browser buttons tested at 360px width: 52–62px high; no horizontal overflow. Designed for S8 readability, not proven touchscreen function.

## Actual tests (separated by proof layer)
- `test_hands_v01.py`: **21/21 PASS** on isolated Linux filesystem + local HTTP. Covers 403/404 unauthorized access, CSRF, malformed selection, path traversal, protected file rejection, no overwrite, preview-before-copy/move, mutated source refusal, actual copy/move and receipts, STOP, preserved backups/RELEASED.
- `test_exact_delivery.py`: **12/12 PASS** of exact ZIP-loader → staged source → local HTTP → repeated install reuse, STOP, malicious changed local file refusal, tampered ZIP HASH rejection, original protected files retained.
- `test_mobile_visual.py`: **PASS** HTML-only Chromium 360x740 viewport render (not real HTTP in Playwright, because container Chromium localhost navigation was blocked by administrator policy; independent Python HTTP tests did exercise server). No horizontal scrolling; all buttons >=52px high.
- Native Android 9 Termux installation and live Android Chrome activation **NOT TESTED**, Android background survival/boot **NOT QUALIFIED**, and end-to-end direct ChatGPT→phone commands **NOT QUALIFIED**. Do not call system finished remotely until these gates are proven.

## Exact next Owner action / low-touch boundary
When comfortable, the Owner needs to (1) download `GPOS_Grandma_Hands_Local_v01_OFFLINE.zip` to Android normal Downloads, (2) tap COPY for verified `ONE_PASTE_PHONE.txt` one-liner, (3) paste once in existing Termux and press Enter. It verifies full ZIP SHA before running bundled code, installs only versioned local files no-overwrite, starts localhost, opens browser if available. Final expected marker: `GPOS_HANDS_LOCAL_SETUP_PASS`. Once browser opens, tap **SCAN GPOS folders**, without further terminal typing. If download cannot reach Termux Downloads, or anything prints HOLD, stop and diagnose; avoid repeated Owner taps or speculative new ZIPs.

## Status, stages, handoff
**CURRENT STAGE:** P0/Stage 9 local artifact built; Stage 10 Linux fixture and browser-width QA **GREEN**; Stage 10 real Android phone execution **YELLOW HOLD**; Stage 15 continuation checkpoint saved. No background external process in ChatGPT.
**WHOSE TURN:** GPOS preparation and test complete; Owner only for one genuinely unavoidable local-device installation action, whenever comfortable. Further phone tests must be read from provided observed output, not invented.
**NEXT:** Verify actual `GPOS_HANDS_LOCAL_SETUP_PASS` and native S8 browser scan, then improve Termux-on-Android persistence only where field evidence requires it. Never re-activate cloud 5-minute polling for this path. No Grandpa connection required.

**GPOS OPINION:** GREEN to field-test a self-contained on-phone panel; YELLOW native qualification; PURPLE any protected file moves, signing, app release remain under Owner gates.
**Independent DM OPINION:** Agree; a local browser surface reduces terminal interaction without adding a cloud agent. It is NOT a substitute for a ChatGPT-native remote control path, and a browser/local service can be killed by Android. Field test before claiming reliable hands-free automation.
**Jerry:** corrected earlier laptop / Pocket Helm / Supabase routing drift; separate no-Termux-typing from no-touch chat control; keep Owner actions minimal.
**Marusya:** prior Job003 cloud worker HOLD and Job004 manual scan not silently superseded as executed; this is additive on-device path. Original GPOS machines protected.
**Bone Watch:** candidates: use the same offline file engine behind a minimal local HTML interface, separate *command execution* from *communication ingress*, and test ZIP delivery integrity plus entire browser security. No Bone IDs/XP assigned.
