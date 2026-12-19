# GPOS Media Player — Track/Audio Synchronization Fix

**Date:** 2026-10-02  
**Observed defect:** audio remained on the previous track while the title/current playlist highlight had already advanced.

## Root cause confirmed in live source

`MainActivity.playIndex()` and `MediaControlService.playIndex()` committed the new title/index/status immediately after calling `playback.play()`. They did not wait for libVLC to confirm that the newly loaded media had actually entered the `Playing` state.

## Repair

The patch makes the playback engine authoritative:

- Each media load gets a generation number.
- `MediaPlayer.Event.Playing` confirms the currently loaded generation.
- UI, playlist current-row highlight, widget metadata, and notification metadata keep the previous confirmed track while the next track is `LOADING`.
- The new track becomes current only when the matching generation receives the libVLC `Playing` event.
- Stop/clear/test transitions invalidate pending state.
- MainActivity no longer advances the queue 350 ms before the audio engine stops; end transition now also requires `!playback.isPlaying()`.
- No timer-delay workaround is used.

## Safety

The included Python patcher:
- checks exact live-source anchors before writing;
- aborts if source has drifted;
- creates `.before` backups;
- writes atomically;
- performs no network, shell, installer, or remote-control operations.

## Target project

`~/GPOS/Projects/GPOSMediaPlayer`

Run from the project root or pass the project root as the first argument.

After application, the project still requires its normal GPOS APK Builder compile/sign verification and an Owner auditory transition test before the defect can be marked runtime GREEN.
