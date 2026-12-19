# GPOS — Mario / Luigi: Media Player Audio Socket Archaeology
**Date:** 2026-11-02 · **Scope:** read-only historical-source and public-source analysis; no build, device action, new relay or install.

## Critical new finding
Historical GPOS code **already contains a real AudioTrack-session → Android Visualizer → FFT → 28-band spectrum pipeline.** Earlier v0.5 synthetic activity-meter findings were an older revision, not an exhaustive description of the later code.

### Source-backed historical connection map
`PlaybackController.java` (latest recorded successful WRITE 2026-10-02 17:25:12 UTC):
1. `AudioManager.generateAudioSessionId()` produces the intended Android session ID.
2. libVLC receives `--audiotrack-session-id=<id>` before `new LibVLC(...)`.
3. `player.setAudioOutput("android_audiotrack")` returns a result stored as `audioTrackOutputOk`.
4. `getAudioSessionId()` exposes the intended session to the UI.
5. EQ remains with libVLC (`MediaPlayer.Equalizer`), so don't add a second EQ engine by default.

`MainActivity.java` (latest successful WRITE 2026-10-02 19:19:28 UTC):
- Checks or requests `RECORD_AUDIO` before calling `activityView.attachAudioSession(playback.getAudioSessionId())`.
- On failed attach, shows `Real analyzer unavailable on this audio session.`; if denied, shows `Analyzer permission denied — fake animation stays disabled.`
- These messages are historical source code, not a confirmed current-device observation.

`RetroActivityView.java` (latest successful WRITE 2026-09-29 20:33:48 UTC):
- Calls `SpectrumEngine.get().attach(sessionId)`, `setRunning(value)` and `copyLevels(levels, peaks)`.
- Schedules redraw approximately every 50ms while playing; does not need a separate visualization system.

`SpectrumEngine.java` (latest successful WRITE 2026-09-29 20:33:48 UTC):
- Implements `android.media.audiofx.Visualizer.OnDataCaptureListener`.
- Creates `new Visualizer(nonzeroSessionId)` and requests waveform + FFT callbacks.
- Processes captured waveform into RMS/transients, 28 frequency-level estimates, smooths attack/decay and computes peak hold/fall.
- Renders an Android bitmap version for a widget and supplies levels to `RetroActivityView`.
- Uses at most 1,024 samples per capture and `Visualizer.getMaxCaptureRate()` capped at 16,000 milliHertz for callback rate, subject to platform support.
- Analyzer data is low-quality/mono visualization data; **not** independent stereo left/right PCM.

### Provenance and byte-truth
Read-only source data was inspected from existing historical `public.grandma_commands` in `GPOS Grandma Relay` on 2026-11-02. No `GPOS_WRITE` or `GPOS_READ` commands were submitted to a device; only SQL `SELECT` on stored receipts.

| File | Latest WRITE source SHA-256 | Latest READ vs WRITE |
|---|---|---|
| PlaybackController.java | `22e858dbe26817736cc24052c910b772324faeb29394391bbb0f6fcbcf4b12fa` | READ at 17:24:51 UTC preceded latest WRITE at 17:25:12 UTC; not a post-write validation; bytes differ |
| SpectrumEngine.java | `5ff693eef3ed96a408b7ad075cb1e8255ac2b9e9c0db211d1e494e08f88d9abc` | READ at 20:44:23 UTC after WRITE at 20:33:48 UTC; source lines match except trailing newline; SHA read `c011e93b108cd106850dd99ff5a196e504bd1228c0e5b408f607fc0ef15f69db` |
| RetroActivityView.java | `ce33a413b851663b706677fba9bdf84364712fca37f83500c3c5717bce3f4348` | READ at 20:31:00 UTC preceded latest WRITE at 20:33:48 UTC; not post-write validation; bytes differ |

**Important:** These are historical source revisions. Exact currently installed APK, current source tree, libVLC binary and signer on Grandma have not been read in this mission. The Oct 22 recovery report noted further source variants and unrecovered dependencies. This is *mechanism inspection*, not end-to-end device proof.

## Public-source link to Butterchurn
- `jberg/butterchurn/src/audio/audioProcessor.js`: `updateAudio(timeByteArray,timeByteArrayL,timeByteArrayR)` (also `sampleAudio()` for browser-sourced audio).
- `jberg/butterchurn/src/rendering/renderer.js`: `render({audioLevels,elapsedTime}={})` consumes supplied arrays if present, otherwise samples browser audio.
- `jberg/butterchurn/test/visual/test-wasm.html`: deterministic test creates a visualizer with a null AudioContext and supplies recorded waveforms via `render(...)`.
- This is a source-level external-data route, **not** verified as a stable API in every version or compatible with native Android playback.
- Butterfly caution: three supplied arrays are mono, L and R; Android Visualizer normally exposes MONO low-resolution output. Do not label duplicated mono samples as real stereo channels.

## Decision matrix — one player, two candidate visualization paths
| Path | Benefit | Key HOLD |
|---|---|---|
| **A. Existing `SpectrumEngine`** | Native UI path, existing 28-band meter and widget support, no second media decoder | Actual Android session capture, permission, source tree/current APK proof and runtime performance |
| **B. Butterchurn advanced effects** | Rich WebGL2 / MilkDrop effects, presets, external audio-frame input demonstrated in upstream tests | Need correctly timed arrays and sample format, safe renderer lifecycle, WebGL2 on target, CPU/memory/battery proof, legal preset review |

**Proposed order:** First qualify A as built. If positive, use it to establish the honest baseline for waveform/spectrum. Experiment with B only as a separate no-install browser/lab specimen. Do not force Android's 28 processed level floats into Butterchurn's raw sample arrays or fabricate stereo channels.

### Minimal acceptance experiment (planning only; NOT RUN)
1. Recover/read current source/APK identity and dependency hashes. Protect original and signer.
2. On a disposable qualified device/test harness only, check permission granted, denied and revoked. Capture status and analyzer READY/result when playback is actually running.
3. Compare stillness in STOP/PAUSE, actual response to silence + 100 Hz / 1 kHz tones, bars/peaks response and session restart after track change. Record phone evidence.
4. Independently test WebGL2/Butterchurn with *known offline test arrays* and record frame changes, elapsedTime handling, idle CPU/memory and failure/cleanup behaviour. No claim of libVLC integration from that isolated proof.
5. Only after qualified outputs, have Jenny/Mario specify the smallest actual adapter; Hibbert only then receives surgical authority if Owner approves.

**GPOS opinion:** 🟢 Existing FFT/audio-session pipeline found in historical source; 🟡 real device state unknown; 🟣 production mutation HOLD.
**DM opinion:** 🟢 Agree; testing the existing 28-band analyzer first is the lowest-risk route. 🟠 Historical write/read byte divergence must remain provenance-visible even when the SpectrumEngine difference is only a final newline.
**Marusya:** Next actual technical checkpoint is approved current-source/apk/signer read-only identification and then isolated analyzer runtime test.
