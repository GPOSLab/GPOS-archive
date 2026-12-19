# GPOS / RC15 Froggy v0.2 — Owner UI change and overnight checkpoint

**Date:** 2026-11-07 (America/Toronto), ~02:41 local.  
**Receiving CURRENT home:** `/GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`.

## Owner instruction
Owner is going to sleep and explicitly instructs: **remove the extra Play button in the song display / where the song is**. Interpret narrowly as the extra button located by song/track information, **not** the main transport Play/Pause control. Exact widget ID and layout are not yet verified from on-device UI; locate in the retained CDU v0.1 source/layout first. Do not make assumptions about which widget to delete; do not remove the main play functionality. Owner instruction authorizes this UI change, not an app installation or original-file modification.

## Actual Grandma field status
- Five retained `CDU_SOURCE_*` v0.1 manifest files reported `android:versionCode="1"`.
- Five `MainActivity.java` hashes matched the approved v0.1 file.
- Five retained `source.zip` hashes matched `f03beeb0ae1b5b66bcfbd71753bf5ca66df12e27f54e3e9c1eebe64af9e91505`.
- Owner actually created separate isolated local `/data/data/com.termux/files/home/GPOS/LilBaker/FROGGY_V02_CLEAN` from byte-verified v0.1 source. Termux receipt `LOCAL_WORKSPACE_CREATED=PASS`.
- Owner actually applied first EQ/UI patch in isolated workbench; receipt `FROGGY_EQ_LOCAL_PATCH=PASS` (screenshot 02:36). This confirms successful source edit, **not** native Android APK or audio behaviour.
- Settings button / manifest versionCode2 script was proposed but is **NOT** evidenced executed. Updater Java wiring pending. Do not claim `FROGGY_V02_SETTINGS_UI=PASS`.
- **NEW Owner-requested scope:** remove extra Play button in song/track display while retaining primary playback controls. Pending inspection and local edit; no action performed yet.

## Resume order; avoid burden on Owner
1. No more pastes tonight; do not ask user to run anything while sleeping.
2. Inspect authentic recovered project UI layout/source to identify the precise redundant song-area Play widget and code handler; make narrow change only in `FROGGY_V02_CLEAN` when execution possible, never originals.
3. Continue incomplete Settings button and offline APK update code; keep manifest package/signing continuity and separate version 2 metadata.
4. Bake locally using proven Grandma Termux/Lil Baker path with verifiable native compile/sign/stage receipt. No cloud-deploy retry, new factory or forced Owner `.sh/.zip/.py` downloads; cloud remains a separate blocked path and is not a necessary dependency for local execution.
5. Installation/release remains explicit Owner gate. No phantom APK or auto worker claimed.

## GPOS / DM opinions and specialist check
GPOS: 🟢 local baseline and EQ source edit verified; 🟡 song button removal and updater pending; 🟠 no real v0.2 APK. DM: agrees; do not confuse local editing with device runtime, do not remove main playback.
Jerry: preserve narrow UI meaning and prevent resuming prior already-passed EQ step, wrong route or extra Owner chore.
Marusya: additive checkpoint to CURRENT RC15, no supersession of protected v0.1.
Bone watch: existing candidate - UI scope addition captured before the next patch; dedupe with current production continuity, no invented Bone/XP.
