# GPOS Cosmotris — Donkey Lab QA Receipt (22 October 2026)

**Owner authorization:** GO TESTING for the existing September 23 candidate, compared against the original September 21 recovery baseline. Testing only; no changes or publication.

## Test verdict

- **🟢 PASS — bounded desktop/portrait browser lab functionality.** Recovered September 21 sealed runtime, development baseline, and September 23 candidate all launched; actual browser controls moved/rotated/locked game pieces, paused/resumed; game-over and restart worked; NES and puzzle-mode checks passed.
- **🔴 FAIL — touch-enabled phone landscape controls.** At 844×390 mobile emulation with `navigator.maxTouchPoints=1`, game entered playing with no on-screen controls (`touch_count=0`). No real Android device was tested.
- **🟠 UI seam — mojibake.** Visible controls and game-over headings exhibit garbled encoded punctuation/arrow characters. Visually observed in fresh screenshot, with supporting source strings.
- **🟡 Audio — browser decoder evidence only.** 33 sound buffers decoded, six music tracks registered, `musicPlaying=true`. No ear-listening or physical-speaker acceptance. All 33 sound assets intentionally denied in a negative test and gameplay still proceeded correctly.
- **🟡 Save adapter — synthetic storage PASS; real browser reload HOLD.** 10 assertions tested local-save schema, bounds, malformed input, offline score fallback using a Node mock storage backend. Actual cross-navigation persistence could not be tested in the locked-down browser environment.
- **🟣 HOLD — actual Android phone/browser compatibility, production web hosting, outside player testing, Steam/GOG and alpha/public release.** No authorization or execution of those steps.

## Check counts and validity

- **64 applicable assertions PASS, 1 FAIL**, including repeated equivalent checks against three code versions. Not 64 independent acceptance gates.
- The first 3 hard-drop checks used an invalid occupancy counter (`Boolean(-1)` counted empty cells). **They are excluded**, replaced with corrected independent checks requiring exactly four new grid values ≥0 plus a next-piece spawn.
- Four-line synthetic-fixture scoring: NES Classic Level 1 **300 points**, Modern Level 1 **40 points**. Single-line fixture: **10 points** in each at Level 1. The grids were injected as synthetic test fixtures, not achieved through unaided human play.
- The end-to-end ordinary hard-drop sequence reached `gameover` after 11 drops and successfully restarted. The captured silent 11.04-second video is from the actual latest runtime, not a generated animation.

## Actual source and environment

- User-provided archive: `Cosmotris.rar`, **6463e7030ad9489ecbe20a48c957164f326db2b789347bd4ac19ebb5b6717334** SHA-256. Protected original was never edited.
- September 21 sealed runtime JavaScript: **95b0488476c773cd934b8a5778a9dfb9a4610f9648bf638113f719bac7c8def5**.
- September 23 candidate JavaScript: **3d3435072c2b1679be217e94fc3e50f70f51a4ddd2aafd7a9a9316243ef58906**.
- Candidate test HTML: `index.s09.html` (sha256 **3242670bddaae0b823e21ce78375872890b902f6d2c572635a0d4b1f612e4a49**).
- Runtime: isolated Linux container, Chromium 144, Python Playwright; local-only interception supplies original archived assets. Web page navigation restrictions required `page.set_content` + local request fulfillment. No remote application backend, no Grandpa/Watchtower, no physical Android browser, no CI, no paid tools or production state.
- Browser screenshot views tested: desktop 1280×820; short desktop 1280×600; touch portrait 390×844 and small 320×568; simulated tablet 820×1180; touch landscape 844×390. These are viewport configurations, **not actual device tests**.
- Input source: extracted immutable archive copy. Every requested game resource was resolved locally, and no page-execution exceptions occurred in main test paths. Core 3 versions reached playable-ready.

## Archive caveat

- RAR extraction emitted 6 recoverable read-status warnings for repeated copies of `sfx8-levelup.wav`, but each resulting WAV is complete, identical SHA-256, and ffprobe recognises valid PCM audio (0.536463s). This does not prove every archive block is certified; use proper RAR validation for archive release custody.
- Earlier inspection of sealed historical 106-entry ledger found only 105 entries represented in supplied RAR (missing `EVIDENCE/edge_console.log`). Preserve this exact provenance caveat, despite original historical 106/106 seal receipt.

## Defects / next gates

1. **P1 — mobile landscape:** Decide whether phone-landscape is supported. If supported, supply real on-screen controls when a touchscreen is present even if aspect ratio triggers desktop layout. If intentionally unsupported, enforce/explain orientation rather than silently making gameplay unplayable.
2. **P2 — mojibake:** Repair text encoding only within separately authorized Development candidate, preserve the approved visual design and retest via screenshots.
3. **P2 — actual website/Android:** Reproduce original remote 'game not loading' scenario using the qualified real browser route, check assets and save persistence, perform supervised real-device touch/audio tests.
4. **P2 — Marketing:** Use this genuine silent gameplay video and screenshots as preliminary visual evidence only; consumer retention and ability to recruit players remain unknown.

**Owner gate:** No code edits, no Grandpa modifications, no public alpha, no publisher account, no installer/update, no signing or commercial release. **KeyGen retains existing priority.**

**Independent verification note:** External independent human/device QA has not occurred. Test harnesses and checker are locally authored; two-layer programmatic checks, forced negative input, and screenshot review are present, but do not claim external independence.

## 🦴 BONE WATCH / MINING FINDINGS

- Corrected a false positive in occupancy counting: `-1` is an empty cell, yet truthy in JavaScript. Recheck actual postconditions rather than convenient counters.
- Browser successfully reaching the title screen is not proof the touch-control layout is usable in both orientations.
- Archive-complete file payload can coexist with RAR extractor warnings; record and recheck both byte hashes and tool diagnostics.
- Maintain clear proof boundaries: web browser simulation ≠ real Android hardware; decoded audio ≠ heard sound; synthetic storage ≠ reload persistence; laboratory QA ≠ public release.
No new Bone or XP promoted.
