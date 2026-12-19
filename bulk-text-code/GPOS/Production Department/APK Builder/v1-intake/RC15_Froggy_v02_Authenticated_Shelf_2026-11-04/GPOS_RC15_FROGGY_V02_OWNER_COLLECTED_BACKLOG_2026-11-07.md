# GPOS Froggy / CDU Media Player — Owner-collected improvements after v0.2 acceptance

**Date:** 2026-11-07, America/Toronto.  
**Current home:** `/GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`  
**Status:** 🟢 Existing Froggy v0.2 installation, appearance and local Lil Baker build method FROZEN/KEEP. 🟣 Improvements COLLECTED ONLY; NO code edit, rebuild, installation, visual redesign or background work authorized by this note.  
**Provenance:** Direct Owner request following real installed v0.2 screenshots and test reports, 2026-11-07. Owner explicitly: “Nothing to do just write down and remember. We'll collect.”

## Future backlog, Owner words resolved into practical acceptance intent

1. **Material Factory visual refinement — EQ controls AND visual depth.** Preserve Froggy green skin/theme, dark metallic/player framing, and the visible green equalizer as accepted. Replace the generic-looking circular EQ slider handles with more distinctive, stylistically coherent controls, and give the whole interface more **visual depth / dimensionality / tactile relief**: subtle layering, gentle bevels, inset panels, carefully controlled highlights/shadows, and a more tangible instrument-panel feel, using the *existing* Material Factory and established design crew (Marge/Jenny when needed). Avoid excessive 3-D effects, heavy gloss, crowded controls or loss of text contrast; keep EQ knobs easy to grab on Grandma. Do not strip or replace the approved skin, color language, equalizer function or existing home-screen shortcut. Design is suggestion/collection only; actual visual alternatives and touch usability should be evaluated before Owner selection.

2. **Close-from-recents should stop the music.** On Android/Grandma, when Owner closes/swipes the CDU Media Player application away from the recent-apps view, music should stop and the corresponding media playback/notification controls should cease showing an active player and clear when appropriate. This is desired observable behavior, **not yet implemented or verified**. Investigate lifecycle/service/media-session behavior in next authorized work cycle; use Android 9 and the real phone as acceptance target. Do not equate pressing Pause or navigating away with swiping the task away; test that exact action and actual notification/player behavior. Preserve normal playback and UI otherwise.

## Previously collected, still parked
- Settings dialog update button visually too thick, awkward to access in portrait on Owner device; Settings dialog disappears upon rotation back to portrait. Owner parked these; updater's actual install flight still not qualified. Do not silently claim fixed.

## Frozen provenance / nonactions
- Installed v0.2 accepted; green EQ working; normal multi-song selection working; unwanted queue-row ▶ removed; original metal theme and prior home-screen icon preserved. Local signed APK SHA256 `7212a4a6b130a6f0aba1c3f3e3578e2dfb29bb46365f9aa7000a0d6e91ab80c4`; signed artifact copied to existing GPOS Downloads and TEST shelf. Actual APK update-from-APK flight remains untested.
- Existing `GPOS_RC15_FROGGY_V02_LOCAL_LILBAKER_METHOD_FROZEN_2026-11-07.md` is retained unchanged. This backlog is **additive**, not a change to the frozen method.
- No test, code change, material generation, signed APK, app installation, automation or system modification carried out in this collection step.

## Next action / GPOS and DM judgement
**GPOS OPINION — 🟢 KEEP** current working player; **🟣 HOLD** any refinement until Owner separately authorizes next cycle.  
**DM OPINION — 🟢 AGREE**; stop playback on swipe-away is a functional correctness issue, while aesthetic EQ handles are a design iteration. Both can be handled later without destabilizing installed v0.2.

**Jerry:** Don't confuse a visible notification with proven background audio behavior. Preserve exact meaning of `swipe away from recents → playback stops + notification clears`; avoid styling changes that reduce slider control precision.  
**Marusya:** Keep this as an additive backlog in the existing Froggy RC15 home; current accepted binary and frozen recipe remain the LKG.  
**Dobby/Gertruda/Bone Smuggler:** Candidate reusable lifecycle QA pattern (swipe-away, audio session, Android notification) for appraisal later; no new Bone or XP claimed.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate: native Android media-player teardown must be validated for both audio output and notification/service persistence, not inferred from activity disappearing. No promotion or XP.
