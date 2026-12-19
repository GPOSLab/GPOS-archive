# GPOS — Zoidberg Webamp Salvage Docket
**Date:** 2026-11-01 (America/Toronto)
**Scope:** Read-only Webamp/Butterchurn discovery, public-source comparison, and GPOS Media Player historical-source reconciliation.
**Status:** 🟢 browser reconnaissance 4/5 defined checkpoints; 🟡 component candidates not lab-qualified; 🟠 original code-16 complete-source/dependency closure unresolved; 🟣 no changes to protected original, no build, installation, signing, or release authorization.
**Authority:** Owner → existing GPOS Mission Control / Reanimator route. **This is an additive conversation handoff, NOT an overwrite of current project sources or a new factory.**

## My English
The Internet Archive page runs Webamp, with playlist and skin supplied by the website. The referenced code is **Webamp 2.2.0 `webamp/butterchurn`**; public Webamp documentation currently labels **2.3.1** as the current released version. We do not need to reconstruct compressed website JavaScript. Recover reusable organs from published source and compare with our existing GPOS Media Player, not RGC.

## Screenshot evidence in this conversation
1. `details-webamp.js` imports `https://esm.archive.org/webamp@2.2.0/butterchurn`.
2. Website integration prepares track objects `{ metaData: { artist, title }, duration, url }` and assigns `options.initialTracks`.
3. Optional `.wsz` skin selected via `options.initialSkin`.
4. The site calls `this.render(options)` then `new Webamp(options).renderWhenReady($theatre.get(0))`.
5. This proves browser-side initialization only, not Android/WebView compatibility or reuse permission for arbitrary skins/presets.

## Relevant GPOS cellar receipts (historical or reported: do not upgrade silently)
- `GPOS_BONE_MINING_BATCH_2026-09-29_MEDIA_PLAYER_V06.md`: `EqualizerPanelController` and `RetroActivityView` existed in version 0.6. Activity trace was synthetic, not measured PCM/FFT; audible EQ effects unverified in that receipt.
- `GPOS_BONE_MINING_BATCH_2026-09-29_MEDIA_PLAYER.md`: libVLC equalizer wrapper, local-media intake, native AAR packaging, and playback-state animation recorded as candidate reusable components, not automatically promoted gears.
- `GPOS_MEDIA_PLAYER_COMMERCIAL_REFURB_CURRENT_2026-10-04.md`: `PlaybackController`, Android visualizer/spectrum, protected original presentation and separate commercial candidate described.
- `GPOS_MEDIA_PLAYER_COMMERCIAL_RC1_55PCT_2026-10-04.md`: historical protected original `com.gpos.mediaplayer`, code 16, version 1.0, rollback APK SHA-256 `ccaeeadf06286032ac7eef326ad041b6e5e91cda744309ac0210e49594db3c2b`; RC clone isolation documented. Not proof of a new device build today.
- `GPOS_Media_Player_Source_Recovery_Batch01_2026-10-22.md`: source reconstruction remained IN PROGRESS. Historical 65 paths versus 102-file source inventory; 14 later-readback mismatches; missing `deps/libvlc-all-3.7.6.aar`, builder/old keystore/original APK in that recovery scope. Do not replay source variants as a verified whole.
- `GPOS_MEDIA_PLAYER_OWNER_NAMING_2026-10-30.md`: Owner chose human-facing name **GPOS Media Player**; Owner screenshot shows Android UI + 52-track playlist + STOPPED state, not fresh audio playback/signer lineage. Keep separate from RGC and `firstbun` experiment.

## The 13 salvage candidates (not transplanted)
| # | Organ | Potential recipient/use | Reality & disposition |
|---|---|---|---|
| 01 | Butterchurn WebGL2 visualizer | Optional GPOS heavy visualization; maybe later Grandpa/Web UI | 🟡 SOURCE, requires actual audio Web Audio node & GPU/Android proof |
| 02 | MilkDrop preset selection, fade/rotation | User-selectable show/party modes | 🟡 SOURCE; licensing of individual textures/presets must be reviewed |
| 03 | Spectrum/waveform/FFT idea | Replace synthetic activity trace with measured audio | 🟡 IMPLEMENTATION PATH; native Android Visualizer is 8-bit mono/FFT, requires permission/session, libVLC attachment unproven |
| 04 | Classic `.wsz` skin parsing/layout | UI Forge study and original GPOS skin contract | 🟡 STUDY; classic skin assets/Winamp brand not automatically licensed |
| 05 | EQ slider, curve, skin-defined states | Improve existing GPOS EQ presentation | 🟢 DESIGN REFERENCE; preserve libVLC DSP chain |
| 06 | Standalone `winamp-eqf` parser | Optional EQ preset import/export | 🟡 CANDIDATE, translate bands to libVLC response instead of claiming exact equivalence |
| 07 | Playlist/edit/shuffle/repeat | Compare with existing queue | 🟡 METHOD; native implementation already has intake/queue history |
| 08 | Metadata / duration / URL Track object | Unified local/radio track model | 🟢 DESIGN PATTERN; not a new remote music-search entitlement |
| 09 | Layout/window positions/mini player | Desktop-style panel system and mobile modes | 🟡 UI REFERENCE; mobile touch geometry differs |
| 10 | Custom picker/provider hooks | Future local/folder/provider/radio intake | 🟡 ADAPTER PATTERN; each provider permissions/licensing separate |
| 11 | Media session / keyboard event model | Wired headphones, hardware/media controls, desktop hotkeys | 🟡 PATTERN; native controls should not compete with web UI |
| 12 | Bundled versus lazy entrypoints | Do not ship heavy shaders until needed | 🟢 ARCHITECTURE PATTERN; not measured APK size/performance |
| 13 | Embedded web player / custom media interface | Browser demo, optional Grandpa client; external engine bridge | 🟡 CUSTOM MEDIA INTERFACE EXPERIMENTAL/UNSTABLE per Webamp docs; no Android contract proven |

## Key external source references
- Webamp source and code-vs-brand license distinction: https://github.com/captbaritone/webamp
- Current public changelog (2.3.1; 2.2.0 Butterchurn entrypoint; 2.3.0 `renderInto` and preset override): https://docs.webamp.org/docs/changelog/
- Webamp constructor (tracks, skins, layout, pickers, media sessions, preset override): https://docs.webamp.org/docs/api/webamp-constructor/
- Webamp custom-media interface explicitly unstable: https://docs.webamp.org/docs/api/custom-media-impl/
- Webamp bundle variants: https://docs.webamp.org/docs/api/entrypoints/
- EQ and `.eqf` file: https://docs.webamp.org/docs/features/equalizer/
- CORS constraints for skins/audio: https://docs.webamp.org/docs/guides/cors/
- Instance-method disposal warning: https://docs.webamp.org/docs/api/instance-methods/
- Butterchurn standalone API and WebGL2 prerequisite: https://github.com/jberg/butterchurn
- Butterchurn preset repository license; separately inspect individual historic preset rights: https://github.com/jberg/butterchurn-presets
- Android Visualizer capture fidelity, permission, session: https://developer.android.com/reference/android/media/audiofx/Visualizer
- LibVLC media playback/streaming/video and LGPLv2 engine distinction: https://github.com/videolan/vlc-android

## Critical technical decisions and seams
1. **One playback clock.** Current native libVLC and browser Web Audio are independent decoders/sessions. Butterchurn `connectAudio(audioNode)` cannot simply be attached to a Java/libVLC player. First evaluate a supported audio tap; do not run two players in parallel merely to animate a waveform.
2. **Lightweight native first, GPU optional.** Android Visualizer gives low-resolution mono waveform/FFT requiring `RECORD_AUDIO` and a compatible session; libVLC session/audio-output compatibility requires measured evidence. Native PCM callbacks may change audio output and are not a free drop-in.
3. **Source custody.** Code16 original, commercial RC, later TEST UI, and RGC Personal Deluxe are different identities. Exact installed signing/source lineage still open.
4. **Licenses and security.** Webamp/Butterchurn repository code MIT; original Winamp trademarks/art and arbitrary community skins/presets are not auto-cleared. libVLC Android LGPLv2 engine obligations differ from VLC Android GPL application. Respect own notices and proprietary content rights.
5. **Versioning.** Archive sample's 2.2.0 is a valid provenance reference, not a universal LKG. Latest docs describe 2.3.1 but no upgrade authorized. Current Webamp docs warn `dispose()` may still leak instances.
6. **Search/video/radio.** Webamp is not a universal licensed Internet music catalog or native video system. libVLC already provides a potential core for video and network streams; actual source/UI status and provider rights must be verified separately.

## Proper method/crew (method selection is NOT worker invocation)
Zoidberg (Owner-approved Reanimator casting) + Gertruda/Ray source authentication; Dobby manifest/custody; Research Fairy bounded local-source search and Source/Evidence/Archive Fairies only when qualified host/contract genuinely accessible; Mario/Luigi audio and data-flow sockets; Marge/UI Forge original visual treatment; Dr. Hibbert (Owner-approved Plastic Surgeon) AFTER source/compatibility qualification; Donkey/Farnsworth checks, Spike release only if a real release is in scope; Jerry semantics and Marusya current-state handoff. NO independent Fairy worker executed in this particular docket.

## NEXT exact safe action
Read-only identify the latest legitimate GPOS Media Player original source location/version/manifest and libVLC binary dependencies; reconcile Oct22 variant discrepancies. Inspect `PlaybackController.java`, `EqualizerPanelController.java`, `RetroActivityView.java` (or current successor names), Android session/visualizer usage, and whether measured audio data is available without disturbing libVLC playback. Then produce an audio-tap compatibility matrix with 3 alternatives: Android native Visualizer, safe native PCM/analyzer tap, or isolated Butterchurn/WebView proof. No coding/installation/signing without Owner-authorized bounded surgery.

## MARUSYA / BONE WATCH
**KEEP:** Protected original, code-16 historical LKG hash, later Owner-approved product name, RGC design freeze, this read-only external-source evidence.
**OPEN:** current source/dependency completeness, real audio tap, GPU/Android performance, licensing of bundled assets, source/currentness reconciliation, actual fairies/runtime permissions.
**NEW CANDIDATES (not Bones/XP):** audio-visualizer interface contract; independent EQF translator; player skin/layout reference contract; license-safe preset vetting checklist; single-playback-clock QA rule; Webamp vs libVLC compatibility gate.
