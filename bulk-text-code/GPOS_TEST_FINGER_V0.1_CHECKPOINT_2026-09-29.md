# GPOS TEST FINGER v0.1 — CHECKPOINT — 2026-09-29

Status: 🟡 80% / BUILT + STAGED / OWNER INSTALL + ACCESSIBILITY GATE PENDING

## Purpose
Bounded mechanical UI regression testing for GPOS-owned Android applications. Initial hard whitelist is only `com.gpos.mediaplayer`.

## Proven build state
- GPOS Media Player v0.1 remains 🟢 100% runtime proven on Samsung Galaxy S20 FE.
- Media Player test-hook update version: `0.1.1-testhook`, versionCode 2.
- Test hook adds an internal 10-second silent WAV generator for mechanical playback/seek testing. It does not use the Owner's personal music picker.
- Updated Media Player APK built successfully through existing GPOS APK Builder + libVLC AAR adapter.
- GPOS Test Finger package: `com.gpos.testfinger`, version 0.1.
- Test Finger APK built successfully through GPOS APK Builder.
- Test Finger APK SHA-256: `28fd27faf9c71dc92cf887993bd3377754a7e653789a93b8e15a964154edded4`.
- Accessibility service config hard-whitelists `com.gpos.mediaplayer`.
- Service receives UI events only for the whitelisted package.
- Runner verifies foreground package before each operation.
- Buttons use Android accessibility click actions.
- Seek and volume sliders use bounded Accessibility gestures calculated from the bounds of known Media Player resource IDs.
- Intended smoke sequence: PLAY -> PAUSE -> RESUME -> seek forward -> seek back -> volume down -> volume up -> STOP -> PASS/FAIL receipt.
- Receipt writer targets `Download/GPOS-TestFinger-last.txt`.
- Deep-link trigger exists for `gpostestfinger://run?target=mediaplayer`; only the known `mediaplayer` target is accepted.

## Current security/authority boundary
- This is not general phone remote control.
- No arbitrary coordinate command API exists.
- No arbitrary package target parameter exists.
- Current v0.1 whitelist contains only `com.gpos.mediaplayer`.
- Android Accessibility permission remains an Owner/device security gate and must not be bypassed.
- Major human-feel/audio qualification still belongs to the Owner.

## Installer routing
Automatic Supervisor installer handoff for this pass was blocked by the platform safety layer. No bypass was attempted.
Both verified APKs were instead staged through existing bounded Grandma machinery into normal shared Downloads:
- `Download/GPOS-Media-Player-0.1.1-testhook.apk` — 24,415,549 bytes
- `Download/GPOS-Test-Finger-v0.1-debug.apk` — 21,047 bytes

## Next exact action
Owner:
1. Open Downloads and install/update `GPOS-Media-Player-0.1.1-testhook.apk`.
2. Install `GPOS-Test-Finger-v0.1-debug.apk`.
3. Open GPOS Test Finger and tap ENABLE TEST FINGER.
4. In Android Accessibility settings, enable only `GPOS Test Finger`.

After that, GPOS should trigger the Media Player smoke test and retrieve `GPOS-TestFinger-last.txt`. Do not ask the Owner to perform the actual button/slider regression sequence.
