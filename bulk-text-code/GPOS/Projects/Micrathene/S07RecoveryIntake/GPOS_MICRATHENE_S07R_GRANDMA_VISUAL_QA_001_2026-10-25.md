# GPOS Micrathene S07R — Grandma Device Visual QA 001

**Date:** 2026-10-25, observed phone screenshot 10:05 local.
**Image supplied by Owner:** `Screenshot_20261025-100513.jpg`, 747x1536 JPEG, SHA-256 `fb1d0467de6dcd6d04e95e2a92c2905f98e74c823149dd86424ecd69e335895b`.
**Device:** Samsung Galaxy S8 / Android 9 (Grandma), per established Owner context.
**Build:** S07R reconstructed test APK (not original finished S07, not released), previously built, debug signed, copied into canonical GPOS/APKs/TEST/Micrathene. Production Stage 13 / Spike HOLD.

## Direct screenshot evidence — factual

- S07R Micrathene Browser is running in foreground. Top bar displays `MB · Micrathene Browser`.
- `https://m.youtube.com` visible in the address field; YouTube mobile homepage/feed rendered with images, controls, ad placement and content.
- Five first-row browser controls visible: `Back`, `Reload`, `Tabs`, `Media`, `Menu`.
- Second-row controls visible: `Shield`, address field, `Go`, `Arrange`.
- A native page-sponsored card/video placement labelled `Sponsored · Walmart Canada` and `Rollback savings are in season` is visible. Shield status (enabled/disabled), interception logs, and whether it was tapped are **NOT** determined by the screenshot. Do not report an unqualified ad-shield functional failure. Host-list/WebView ad shields may not suppress YouTube same-host ads; verify behavior on a simpler independent ad/tracker test site before making blocking claims.
- App lower controls, occupying roughly 1205–1435 screenshot vertical pixels, visibly overlap/occlude a portion of YouTube's own bottom navigation controls (e.g., Home and You navigation area). Screenshot identifies visual occlusion, not necessarily broken interaction. Follow up on usability/obstruction and controllability of collapse/arrange feature.
- Browser's title bar is in upper region. The screen's damaged-touch zone makes actual tap reachability unverified.

## Status ledger — evidence-limited

- **INSTALL & OPEN:** PASS for an independently running app screenshot (not evidence of installer flow, signature identity or permissions on this specific install).
- **WEBVIEW PAGE DISPLAY:** PASS (YouTube mobile feed visibly loaded; does NOT confirm sign-in, video playback, performance or navigation usability).
- **VISIBLE CONTROLS:** PASS as visual presence only; functionality of each control HOLD.
- **AD SHIELD:** HOLD — enabled state unknown; YouTube ad visible.
- **UI FORGE / ON-DEVICE USABILITY:** OPEN ISSUE S07R-VIS-001 — bottom overlay occludes host-page navigation.
- **MAR(G)E / BLUE DRAGON LAUNCH ICON:** HOLD — final art handoff absent, original S02 icon assets retained in reconstruction.
- **MEDIA / TABS / BOOKMARKS / DOWNLOADS / SCREEN-OFF AUDIO:** HOLD — no runtime proof in screenshot.
- **SECURITY, INDEPENDENT QA, SPIKE, PRODUCTION RELEASE:** HOLD.

## Recommended smallest next Owner test

Ask whether Shield is currently enabled and check it on a simple ad-supported website, then inspect Tabs and Media once basic navigation stable. No APK rebuild or new version until specific defects are reproduced. Preserve working S02. No assertion that YouTube advertising can be fully eliminated by host-based filtering.

## Guardrails

Test folder is canonical for this APK; no automatic promotion to RELEASED. Image observation is Owner-supplied evidence; no independent device automation or hands-on physical tap QA was performed by assistant. This note does not constitute creative, security or production sign-off.
