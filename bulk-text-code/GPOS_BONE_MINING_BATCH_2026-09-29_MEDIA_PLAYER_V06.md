# GPOS BONE MINING BATCH — MEDIA PLAYER v0.6 — 2026-09-29

Status: CANDIDATE COLLECTION / STORE FIRST / FILTER LATER / NOT PROMOTED
Project: GPOS Media Player
Build: v0.6-truth-wave (versionCode 7)

## Candidate 1 — EQ BYPASS TRUTH STATE
Source: GPOS Media Player EqualizerPanelController v0.6.
Finding: an equalizer can preserve a stored curve while bypassed, but the UI must visibly distinguish stored settings from active signal processing. v0.6 dims and disables preamp, bands, preset and flat controls while EQ is OFF, and restores them when EQ is ON.
Possible reuse: future audio tools, desktop player, DSP/settings panels, any control surface where stored configuration exists while processing is bypassed.
Maturity: candidate only. Runtime visual and audible proof still required.

## Candidate 2 — SMOOTH RETRO ACTIVITY TRACE
Source: GPOS Media Player RetroActivityView v0.6.
Finding: a compact oscilloscope-style Path trace can provide a low-cost retro 'machine alive' display without consuming playlist space. It is driven by playback state and synthetic phase motion; it is NOT a measured PCM waveform or FFT spectrum.
Possible reuse: future GPOS audio/player UI, diagnostics/status displays, decorative activity indicators where truth labeling is explicit.
Maturity: candidate only. Runtime visual proof still required. Do not promote or call it an audio analyzer.

## Reanimator / Bone Smuggler boundary
- Reuses the existing v0.5 visualizer slot and EQ controller rather than creating a second subsystem.
- No playback-core rewrite.
- No claim of real audio-reactive analysis.
- Later Cellar pass decides MERGE / TEST / PARK / SHRED / PROMOTE.
