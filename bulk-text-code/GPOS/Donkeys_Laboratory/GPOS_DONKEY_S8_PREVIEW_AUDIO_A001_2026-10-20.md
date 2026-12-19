# GPOS Donkey Laboratory — S8 Preview-First Audio Evidence

**Date:** 2026-10-20 (Owner local)
**Lane:** Preview-first / ChatGPT Android 9 compatibility, bounded exploratory test (existing Donkey Lab, not production promotion)
**Device:** Samsung Galaxy S8, Android 9, installed ChatGPT app (Owner-reported)
**Specimen:** `GPOS_Preview_Desk_Chime_Mini.mp3` (original short chime)
**Scope:** In-chat playback of MP3 as HTML audio with an embedded `data:audio/mpeg;base64` source in an interactive preview; no download required to attempt.

## Owner-observed result

- **S8-A001: BLOCKED (RED).** Owner explicitly reported `blocked` after trying to play the embedded original MP3 in ChatGPT.
- This is a **failure of the tested playback route**, not proof of inability to play audio on Android 9, the phone speakers, or the ChatGPT product generally.
- Do not claim any sound was audible. Specific player error message was not supplied.

## Artifact inspection in isolated workspace

- MP3 bytes present in local working environment: 3,140 bytes.
- `ffprobe` recognizes MP3 (`format_name=mp3`); reports duration **3.096 s**.
- `file` identifies MPEG ADTS Layer III v2, 8 kbps / 16 kHz mono, ID3 v2.4.
- SHA-256: `7e5795ea10826333f3ef9e960cc887b426edfc4187d4c99798021b03fbac8d8d`.
- Recognition and local decoding do not prove inline data-URL permissions or in-app playback on Android 9.

## Related Owner-observed evidence (do not conflate)

- **S8-D001:** PNG preview opens inside ChatGPT (PASS); tapping HTML **download** returns ChatGPT 'An error has occurred. Please try again later.' (ERROR); downloaded-file opening has not been tested.
- **S8-D002:** Live HTML rendition in-chat was shown; no Owner PASS result recorded in this conversation.
- Earlier interactive buttons, selectors, animations, and economy worked in other S8 tests; these do not certify audio playback.

## Technical hypotheses (NOT root-cause findings)

1. ChatGPT's embedded-rendering surface may block `data:` audio or media playback.
2. The embedded HTML context may not grant the required autoplay/user-gesture/media permissions.
3. This particular MPEG-2/16 kHz/8 kbps encoding may be unsupported in the embedded media element.
4. Audio may fail to load/initialize for another reason. No precise error was reported.

## Preview-first product disposition

- Preserve rule: **PREVIEW FIRST → MATERIALIZE LATE → DOWNLOAD LAST**.
- **Blocked means blocked.** Offer truthful media metadata and real waveform image, with a labeled audio-not-available state rather than decorative 'playing' controls.
- Next isolated experiment: user-initiated synthesized tone via Web Audio (does NOT claim to play the original file). If that works, separate audio-output permission from MP3/data-URL handling. If blocked, stop chat-audio trials pending further capability evidence.
- No Google Drive, no new service/connection/install, no production gate or Core modification, no automatic XP/Bone promotion.
- Existing Research/Product/Marketing/Art/Production and Donkey Lab roles provide review; owner retains approval authority.
