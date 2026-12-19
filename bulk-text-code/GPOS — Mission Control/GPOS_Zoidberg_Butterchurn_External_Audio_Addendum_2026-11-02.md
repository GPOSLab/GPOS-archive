# GPOS — Zoidberg read-only source addendum: Butterchurn external audio

Date: 2026-11-02 (America/Toronto)
Scope: Webamp / Butterchurn follow-up to GPOS-wide source-salvage intake dated 2026-11-01.
Status: GREEN source-level discovery; YELLOW integration feasibility; PURPLE protected changes/install/release HOLD.

## Verified source-level observation

1. `captbaritone/webamp`, `packages/webamp/js/components/MilkdropWindow/Visualizer.tsx`: Webamp passes a browser `AnalyserNode` to `butterchurn.createVisualizer(...)` and invokes `_visualizer.connectAudio(analyser)`; then runs `visualizer.render()` via `requestAnimationFrame` while playing. Code also sets `onlyUseWASM: true` to avoid eval of older preset expressions. Read-only GitHub blob SHA `aefb50d6df9b73cf59c493b13bc6a42e1d07284c`. https://github.com/captbaritone/webamp/blob/master/packages/webamp/js/components/MilkdropWindow/Visualizer.tsx
2. `jberg/butterchurn`, `src/audio/audioProcessor.js`: `updateAudio(timeByteArray, timeByteArrayL, timeByteArrayR)` ingests externally supplied arrays and computes analysis; `sampleAudio()` reads browser analyzers. GitHub blob SHA `b24dc6c483fcb79115714bd66d2ae5f50963b118`. https://github.com/jberg/butterchurn/blob/master/src/audio/audioProcessor.js
3. `jberg/butterchurn`, `src/rendering/renderer.js`: `render({ audioLevels, elapsedTime } = {})` calls `this.audio.updateAudio(...)` when `audioLevels` supplied; otherwise calls `this.audio.sampleAudio()`. GitHub blob SHA from fetched response not recorded. https://github.com/jberg/butterchurn/blob/master/src/rendering/renderer.js
4. `jberg/butterchurn`, `src/visualizer.js`: `render(opts)` forwards the options to `this.renderer.render(opts)`. GitHub blob SHA `644029e24143c4d37798c5749133ed12d72f4e1e`. https://github.com/jberg/butterchurn/blob/master/src/visualizer.js
5. `jberg/butterchurn`, `test/visual/test-wasm.html`: test constructs `createVisualizer(null, canvas, { width, height, deterministic:true, seed })` and calls `visualizer.render({elapsedTime,audioLevels:{timeByteArray,timeByteArrayL,timeByteArrayR}})` with externally supplied recorded arrays. GitHub blob SHA `43c92f14dd4bc56dea93e391048164f91210f414`. https://github.com/jberg/butterchurn/blob/master/test/visual/test-wasm.html

## Engineering implication

The codebase has an externally supplied waveform/sample-data path through a rendering option. This is a stronger integration lead than `connectAudio()` alone, and it can potentially allow a native audio engine to drive Butterchurn without using the browser to play audio. Not yet shown: a stable public API contract for native integrations, sample rate/channel layout correctness, data acquisition from the exact GPOS libVLC version, performance on Android 9 Galaxy S8, lifecycle/cleanup, licensed preset portability, or any device/aural/visual QA. In particular Android Visualizer's usual mono capture does not certify true L/R samples: do not fabricate stereo.

## Next qualified experiment — read-only planning only

1. Pin exact source revision and licence/notice requirements.
2. Reconcile complete current original GPOS Media Player source and the libVLC audio tap/socket separately from protected original.
3. With a discrete Owner-approved isolated lab experiment, feed a synthetic known test sequence into `visualizer.render({audioLevels, elapsedTime})`, check that valid frames change predictably and pause/silence are honest.
4. Only then evaluate direct PCM -> byte-array adapter and real Android device capabilities. Do not duplicate playback engine or alter installed app by default.

## Mission control closeout

Reanimator/Zoidberg read-only source method applied; Gertruda and Ray provenance; Jerry catches public-interface vs internal/test-interface drift; Marusya records source pointer and HOLD; Bone Watch candidate only. No independent Fairy worker executed. No new APK, code modification, install, Bone or XP. Previous 2026-11-01 dossier is not superseded.
