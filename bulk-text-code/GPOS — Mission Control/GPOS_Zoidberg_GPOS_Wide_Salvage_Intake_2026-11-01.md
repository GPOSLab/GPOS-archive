# GPOS — Zoidberg / Reanimator GPOS-Wide Salvage Intake
**Date:** 2026-11-01 America/Toronto  
**Status:** 🟢 18 leads documented; 🟡 not yet technically qualified; 🟠 precise live GPOS source and external-to-native audio socket unresolved; 🟣 protected original/sign/install/release unchanged.  
**Owner scope:** GO for salvage catalogue / GPOS-wide future reuse. This does not authorize an APK change or bypass human gates.  
**Record class:** Additive portable INTAKE for existing GPOS Reanimator v2 / TOOL007 / Organ-Bone Catalogue. **Not** proof that the canonical catalogue, Gear Shop, or remote Grandpa files were modified.

## Practical meaning
We found 13 candidate organs in Webamp and then 5 useful related leads, making 18 *local research candidates*. We saved the exact source pointers, where they may help future GPOS work, and what evidence would be needed to reuse them. None has been independently bench-qualified or transplanted.

## Current original GPOS Player caveat
- Original code-16 v1.0 rollback hash historically recorded as `ccaeeadf06286032ac7eef326ad041b6e5e91cda744309ac0210e49594db3c2b` (October 4 checkpoint; not freshly rehashed).
- October 22 original source recovery found 65 historic source paths against 102-file different inventory; 14 later-readback divergences; original `libvlc-all-3.7.6.aar` not materialized in that work. Do not represent a complete current buildable checkout.
- October 30 Owner adopted name **GPOS Media Player**, screenshot showed 52-track UI STOPPED. Do not conflate it with RGC, commercial RC or firstbun.
- Native libVLC DSP EQ is an existing historical candidate; synthetic RetroActivityView is not genuine PCM/FFT analysis.

## Recovery / scope gates
- USE `RIGHT MEMORY, AUSWEISE, CELLAR BEFORE BUILD, TOOL006, TOOL007`, and the Reanimator v2 established route. Avoid an invented new factory.
- Source Fairy, Research Fairy and Evidence Fairy are relevant bounded capabilities, but **none was executed this mission**; do not invent worker receipts.
- Grandpa device `DESKTOP-ERC405G` was **offline** at check; this intake is not yet stored in the authoritative original Organ Catalogue or Gear Shop.
- To graduate a candidate: source version/commit and licence/notices → current GPOS socket → isolated negative + positive proof → regression on actual recipient → Owner gate where required → existing Gear Shop, with Marusya and provenance.
- Public Webamp code declared MIT, but original Winamp names/art/media and individual third-party skins/presets must not be automatically classified as cleared. `Bamp` code license was not confirmed here.
- No external source repo files, packages or binary dependencies bundled in this ZIP; references only. No device, build, test or deploy occurred.

## Local candidate inventory (C01–C18 are not permanent Organ/Bone numbers)

| Temporary ref | Candidate | Intended GPOS future use | Provisional TOOL007 disposition | Blocker |
|---|---|---|---|---|
| C01 | Butterchurn visualizer | Optional Web visualizer; Grandpa desktop, later GPOS Media Player | PARK | WebGL2/WebAudio node; no proven bridge from native libVLC; performance/rights |
| C02 | MilkDrop preset packs | Visualizer presets; demonstrations; future original scenes | PARK | MIT repository declaration does not individually clear every historic author preset or texture |
| C03 | Real waveform / FFT model | GPOS Player; BPM Counter; diagnostics | MERGE | Existing RetroActivityView is synthetic; verify actual libVLC audio tap and permission; mono/8-bit capture |
| C04 | Winamp .wsz skin parser | UI Forge layout/parsing research | PARK | Do not transfer Winamp branding or arbitrary third-party bitmaps; geometry for mobile differs |
| C05 | Equalizer slider and curve representation | Existing GPOS EQ display and presets | MERGE | Existing libVLC EQ should remain authoritative; slider is not proof of audible EQ |
| C06 | Winamp .eqf parser/writer | Optional EQ preset import/export; BPM tools | PARK | Current source lives in monorepo; translate frequency bands; test round-trip; preserve notices |
| C07 | Playlist shuffle/repeat/track flow | GPOS Player, local radio, queue widgets | MERGE | Existing local-media queue already implemented; compare missing functions not replace core |
| C08 | Track metadata and URL adapter | Shared local/stream track model; BPM intake | MERGE | Playback provenance, provider licences, and URL failure behavior remain independent |
| C09 | Multi-window / mini player layout | GPOS desktop shell; personal player panels | PARK | Touch and safe-area geometry differs from desktop classic skins |
| C10 | Custom picker / source provider hook | Radio/folders/provider adapters; one player | MERGE | Each source needs security, permission, API and licensed content scope |
| C11 | Playback and media control coordination | Media keys and headphones; Grandpa hotkeys | MERGE | Do not run two media sessions or create duplicate media-key owners |
| C12 | Optional bundle / lazy visualizer loading | Small phone APK; optional WebGL scene; low-resource mode | SALVAGE | Readiness candidate only: bundle/network/offline behaviour not benchmarked on device |
| C13 | Webamp embedding and custom media bridge | Browser/Grandpa demonstrations; future controller | PARK | Custom media interface explicitly unstable; WebView permissions/CORS and disposal issues |
| C14 | Animated .ani cursor converter | UI Forge web/desktop retro cursor effects | PARK | Not relevant to native touch; check individual cursor artwork reuse rights |
| C15 | EEL-to-WebAssembly compiler | Procedural visual FX research; mathematical experimentation | PARK | WASM execution/sandbox/CPU limits and third-party license/inputs need inspection |
| C16 | Modern Winamp skin prototype | UI Forge and Marge for adaptable window layouts | PARK | Prototype, not proven production runtime; preserve separate GPOS identity |
| C17 | Skin Museum indexing / archive metadata | GPOS Material Factory metadata, catalog dedupe, preview receipts | SALVAGE | Public DB schema documented; underlying SQLite data not in repository, no imported skin rights |
| C18 | Bamp layered skin editing workflow | UI Forge layered source, asset state variants, conversion QA | PARK | Repository has public source; license not established in this pass, NO code copying or repackaging |

## Highest-value no-build experiments (priority order)
1. **One native playback clock, real audio measurements.** Read-only inspect latest `PlaybackController`, existing libVLC EQ, audio output/session paths, `RetroActivityView` and Android manifest. Is the signal tap possible? Compare Android 8-bit mono Visualizer (including `RECORD_AUDIO` and Android audio-session ownership), supported libVLC PCM callback route, and isolated WebGL/WebAudio Butterchurn proof. No dual playback engines merely to get animated bars.
2. **Independent EQF fixture.** Pin exact `packages/winamp-eqf` version; study file parser/writer on disposable examples, then compare with libVLC filter bands. No EQ parity claim until frequency mappings and audible response are verified.
3. **UI Forge asset preservation.** Research Bamp layered-state method (no source copying without licence) and Webamp skin layout; do not reproduce protected third-party skins or overwrite current visual master. Test with wholly original GPOS art in a separately approved future design slice.
4. **Reusable metadata and QA.** Study Skin Museum archive-hash, duplicate-identification and screenshot-update concepts, using only own test specimens; do not ingest third-party copyrighted skins or missing database contents.
5. **Optional desktop visualizer.** If future Grandpa platform has supported WebGL2, compare standalone Butterchurn renderer to native waveform mode; measure CPU/memory/frame-rate and handle missing audio, pause, background and disposal.

## Source index
- `https://github.com/captbaritone/webamp` — Webamp monorepo, docs and MIT code declaration, original branding/assets exception.
- `https://docs.webamp.org/docs/packages/` — `ani-cursor`, `winamp-eqf`, `eel-wasm`, `butterchurn` and preset references.
- `https://github.com/jberg/butterchurn` — standalone WebGL2 visualizer, MIT repo, `connectAudio(audioNode)` WebAudio contract.
- `https://github.com/jberg/butterchurn-presets` — repository licence; verify particular authors/textures and intended distribution.
- `https://github.com/captbaritone/webamp/tree/master/packages/winamp-eqf` — current EQF parser in monorepo; old `captbaritone/winamp-eqf` repository archived.
- `https://github.com/captbaritone/webamp/blob/master/packages/skin-database/docs/database.md` — archival metadata design (underlying SQLite DB not in repo).
- `https://github.com/dp-mason/bamp` — layer-oriented skin conversion, repository licence not verified.
- `https://developer.android.com/reference/android/media/audiofx/Visualizer` — low-fidelity mono FFT and waveform, permission/session.
- `https://docs.webamp.org/docs/api/custom-media-impl/` — unstable alternative playback interface.

## Marusya / continuity checkpoint
**KEEP:** Existing November 1 original salvage docket unchanged, Owner GPOS Media Player name, code-16 provenance, all protected sources, RGC design freeze.  
**NEW:** 18-lead cross-GPOS intake catalogue (13 original + 5 satellite leads), portable JSON + CSV and SHA256 receipt.  
**SUPERSEDED:** Old standalone `winamp-eqf` repository as current code home; use monorepo, without changing historical citations.  
**HOLD:** Actual source/commit pins, rights clearance for third-party presets/art, native libVLC tap, original-source dependency closure, Gear Shop promotion.  
**NEXT SINGLE ACTION:** When an authorized source reader becomes available, recover and pin the *current original GPOS Media Player* `PlaybackController`, audio-session/visualizer path and manifest, reconcile October 22 variants, then appraise C03; leave installed app untouched.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: `source-to-usable-organ provenance matrix` supports future cross-project reuse without premature Gear Shop promotion; `one playback clock`, `skin layer source contract`, `EQF translation gate`, `licensed preset provenance` are possible repeatable methods. TOOL007 appraisal still required. **No official Bone IDs, XP or permanent perks created.**
