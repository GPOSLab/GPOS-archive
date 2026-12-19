# GPOS — CDU Android FirstBun source recovery checkpoint

**Date:** 2026-11-04 America/Toronto
**Scope:** Read-only evidence recovery and local source-only QA. Existing GPOS CDU Media Player / Mission Control; no independent factory, no device writes, cloud deployment, signing, installation, CI, protected-file changes or new authority.

## My English
A real *candidate original FirstBun Android source archive* remains embedded inside the EXISTING deployed GPOS Grandma Relay Supabase Edge Function `gpos-s8-media-source-v1`, version 4, rather than being lost. Its ZIP central directory lists 56 entries. This is source recovery, **not** a native compile or a working CDU APK. The original installed code16 Media Player and separate FirstBun TEST are not interchangeable.

## Source review — actually performed
- Read-only `get_edge_function` of existing `GPOS Grandma Relay` project's `gpos-s8-media-source-v1` (version 4), **no endpoint call, activation, deployment, downloading to phone, or changing credentials**.
- Inspected the function's embedded `ARCHIVE_B64` as ZIP central-directory metadata using a local parser in the tool isolate. The ZIP contains **56 entries** including `candidate/player/AndroidManifest.xml`, `candidate/build_first_bun.py`, `candidate/player/res/layout/activity_main.xml`, `candidate/player/src/com/gpos/mediaplayer/MainActivity.java`, `QueueAdapter.java`, `RetroActivityView.java`, `PlaybackController.java`, and other source/asset files.
- The archive does **not** include a `.aar` libVLC library. Actual contents and hashes of each uncompressed member, compatibility with current QA02 patch, and ability to compile are **NOT independently verified in this check**. ZIP central-directory listing is not a full integrity/fitness test.
- Existing original RC03 skin source archive recovered from Library `/GPOS/Production Department/Field Tests/CDU_MEDIA_PLAYER_ANDROID_BAKERY_RC03_SOURCE_TEST_2026-11-03.zip`, actual size 28,916 bytes, SHA-256 `39ae6657268f072e93109dc0cab0efee30d93b758285903d8253bd1c88383dcb`, 29 entries, ZIP CRC check pass.
- Reran `python3 -m unittest -q test_skin`: **25/25 PASS** on synthetic fixtures; `python3 qualify_rc03.py`: **58/58 PASS**, expressly source-only.
- Current isolated tool environment: `java` and `javac` present; Gradle, `aapt`, `aapt2`, `d8`, `apksigner`, `zipalign`, `sdkmanager`, Android SDK and libVLC AAR **not accessible**. No native CDU APK compiled or installed.
- Existing `GPOS_CDU_ANDROID_QA02_13_JURY_AND_DEPLOY_GATE_2026-11-03.md`: 10 virtual-source PASS, 3 HOLD, no real Android runtime. Existing FirstBun test identity `com.gpos.mediaplayer.firstbun` versionCode 1; historical original `com.gpos.mediaplayer` versionCode 16. Original signer continuity remains unknown.

## GPOS one-team consequence
- **Ray/Gertruda**: recovered concrete source archive location; must verify ZIP members against protected original source and recorded hashes before use.
- **Jenny/Dr Hibbert**: adapt approved QA02/RC03 presentation patch only to a qualified disposable FirstBun source copy; reject source drift.
- **Mario/UFO + Lil Baker**: qualify real libVLC AAR and Android SDK/native build host; use existing build route rather than design another Android factory.
- **Donkey/Mayya/Farnsworth**: actual AAPT/Javac/D8/signing and playback tests still HOLD; do not infer runtime from fixture passes.
- **Barrymore/Jerry**: monitor whether handoff advances to native compilation and avoid owner phone ZIP/download loops.
- **Marusya**: preserve QA02, original code16 app, source provenance and exact next gate. **Spike**: release/installation/signing remains PURPLE HOLD.
- **Dobby/Gertruda/Bone Smuggler**: candidate lesson: read-only existing service source may contain missing last-known project archive, but name/version/availability are separate from checked bytes and reproducible release; dedupe only, no Bone or XP.

## Exact next qualified action
Retrieve the already-deployed FirstBun archive into an **isolated verification workspace** with independent expected SHA evidence; inspect ZIP CRC, protected baseline and `build_first_bun.py` input contracts. Locate existing proven libVLC 3.7.6 AAR and SDK availability; **then** attempt ONE authorized debug compilation using the established Lil Baker/Grandma route, preserving original player and signer. If unavailable, HOLD with exact missing ingredient, not another design or source-fixture retest. No Owner tapping needed until a specific, safe and necessary field action is demonstrably ready.

**Status:** 🟢 recovery candidate located and RC03 fixture reverified; 🟠 real build environment missing; 🟣 installation/release/signing HOLD. No independent AI/Fairy workers were launched.
