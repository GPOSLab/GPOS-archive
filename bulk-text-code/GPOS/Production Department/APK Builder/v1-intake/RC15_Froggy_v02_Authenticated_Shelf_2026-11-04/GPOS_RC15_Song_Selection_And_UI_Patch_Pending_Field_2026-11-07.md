# GPOS / Froggy RC15 — song selection / extra play marker — November 7, 2026

Current home: /GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/
Class: additive current work card note; source-only simulated patch pending real Grandma receipt. No new factory, cloud work, deployment, install or bake.

## Owner's exact instructions
Tonight: remove Play button/icon by song display without damaging normal playback controls, and permit multiple songs to be selected in one + SONG action. Next session: bake Froggy on Grandma with existing Termux/Lil Baker and signing identity, then improve existing Key Generator as a SEPARATE job. No background action or unattended delivery promised.

## Current verified Grandma state (Owner screenshots)
- Five original v0.1 archives SHA match original; clean isolated local FROGGY_V02_CLEAN workspace created, `LOCAL_WORKSPACE_CREATED=PASS`.
- `FROGGY_EQ_LOCAL_PATCH=PASS`, local Equalizer source/UI change applied.
- `FROGGY_V02_SETTINGS_UI=PASS; UPDATE_LOGIC=NOT_YET_ADDED`, local Settings UI and versionCode=2 metadata patched, updater Java implementation still NOT added to device.
- No native v0.2 APK, no app install, no release receipt. Original five source copies remain unmodified in observed commands.

## Source inspection / next approved local patch
Recovered exact v0.1 ZIP used by live v8 `gpos-s8-cdu-test-bake-v1` (SHA f03beeb0ae1b5b66bcfbd71753bf5ca66df12e27f54e3e9c1eebe64af9e91505) and inspected its source:
- QueueAdapter.java's playing row has `String prefix = current ? "▶ " : "  ";`; this is a visual marker, not a standalone button. Remove only this prefix, retaining current-track highlight and real transport Play/Pause.
- MainActivity.java `open.setText("+ SONG")` normal click `pickFiles()` omitted EXTRA_ALLOW_MULTIPLE, while long press `pickManyFiles()` included it. Add `intent.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, true);` to `pickFiles()` so normal tap and ADD_SONG widget both allow multiple songs; rename + SONG label to + SONGS. Existing ClipData handling in onActivityResult already loops through selected URIs, dedupes, persists grants, and updates queue.
- Preserve originals and already-applied local EQ/Settings patch. Before changing source, create-only backups under FROGGY_V02_CLEAN/.GPOS_PRE_SONG_TWEAKS (outside CDUMediaPlayerTEST). Fail on mismatch or existing backup. Do not remove original `R.id.play_button` transport button.
- If Owner actually means OS picker audio preview Play icon rather than the app's song-row ▶ marker, this patch will not remove the Android system UI; need specific field visual to identify correctly.

## Test / receipt
Exact 27-line Python no-download paste in companion `phone_song_tweaks_v1.py`. Executed against a disposable copied exact v0.1 source tree: printed `SONG_TWEAKS=PASS; MULTI_PICK=YES; SONG_ARROW=REMOVED; MAIN_PLAY=KEPT`. Separate seven local checks PASS (modified+preserved paths, backup outside source, main Play reference intact). Tests are source-only; REAL Grandma command not yet observed. Do not claim applied on device before screenshot.

## Hold and next
- Await Grandma screenshot after the patch; don't rerun blindly if backup exists or patch already applied.
- Finish updater implementation on device (three classes and MainActivity wiring), reconcile v0.2 native bake's v0.1 source-admission/source manifest and original signing path; do not assume script can compile modified source without versioned admissions.
- Real bake, artifact signer/sha, installation and audio/user flow must receive separate genuine receipts; installation Owner gate.
- Key Generator improvements separate after Froggy bake; don't change KeyGen prematurely or invent GO/requirements.

## Crew/routing
Jerry: small paste, exact target, no additional cloud/download route; repair old failure of confusing song row marker with transport Play. Marge/Jenny: minimal UI/source edit only. Mayya: distinguish local tests and phone run. Marusya: preserve in RC15 current home. Dobby/Gertruda/Bone Smuggler: candidate reuse/learning only, no new Bone or XP.

## 🦴 BONE WATCH / MINING FINDINGS
Previously hidden long-press multi-file selection can be made the normal song-picker action by a one-line Intent change while reusing existing ClipData batch intake; visual Play marker is not a playback control. Candidate for dedupe/appraisal; no Bone/XP awarded.
