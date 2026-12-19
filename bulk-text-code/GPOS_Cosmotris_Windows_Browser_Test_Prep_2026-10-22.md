# GPOS Cosmotris — Windows Browser Acceptance Prep (22 October 2026)

**Disposition:** 🟢 PACKAGE PREPARED / 🟡 WINDOWS CHROME+EDGE ACTUAL TEST PENDING / 🟣 PUBLIC RELEASE HOLD.

**Owner GO scope:** Prepare the next Windows browser acceptance test, NO RDC and NO PowerShell; preserve original Grandpa Cosmotris and KeyGen. No Grandpa access or mutation performed.

## My English
Existing repaired LABFIX01 game bundled with a one-click local Windows CMD test launcher and a simple PASS/FAIL/HOLD test card. Test on Grandpa in real Chrome and Edge, download each browser's report, return reports/screenshots to GPOS. Private localhost only, no installation, no accounts or hosting; no new game features, no redesign, no updater.

## Evidence and tests
- 88 source package manifest assets rechecked byte-for-byte using SHA256 and size before packaging. Game.js, audio.js, platform.js, lifecycle.js and Pixi engine preserved byte-identical from LABFIX01.
- Local Windows x64 EXE cross-built from provided Go source using Go 1.23.2, CGO off, no external modules fetched. **NOT executed natively on Windows**.
- Local Go server executed on Linux and served the game HTML and audio, localhost-only, blocked POST, blocked executable/batch download, included CSP to block off-site traffic, clean start/stop.
- HTML manual QA card rendered in isolated browser via inline page load; ten question controls and local report download checked.
- Optional preinstalled-Python fallback: localhost pages served, clean exit tested on Linux. Does not fetch or install anything.
- Combined package prechecks: **23/23 PASS**. These are packaging/security/handoff checks, not game certification.
- A browser-admin policy blocks Playwright navigations on this host, including localhost and synthetic origins; this does not show failure of Cosmotris or of Windows localhost. **Actual Chrome/Edge and browser reload evidence still pending.**

## Safety and technical boundaries
- Stable local origin `http://127.0.0.1:18763/` preserves origin for settings persistence checks between local sessions. Each browser stores its own settings. If port occupied, HOLD (do not change browser/security/firewall settings).
- Extract ZIP to new Downloads subfolder; do not place in original `C:\GPOS\Projects\STANDALONE\Cosmotris`.
- `01_START_WINDOWS_BROWSER_TEST.cmd` starts a portable unsigned Windows local server. If blocked by Windows security, do **not** bypass. Optional `02_OPTIONAL_IF_PYTHON_INSTALLED.cmd` works only if Python already installed. If unavailable, report HOLD.
- The server binds loopback only, includes CSP to block off-site requests and no telemetry. QA card exports local text on explicit click; nothing uploads to ChatGPT automatically.
- Test runtime is **not** a Windows installed app, desktop EXE game, mobile build, browser alpha or publisher submission.
- No approved Watchtower recording or remote capability was used. KeyGen remains priority.

## Next gate
Owner performs private Windows Chrome and Edge test in existing Grandpa environment and supplies the manual reports (or screenshots). Next independent QA reviews real results and Marketers assess evidence. Do not mark Windows PASS until proven there. Public release, ads, Android, Steam and GOG remain HOLD.

## Opinions
GPOS: 🟢 prepared handoff, 🟡 device acceptance open. DM: agree—test exact candidate on Grandpa, do not restart game or require RDC.

## 🦴 BONE WATCH / MINING FINDINGS
A stable test origin prevents a false 'save lost' when port changes; absence of verified Windows execution must remain explicit. Existing Marusya/Jerry continuity and Bone-Mining rules preserved; no new Bone or XP awarded.
