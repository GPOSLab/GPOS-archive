# GPOS — Marge / Jenny / UI Forge: Winamp Skin Salvage Design Review
**Date:** 2026-11-02 · **Classification:** read-only design analysis; proposed modifications NOT Owner-approved · **Product:** GPOS Media Player (not RGC)

## My English / design decision
The uploaded Internet Archive Winamp skin is a *parts drawing*, not our new artwork. It demonstrates how a compact player can be built from one or more sprite sheets, colour configuration, and reusable control states. For our existing GPOS Media Player, **study the machinery and keep the GPOS AERO DECK identity**. Do not paste the original Winamp skin images, copy iconic layouts wholesale, rename our product RGC, or regenerate protected artwork.

## Physical specimen: direct local inspection
- Source file: `Internet_Archive_Winamp_Skin.wsz` (Owner-uploaded)
- SHA-256: `d58339cef2b8aac8ca7945ec4aea0f2fec222a49c601352dfcb87f557d22e3bf`
- ZIP integrity: PASS; 20 entries; 17 `.bmp`, 3 `.txt`; no code executed
- Credits in included `readme.txt`: LuigiHann (skin designer); mentions Internet Archive and Jordan Eldredge. **No redistributable art licence established.**
- `MAIN.bmp` 275×116: main deck/control appearance. `EQMAIN.bmp` 275×294 and `EQ_EX.bmp` 275×56: EQ control atlases. `PLEDIT.bmp` 280×186: playlist atlas; `PLEDIT.txt`: colours and typography. `TITLEBAR.bmp` 344×87: titlebar/compact-window states. `VOLUME.bmp` 68×421 and `BALANCE.bmp` 47×433: slider states/strips. `CBUTTONS.bmp`, `PLAYPAUS.bmp`, `SHUFREP.bmp`, `POSBAR.bmp`: transport/selection states. `VISCOLOR.txt`: 24-colour analyzer ramp. `VIDEO.bmp` is *graphics*, not player code.

### The genuinely reusable design mechanics
1. **Separate design tokens from bitmaps.** `PLEDIT.txt` specifies playlist font and the normal/current/selected state colours; `VISCOLOR.txt` maps 24 indexed colours to visualizer functions. Future GPOS themes can use our own token values and our own original assets.
2. **Stateful controls.** A button, slider, toggle or indicator can have explicit normal/pressed/active/disabled artwork rather than an arbitrary generic icon with unclear state.
3. **Sprite manifest.** An atlas coordinate table can identify named elements and exact crop bounds without hand-cropping each asset. This is a *source-parsing technique* for possible UI Forge use, not an instruction to clone the historical bitmaps.
4. **Different density strategy by platform.** Classic Winamp's original small geometry is suited to desktop, **not** a touchscreen at identical pixel size. Use a 48dp minimum touch target as a proposed Android ergonomics gate, while retaining a compact visual footprint where feasible.
5. **Music state truth.** EQ bypass must clearly look inactive; spectrum must show measured input only. If capture permission fails, display `ANALYZER UNAVAILABLE`, not a fake musical spectrum.
6. **Only one visualizer area.** Prefer to upgrade the existing `RetroActivityView`/`SpectrumEngine` slot instead of mounting a second player or duplicate meter.

### Exact palette evidence in the uploaded skin (for reference, not a GPOS palette instruction)
- `PLEDIT.txt`: `Font=Arial`, `Normal=#7f7f7f`, `Current=#dadada`, `NormalBG=#0c0c0c`, `SelectedBG=#3e1717`, `mbFG=#e2e2e2`, `mbBG=#767676`.
- `VISCOLOR.txt`: 24 index-position RGB triplets. Index 0 is background; 1 dots; 2–17 spectrum colours; 18–22 oscilloscope colours; 23 peak dot. Original source is a mainly grayscale ramp.
- Our existing Player historical appearance includes `GPOS//PLAYER`, `AERO DECK · V1.0`, a green digital display and playlist. The latest Owner naming record (Oct 30) calls it **GPOS Media Player**. These are the preserved references, not an approval to change the current title or icon.

## UI Forge / Marge proposal: safe target composition
**Proposed layout hierarchy (not an approved mockup):**
- **Top status:** product identity and current track name; `PLAYING/PAUSED/STOPPED` and real analyzer-connection state separately.
- **Primary deck:** large, usable transport controls; seek/progress and volume; accessible 48dp hit zones even when visual buttons appear compact.
- **Audio view:** existing spectrum space, with later waveform / spectrum switch only after actual data is available. Full-screen effects are optional advanced mode, not default.
- **Secondary drawer:** equalizer and presets; clear EQ ON/BYPASS, preamp + actual libVLC band count/frequencies; don't claim Winamp `.eqf` is automatically equivalent.
- **Track drawer:** preserve current local playlist, loading, shuffle/repeat and scrolling; separate radio/video/search as future modules with independent proof and media rights checks.

**Proposed design acceptance:**
- Original AERO DECK fingerprint and GPOS identity preserved (Owner final cut required).
- Normal, pressed, disabled, playing, paused, bypass and error states are distinct.
- No micro-clickable Winamp-sized desktop controls in Android touch targets.
- Safe screen inset, portrait and landscape layout checks, scrollability and legible text.
- No copied bitmap, trademark, sample audio, artist asset or third-party skin reused in shipped output without rights.
- No RGC visual or mechanical doctrine imported as if GPOS Media Player were RGC.
- Native UI Forge M7.1 geometry checks and Blue Dragon asset production are **not claimed executed** in this study.

## Webamp format reference, read-only
- https://github.com/captbaritone/webamp/blob/master/packages/webamp/docs/architecture.md
- https://github.com/captbaritone/webamp/blob/master/packages/webamp/js/skinSprites.ts
- https://github.com/captbaritone/webamp/blob/master/packages/webamp/js/skinParserUtils.ts
- Webamp's code is MIT licensed (repository `LICENSE.txt`), but Winamp name/interface, third-party skin art and samples have separate rights. Do not conflate.

**GPOS opinion:** 🟢 Salvage skin format/geometry concepts; 🟡 visual redesign not qualified; 🟣 original protected.
**DM opinion:** 🟢 Agree; original identity plus modern touch ergonomics gives a safer product than literal retro pixel cloning.
**Marusya delta:** This is a proposed design brief, not an approved new baseline, native UI Forge output or installed change.
