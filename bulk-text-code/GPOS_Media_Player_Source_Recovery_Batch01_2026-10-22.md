# GPOS — Original Personal Media Player Source Recovery, Donkey Batch 01
**Date:** October 22, 2026 (Toronto). **Scope:** authorized read-only archaeology of original `com.gpos.mediaplayer` code 16; small disposable local source specimen package. **NO changes** to retired Grandma, Grandpa, protected Dropbox backup, live GitHub, private keys, KeyGen, CI, APKs, or installed apps.

## STATUS — stage 2 of 5, source restoration IN PROGRESS
1. Historical identity and playback evidence: **PASS (historical receipts)**.
2. Source recovery and dependency closure: **IN PROGRESS**.
3. New Android APK build: **NOT STARTED**.
4. Disposable Android audio/device QA: **NOT STARTED**.
5. Signer/update continuity and Owner acceptance: **HOLD**.
Stage labels are positions in a proposed recovery roadmap, **not 40% product completion**.

## New forensic verification (actual live read-only SQL)
- Historical `public.grandma_commands` includes **161 GPOS_WRITE rows** for 65 distinct original project paths: **160** were `done` with exit code 0, **one failed** and is not promoted. These refer to the exact `Projects/GPOSMediaPlayer/` source root, not the commercial `GPOSMediaPlayerCommercialRC` branch.
- Latest successful write per each path: 65 distinct paths, **64 syntactically valid base64 strings**, **one invalid/truncated** (`res/drawable/ui_forge_player_ref.webp`, 19,999 base64 characters). This invalid image is a known HOLD.
- The 65 paths include **16 historical `.java` classes**, AndroidManifest v16, build-media-player.sh, build.gradle, settings.gradle, numerous drawable/layout/widget XML files, a frozen v1 record, and pre-sync-repair patch source. **65 write paths != complete 102-file source clone; these are different inventories.**
- Three code-16 classes (`MainActivity.java`, `MediaControlService.java`, `PlaybackController.java`) were inspected via hash/structural string checks; event/generation markers appear in the corresponding expected code. This is **static provenance and mechanism consistency only**, not playback test.
- The latest available completed `GPOS_READ` receipt covers **27 of the 65 written paths**. **18** readbacks occur after the latest recorded successful write: **4** match the bytes exactly, **14** differ. The unchanged pair includes `AndroidManifest.xml` and `MainActivity.java`; others differ, some by a newline, some materially. Causes may include subsequent outside-route edits or transport/format differences. **Do not blindly replay the last WRITE as a byte-accurate last-known-good tree.** Preserve READ and WRITE variants until reconciled.
- Build script's expected external dependencies are `deps/libvlc-all-3.7.6.aar`, `~/GPOS/Builder/APKBuilder/bin/gpos-apk-build.sh`, Termux AAPT2/Android SDK/Java, and native `libvlc.so`, `libvlcjni.so`, `libc++_shared.so` from the AAR. The AAR, original builder, old keystore and original APK **were not obtained**. No need to replace or expose protected signing material to recover source.
- Historical code-16 LKG APK SHA-256 `ccaeeadf06286032ac7eef326ad041b6e5e91cda744309ac0210e49594db3c2b`; original package `com.gpos.mediaplayer`; versionCode 16; October 4 archive protection recorded. **Current downloadable APK not recovered**.
- Historical September 30 verified Grandpa source-rollback includes an APK shelf, but predates October 2 code-16 repairs; this old snapshot is **not presumed to contain code-16 final**. October 13 Dropbox protected critical-core archive was **not downloaded or opened**.

## Materialized local evidence
`GPOS_Media_Player_5_Original_Source_Specimens_HASH_VERIFIED_2026-10-22.zip` holds **five** exact (hash-confirmed) original GPOS_WRITE payload files; source records span the original Android project only:
- `Projects/GPOSMediaPlayer/.gpos-apk.conf` — 61 bytes; SHA-256 `f21805843d0d418cafd4e75f9cafb26df5a7728080609437ced926bbe9fcb93c`.
- `Projects/GPOSMediaPlayer/build.gradle` — 410 bytes; SHA-256 `4c72b95ff6807877ab889acfb8093916154465db16508264a0969a6047e6769e`.
- `Projects/GPOSMediaPlayer/res/drawable/button_green.xml` — 328 bytes; SHA-256 `ba479296e7ae4532830ab6b274dad02f2df4d9cddc9af73c80a39bd8d07dd8f0`.
- `Projects/GPOSMediaPlayer/settings.gradle` — 37 bytes; SHA-256 `052a9ef5b664cf3722ce810019f82699557b278f5321f5911a62dbc972b0fec5`.
- `Projects/GPOSMediaPlayer/src/com/gpos/mediaplayer/TrackItem.java` — 305 bytes; SHA-256 `7d48a0c653eaaabc4bc231421a1ede3b5e00b5add81ae1429addb77a14d578ec`.

This is **not** a runnable project, an old APK, or proof that all final on-device source is intact. All source paths are kept relative to the original historic project name.

## Export road — verified offline without real source/app execution
- A **one-off read-only SQL recipe** selects the most recent successful `GPOS_WRITE` and `GPOS_READ` payloads as **separate forensic variants**. It never replays remote commands.
- `REPLAY_HISTORICAL_SOURCE_RECEIPTS_OFFLINE.py` can parse a private JSONL export produced from those rows, hash-check the recorded payloads, and preserve write/read alternatives in distinct ZIP directories. It rejects path escapes, other products, keystores, malformed base64 and conflicting duplicate variants.
- The importer has **9/9 bounded unit tests PASS**, including negative tests, and an actual fresh 5/5 replay of the five local exact historical specimens. **The other source records have not yet been copied into this sandbox**; this recipe does not claim the full export occurred.
- No scripts or SQL were executed on the retired phone. The only database operations were read-only `SELECT` queries.

## Donkey acceptance findings
- Forensic manifest SHA vs recovered specimen bytes: 5/5 PASS.
- Fresh ZIP extraction and independent rehash: 5/5 PASS, ZIP CRC PASS.
- Contradictory historical record handling: 14 mismatched later readbacks surfaced, not silently ignored.
- One invalid historical encoded visual asset: HOLD / do not fill with a newly generated image and call it original.
- Build compatibility, libVLC 3.7.6, Java/Android framework compatibility, and actual media playback: HOLD / not tested in this batch.

## Recovery decision and practical route
**Do not start fresh Android reimplementation yet.** The original has a credible source-byte stream for 64 paths. Correct next source recovery is to export **both latest successful WRITE and later successful READ** variant for each path to disposable offline storage (no remote commands replayed), classify variant mismatches and missing dependencies, then qualify a full source checkout. Prefer an authorized safe Grandpa read-only copy or protected-backup examination only if the logged data cannot close the gaps; neither has been authorized or executed here.

### CREW FIRED — concrete method effects
- Gertruda/Dobby: traced original-specific successful command receipts and hash-verified recovered specimens.
- Jerry: prevented false 65/102 percentage, newest WRITE = last-known-good assumption, and commercial/original lineage collision.
- Farnsworth: challenged readbacks independently; rejected 14 byte mismatches and one malformed asset from LKG certification.
- Ray: pinned repair chronology October 2 vs September 30 rollback and October 4 archive.
- Marusya: material local handoff/report; original/personal scope preserved.
- Chef: no new factory, remote relay or KeyGen branch.

**GPOS opinion:** Source archaeology success; installation/build remains HOLD. **DM opinion:** prioritize receipt variant reconciliation plus dependency retrieval before compiling.

**NEXT STEP:** Export and reconcile full historical source read/write variants via an approved offline export route; then static-check the complete candidate and qualify libVLC/Builder requirements.
**GPOS WILL DO:** Preserve hashes and provenance; no autonomous/ongoing operation is scheduled.
**YOUR ACTION RIGHT NOW: NOTHING.**
**BONE WATCH:** Historical source-write logs are a bounded recovery avenue; preserve variant conflict evidence. No XP or new tool promoted.
