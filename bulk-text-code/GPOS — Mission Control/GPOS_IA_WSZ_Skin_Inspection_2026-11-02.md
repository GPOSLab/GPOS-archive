# GPOS — Internet Archive `.wsz` Skin Specimen: Source Inspection

**Date:** 2026-11-02  
**Specimen:** `Internet_Archive_Winamp_Skin.wsz` (Owner-uploaded; unchanged)  
**SHA-256:** `d58339cef2b8aac8ca7945ec4aea0f2fec222a49c601352dfcb87f557d22e3bf`  
**Size:** 128,993 bytes  
**ZIP CRC/integrity test:** PASS — all entries readable  
**Contents:** 20 entries; 17 BMP sprite sheets, 3 text configuration/attribution files; 1,018,797 total uncompressed bytes.  
**Threat inspection:** Only flat basenames, no nested paths or executable files. No skin code was executed.  
**Project original:** GPOS Media Player was NOT accessed or modified.

## Exact author/provenance evidence

The included `readme.txt` states **“Winamp skin by LuigiHann”**, identifies https://twitter.com/LuigiHann, and says the design was inspired by the Internet Archive website, photographs of its headquarters credited to Jordan Eldredge, and Webamp. The included files do **not** provide an explicit licence grant. Attribution is not permission to redistribute/adapt artwork. Track use rights separately.

## Extracted anatomy

- `MAIN.bmp` (275×116): main-player appearance and control face.
- `EQMAIN.bmp` (275×294), `EQ_EX.bmp` (275×56): equalizer sprite sheets and states; **not digital signal processing code**.
- `PLEDIT.bmp` (280×186) plus `PLEDIT.txt`: playlist panel graphics, font and selected/normal colour settings.
- `TITLEBAR.bmp` (344×87): multiple title-bar and compact-window states in one atlas.
- `CBUTTONS.bmp` (136×36), `PLAYPAUS.bmp` (42×9), `SHUFREP.bmp` (92×85): transport and toggle sprites.
- `VOLUME.bmp` (68×421), `BALANCE.bmp` (47×433), `POSBAR.bmp` (307×10): slider atlases and position-bar artwork.
- `VISCOLOR.txt`: **24 RGB triplets** for spectrum/oscilloscope and peak-dot colouring, not an audio-analysis algorithm.
- `TEXT.bmp`, `NUMS_EX.bmp`, `MONOSTER.bmp`: text/digit and playback-indicator sprite assets.
- `GEN.bmp`, `GENEX.bmp`, `VIDEO.bmp`: miscellaneous/video-related panel artwork (not working video playback).

## Concrete configuration evidence

`PLEDIT.txt` specifies `Font=Arial`, `Normal=#7f7f7f`, `Current=#dadada`, `NormalBG=#0c0c0c`, and `SelectedBG=#3e1717`.  
`VISCOLOR.txt` enumerates indices 0–23: background, spectrum gradients, oscilloscope colours, and analyzer peak dots.

## Reanimator disposition (candidate only)

| Target | Disposition | Rationale |
|---|---|---|
| Sprite atlas reading and geometry | SALVAGE / STUDY | Useful for original GPOS UI skin pipeline and UI Forge |
| Winamp skin configuration parsing | SALVAGE / STUDY | Reusable reader concept for .wsz structure, playlist palette, visualizer colours |
| Third-party artwork and icons | QUARANTINE | Rights not established; no direct merge into commercial or protected original |
| Working equalizer/visualizer/audio engine | NOT PRESENT | This specimen contains presentation assets and config only |
| Video player code | NOT PRESENT | `VIDEO.bmp` is graphics only |

## Specific next actions

1. Preserve this exact uploaded original and hash as the unmodified specimen.
2. If original GPOS UI Forge work is authorized, build an **independent format-reader proof** against an isolated copy; do not copy these assets into GPOS UI or claim a functional player.
3. Compare `.wsz` support/skin parsing with Webamp source, then catalogue only reusable parsing and sprite-mapping ideas.
4. Independently qualify the current GPOS Player `PlaybackController` and real audio tap; that remains the original reconnaissance checkpoint 5 of 5.
5. On a connected authorized host, file receipt to existing Reanimator intake/Organ Catalogue after checking current ownership/duplicate candidates.

**Crew-method truth:** Zoidberg/Reanimator intake + Gertruda provenance + Jerry UI terminology + Dobby source hygiene + Marusya checkpoint + Bone Smuggler candidate appraisal were applied as analysis methods. No independent Fairy worker, native GPOS tool, app build, phone test, or authoritative catalogue write is claimed.

**GPOS OPINION:** 🟢 GREEN intact file and useful format intelligence; 🟡 YELLOW reuse rights pending.  
**DM OPINION:** Agrees. Preserve as a learning specimen, prefer original GPOS artwork.  

### 🦴 BONE WATCH / MINING FINDINGS
Candidate finding: a `.wsz` is a ZIP-based *presentation contract*, allowing independent reuse of a parser and geometry/sprite pipeline without adopting the audio engine or copying skin art. Candidate only; no Bone or XP awarded.
