# GPOS Cosmotris — LABFIX01 Full Cycle Production Test Receipt

**Date:** 2026-10-22  
**Owner authority:** “continue in batches until you need me” after Donkey Lab GO TESTING. Scope restricted to an isolated candidate; no Grandpa, existing game, public publishing, device, KeyGen or release system changed.  
**Product stage:** **🟢 laboratory repair candidate** / 🟡 device and marketing acceptance open / 🟣 public alpha and deployment HOLD.

## My English — what happened

The game originally failed its touch-landscape control test: the board appeared, but phone players had no onscreen buttons. Some text also showed mangled arrows and punctuation. We repaired both in a separate copy, without altering game rules or original media. Two builds were then checked: (a) a surgical repair of the archived JS runtime and (b) a **fresh TypeScript-source transpilation** of the same isolated repair using the locally installed TypeScript compiler library.

The five buttons now appear in side gutters in landscape, remain on-screen, avoid the playing grid, and respond to actual simulated taps. Original portrait and non-touch desktop layouts also passed. The original RAR and protected September 21 recovery baseline remain unchanged.

## Verification results

| Suite | Evidence | Actual result |
|---|---|---|
| Patched-JS candidate | 5 viewport configurations, actual touch taps, boot, geometry | **40/40 PASS** |
| Recompiled TypeScript candidate | The same 5 configurations against newly generated JS | **40/40 PASS** |
| Additional regression & custody | Gameplay/NES/Puzzle/audio-negative/save boundary/retained hashes | **23/23 PASS** |

**Not 103 independent certification requirements.** Suites overlap by design. All tests ran in simulated Linux/Chromium 144 via a local-only virtual origin; no genuine phone was tested. Original Donkey Lab October 22 verification (64 PASS/1 FAIL, original landscape failure) is separate. The new repaired candidate passed all applicable new checks.

## Exact modifications

1. `touchMode` initialized from `navigator.maxTouchPoints` to expose controls before first tap. Existing pointer-based fallback remains.
2. Touch-landscape five-button row replaced by three buttons in the left margin and two in the right margin. Portrait and non-touch desktop layout unchanged by construction.
3. Known mojibake text replaced with correctly encoded Unicode arrows, interpuncts, long dashes, ellipses and stars. No NES rule, scoring, soundtrack, textures or game-mode changes.
4. Dev-only probe `touchRects()` added so QA can measure actual button hit boxes; probe is only enabled when `__COSMOTRIS_DEV__` is set.

**Archive SHA-256:** `6463e7030ad9489ecbe20a48c957164f326db2b789347bd4ac19ebb5b6717334`  
**Candidate source `game.ts` SHA-256:** `23e9db9cd268be7ec5fa9b5e9a7e684b2edf0115ca8258e577017277e5b29314`  
**Recompiled candidate runtime `game.js` SHA-256:** `22a490dc826e303a7fd6d843fc3d0f9b6c01bcb1998aca3387ed20c93eacb8d1`  
**Media assets:** source-to-runtime media hashes unchanged in independent regression.  
**Build:** locally installed TypeScript `transpileModule` ES2022, no external dependencies fetched. This passes syntactic transpilation and browser runtime; complete TypeScript semantic type-checking is not claimed.

## Genuine repair proof

- Touch landscape 844×390 and 568×320: 5 real touch targets, individually in viewport/outside the board, LEFT/RIGHT/ROTATE/DROP taps actually worked; DOWN target present, not yet long-press calibrated with a human.
- Portrait 390×844 and 320×568: 5 touch targets present; tested taps respond.
- Desktop 1280×820: no unnecessary touch overlay; keyboard left/rotate/drop/pause works.
- Rotation from portrait to landscape while actively playing preserves controls and does not restart the run.
- Modern four-row seeded fixture scores 40, NES variant scores 300 at Level 1; NES Level29 gravity 16.7 ms; Puzzle mode works; game-over and restart work.
- Audio: 33 buffers decode, 6-track playlist; blocking all 33 requests yields expected network 404 console messages, but the game continues. Initial checker marked the deliberately induced 404 logs as product failure; the checker was corrected, not game code. Live speaker audio not proven.
- New short silent MP4 of real candidate gameplay provided for Marketing. No audio track: browser capture recording is not acoustic evidence.

## Remain HOLD / OPEN

- **Real phone testing** (Samsung S8 Android9 or another Owner-approved device): portrait + landscape taps, down-hold, rotation, pause, audible music/SFX, clipping, interaction under fullscreen/rotation, battery/performance.
- **Real web-page navigation/loading and cross-reload settings persistence:** fake-origin navigation blocked by `ERR_BLOCKED_BY_ADMINISTRATOR` before loading. Previous 10/10 mocked save tests still valid only within their scope; do not invent a reload PASS.
- **Human independent QA and Marketing field evidence:** Playwright and the separate regression suite are locally authored; external testers have not reviewed the repaired game.
- **Actual production build/deployment:** none; source and test files remain an unpromoted disposable LABFIX01 candidate. No online ads, publisher submissions, monetization or signing.
- **Baseline archive caveat:** user RAR had one historical expected log `edge_console.log` absent and six extractor read-status warnings for a sound asset that nevertheless matched its expected full bytes. Do not claim archive-complete 106/106 re-proof.

## GPOS and DM opinions

**GPOS — 🟡:** Technical lab repair demonstrably works under the tested conditions; proceed to an Owner-approved real-device acceptance, preserving the protected baseline and release HOLD.

**DM — 🟢:** The smallest known defects are repaired. Do not rewrite or redesign. Test on a physical phone next and use the real gameplay capture for a bounded Marketing review; no public alpha yet.

## Jerry / Marusya / bone mining

Jerry: avoid calling a canvas render “touch usability verified”; preserve visibility, screen bounds and actual tap response.  
Marusya: September 21 sealed Recovery untouched; September 23 Development baseline preserved; October 22 LABFIX01 disposable candidate awaits real device acceptance.  
Dobby/Gertruda/Bone Smuggler: candidate reusable finding—touch capability and available controls must be established before first gameplay input, and tested across orientation changes. Negative test expectations should not be treated as genuine product errors. **No Bone or XP promoted.**

## Owner gate

**Stop before physical-device installation, real website hosting, project promotion, advertisements or release.** Request separate Owner authorization for the exact real-phone/hosting route. KeyGen remains priority. No Windows/GitHub/remote or paid actions conducted.
