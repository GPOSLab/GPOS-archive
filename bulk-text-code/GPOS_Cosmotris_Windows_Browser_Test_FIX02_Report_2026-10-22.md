# GPOS Cosmotris — Windows Browser Test FIX02

**2026-10-22 — OWNER screenshot review / TEST INSTRUMENT REPAIR**

## What the Owner showed

- `127.0.0.1:18763/TEST_CARD.html` loaded in the Windows browser: server works.
- `127.0.0.1:18763/RUNTIME/COSMOTRIS.html` displayed: `Could not start: Current environment does not allow unsafe-eval, please use pixi.js/unsafe-eval module to enable support.`
- Browser interface in screenshot is **Brave**, not independently verified Windows Chrome or Edge. Do not mark those browser tests PASS.
- Immediate QA: **FAIL game launch**, remaining game checks **HOLD** until new candidate run.

## Reproduced cause

The earlier test kit's Go/Python local server sent `Content-Security-Policy: script-src 'self' 'unsafe-inline'`, which disallows `eval` and `new Function`. The archived PixiJS 8.19.0 engine still uses runtime code generation without its CSP compatibility extension, so the policy triggered its renderer start guard.

## Exact FIX02 change, LIMITED TO TEST INSTRUMENT

- Local server response on **`/RUNTIME/*` only** now uses `script-src 'self' 'unsafe-inline' 'unsafe-eval'` (local-only test route).
- Test-card pages remain under the original stricter policy.
- `connect-src 'self'`, `object-src 'none'`, `frame-ancestors 'none'`, `no-store`, loopback-only binding, method/filter guards unchanged.
- Same fix applied to both Go Windows server EXE and pre-installed Python fallback.
- Added optional CMD shortcuts `03_OPEN_IN_CHROME.cmd` and `04_OPEN_IN_EDGE.cmd` because Owner's default browser is Brave; Chrome/Edge acceptance must not be silently scored from a Brave test.
- **Every game runtime/audio/asset file remains byte-identical to original test kit.** No game source code, scoring, music, graphics, original RAR, Grandpa project, Android or KeyGen modifications.
- No Windows/browser security settings, Shields or browser flags need changing. This is a local QA-only security-policy exception. A production website should use the official PixiJS CSP-safe extension, remove eval needs, or undergo a separate publisher security review instead of copying this exception blindly.

## Real verification (not simulated Windows gameplay)

- **88/88 automatic checks passed**: full runtime byte matching, server CSP across game and test card, served JS/Pixi/audio hashes, refused executable requests and POST, clean stop, Python fallback parity, Windows PE header check, no RDC/PowerShell, and browser-side CSP negative and positive check via injected page content.
- Browser eval demonstration in isolated Chromium reproduced old policy BLOCKED / new policy ALLOWED.
- Windows binary was cross-compiled and not executed in Windows in this environment.
- Sandboxed Chromium cannot navigate normally to `localhost`; **full Cosmotris boot in Brave/Chrome/Edge with FIX02 is not yet verified**. Only real Grandpa test can close that gate.
- Independent release QA and public alpha remain HOLD.

## Owner quick steps

1. Press **Enter** in the old black CMD window to stop the original test server. Close its tabs.
2. Download and **Extract All** this **new FIX02 ZIP** into a different new Downloads folder. Never overwrite the original Grandpa Cosmotris.
3. Double-click `01_START_WINDOWS_BROWSER_TEST.cmd` from the extracted FIX02 folder.
4. Double-click `03_OPEN_IN_CHROME.cmd` (or `04_OPEN_IN_EDGE.cmd`) and click **OPEN THE GAME**. If Brave launches as default, use the named shortcut, not an unknown browser.
5. Send a screenshot of the game or any new error. If it loads, test keys/audio and then the saved-settings reload. Keep CMD open during test; press Enter when done.

## GPOS QA verdict

🟢 Verified instrument fix in isolated environment; 🟡 real Windows Chrome/Edge complete-startup pending; 🟣 actual public release HOLD.

**BONE WATCH:** Regression gate should explicitly test production CSP vs Pixi shader runtime before handing a local web game to an Owner. Browser launchers should not silently treat Brave as Chrome. No XP / Bones awarded.
