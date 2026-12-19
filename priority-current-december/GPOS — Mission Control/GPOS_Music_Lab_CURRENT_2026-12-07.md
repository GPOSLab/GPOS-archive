# GPOS Music Lab — continuation starter (2026-12-07)
Working name only; Owner has not sealed a new name. One existing GPOS ecosystem. New ChatGPT Project not created by this handoff.

## CURRENT
Owner liked Liquid DnB 001 and Happy Hardcore 005 melody/beat; requests stronger midrange, emotional movement and depth, and original wolf dialogue in selected gaps. Keep v005 unchanged as listening baseline, not a finished release. Owner reported listening in CDU Media Player; screenshot shows PLAYING/local libVLC at 00:21, total 02:44. No independent listening by DM.

## Existing code and dependencies
- DnB 002 uses GPOS_Liquid_DnB_174_demo.wav as its input, plus original formant vocals, guitar, drums and sweeps. The input WAV is included; original 001 synthesis script was not found in this session.
- Happy Hardcore 003/004/005 scripts contain beat, bass, lead, piano and pads; 004 includes optional temporary eSpeak voice workflow; 005 has no TTS, optional original dialogue WAV files. Dependencies: Python, NumPy, SciPy, FFmpeg (MP3 encoding); v004 also uses eSpeak for guide speech. No external music generator used by these inspected scripts. Not a fully independent dependency-free system.
- Scripts are original unchanged historical render scripts, not an import-safe instrument library. Running them can overwrite same-named audio outputs; work in a copy. No new render/test performed for this handoff.
- v005 melody: Am–F–C–G, 175 BPM, 120 bars, 44.1 kHz. v005 MP3 included. Previous 004 instrumental MP3 included for listening comparison.

## Voice slot map (v005, zero-based bar numbers)
- 8.23 s: voice_slots/bar_006.wav, maximum 0.89 s — Ой, щас спою!. Placeholder; no original clip supplied.
- 30.17 s: voice_slots/bar_022.wav, maximum 0.89 s — Щас спою!. Placeholder; no original clip supplied.
- 74.06 s: voice_slots/bar_054.wav, maximum 0.89 s — Короткая реплика. Placeholder; no original clip supplied.
- 85.03 s: voice_slots/bar_062.wav, maximum 0.89 s — Ой, щас спою!. Placeholder; no original clip supplied.
- 128.91 s: voice_slots/bar_094.wav, maximum 0.89 s — Щас спою!. Placeholder; no original clip supplied.
- 159.09 s: voice_slots/bar_116.wav, maximum 4.11 s — Ты заходи, если что. Placeholder; no original clip supplied.

The five short slots last about 0.89 seconds each and may be too short for natural speech. v005 deliberately rejects longer files; adjust future arrangement instead of cutting the original phrase. Original voice must be supplied from an authorized source. For public distribution separately address rights to film dialogue and images. Owner may choose new positions from listening; above cues are not final.

## Proposed next development (not built)
1. Owner marks dialogue positions by player timestamp and optionally supplies exact clips.
2. In a separate candidate, preserve beat and motif. Audition Warm Strings, Ambient Choir, Mid Bass, Atmospheric Pluck and counter-melody individually before mixing. Extract reusable instrument functions from existing scripts, with per-instrument demo and parameters. Avoid a full DAW build at this stage.
3. Test stereo and mono, frequency balance, headroom, dialogue clarity and musical taste. Do not claim improvement from meters alone.

## Album concept — СОЮЗМУЛЬТГРОХОТ / Детство глазами взрослого (working)
01 Праздника ПРИХОД — Industrial Hardcore; 02 Нет, не здорово! — Punk Neurofunk; 03 Неправильные пчёлы — Psytrance; 04 Средства у нас есть, у нас мозгов нет — Industrial Techno; 05 Спокойствие, дело житейское — Chaotic Breakbeat; 06 Заяц, ты меня слышишь?! — Hard DnB; 07 Режим доктора Ливси — Electro Punk; 08 Маловато будет! — progressive layering; 09 Щас спою — Happy Hardcore (supersedes initial Dark Bass idea), closing wolf farewell. All concepts except musical sketches remain unproduced. Artistic principle: serious music, absurd contrast, punchline at end. No image generation. Creative discussion in Russian, technical documentation in English where useful.

## Handoff
GPOS GREEN: existing code recovered, original untouched. DM agrees; YELLOW: timbre quality and reusable modularization unproven. Owner gate: choose new project/name and cues; no release. Bone candidates: reusable instruments, dialogue-slot map, midrange layering; no award or XP. This file is a portable handoff, not a canonical Library update or live integration.
