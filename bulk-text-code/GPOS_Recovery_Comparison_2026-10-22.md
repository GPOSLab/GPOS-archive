# GPOS — Media Player versus Photo Organizer: recovered source evidence and restart comparison
**Date:** October 22, 2026 (America/Toronto)  
**Mission:** Owner authorized a bounded, read-only source recovery, then a realistic speed comparison.  
**Verdict:** **Actual source specimens recovered for BOTH Android applications**; historical source-write commands and Android APK build/install-handoff receipts independently identified. Full APK/source-tree reconstruction, fresh Android build, device acceptance and production release all remain **HOLD**.

## Breakthrough: previously overlooked Grandma command history
The Supabase project **GPOS Grandma Relay** has historical records in `public.grandma_commands` and `public.grandma_supervisor_commands`. These records are from the retired Grandma and have not caused any fresh device action in this batch. The base64 path/payload fields in historical `GPOS_WRITE` commands were decoded *as data*, never executed. All recovered samples used records with `state='done', exit_code=0`.

### Media Player — original Android product
- Historical package `com.gpos.mediaplayer`; version **1.0 code 16**; libVLC 3.7.6 ARM64. Owner-phone real local playback/controls verified in historical September/October receipts.
- Source writes: **161 events/65 distinct paths** within `Projects/GPOSMediaPlayer/`, of which **160 commands had `done / exit_code=0`**. Latest successful writes covered **65 paths**; **64/65 latest encoded payloads passed simple base64 syntax checks**, with one requiring further audit. Among these source paths: **16 Java classes**, `AndroidManifest.xml`, `build.gradle`, XML UI/widgets, `build-media-player.sh`, source patch backups, and one `.webp` prototype reference.
- Source content independently read from database and SHA-256 fingerprinted for `AndroidManifest.xml`, `PlaybackController.java`, and `build.gradle`; actual bytes from `build.gradle` and `TrackItem.java` have been reassembled and rehashed in companion ZIP.
- Historic debug APK SHA-256 **`ccaeeadf06286032ac7eef326ad041b6e5e91cda744309ac0210e49594db3c2b`**, code-16 private archive on old Grandma; **archive bytes NOT recovered** in current session.
- Historical later commercial `com.gpos.rcplayer` used a separate source root; **63 successful source-write records / 31 distinct paths**, including 16 Java classes, and historical signed RC APKs through RC3.3 with successful **installer handoff**; do not confuse this with personal player or with a successful actual RC install.
- Open recovery dependencies: original full source readback/export, proprietary/external libVLC AAR/local JAR and resources, APK builder v0.99 compatibility, missing binary assets, package signer continuity, fresh device functionality. No production keys used.

### Photo Organizer — original Android product (NO WINDOWS PRODUCT LINE)
- Older records establish **successful Android debug APK builds** for **`com.gpos.photoorganizer`** and later **`com.gpos.photoorganizer.mobile`** on retired Grandma. Paths include:
  - `APKs/GPOSPhotoOrganizer/GPOS-Photo-Organizer-v0.1-debug.apk`
  - `APKs/GPOSPhotoOrganizer/GPOS-Photo-Organizer-v0.2-debug.apk`
  - `APKs/GPOSPhotoOrganizerV03/GPOS-Photo-Organizer-v0.3-mobile-debug.apk`
  - `APKs/GPOSPhotoOrganizerV03/GPOS-Photo-Organizer-v0.4-mobile-debug.apk`
- Historical supervisor rows had `INSTALL_HANDOFF_OK` for v0.1 through v0.4, **which proves staging of an installation request, not completed Android installation or running UI**. October 2 historical `BUILD_APK` row shows a successful `AAPT2`/`JAVAC`/`D8`/sign/verify sequence for mobile v0.4. Two failed build attempts precede a later successful one.
- Source writes: **92 successful events / 56 distinct paths** matching `Projects/GPOSPhotoOrganizer%` (spanning early original, V03, pre-UI-Forge backup, and 22 `PhotoOrganizerStage/parts/partNNN.bin` staging segments). The 56 should **not** be interpreted as 56 separate Java source files: **10 Java paths** across projects, several Gradle/XML paths, and large binary staging chunks.
- Exact SHA-256 readback of historical `MainActivity.java`, `AndroidManifest.xml`, Gradle config and `ic_photo_foreground.xml` confirmed meaningful encoded source content. Actual source bytes of `PhotoItem.java` and vector `ic_photo_foreground.xml` recovered into the ZIP; **this icon file is not established to be the exact Owner-designed first icon**.
- Old version-v0.1 APK build log records **2,560,574 bytes** and SHA-256 **`cc9abdc7640b7117d4c674eb8a382ef9d776b7f184eb58bfcc912fdf9f246ffb`**. v0.2: **2,569,314 bytes** SHA-256 **`8dda03e13342e5a95d3a88c4038fcca2284d5bce885663d19911cb409a2a88d5`**. These are historical tool outputs and not new APK-byte validation.
- The separate later Python/Tk experiment and HTML previews are NOT original Android product/source or a Windows line.

## Exact small-file recovery in the companion ZIP
Four files decoded from original historical source-write records, saved locally only and SHA-256 matched against values computed from original encoded database payloads:
- `Projects/GPOSMediaPlayer/build.gradle`
- `Projects/GPOSMediaPlayer/src/com/gpos/mediaplayer/TrackItem.java`
- `Projects/GPOSPhotoOrganizerV03/res/drawable/ic_photo_foreground.xml`
- `Projects/GPOSPhotoOrganizerV03/src/com/gpos/photoorganizer/PhotoItem.java`
All four verified; ZIP CRC/full-extract checks passed. The ZIP **is NOT a full source tree or usable APK**, and is a deliberately bounded proof of recovery.

## Recovery-to-usable-Android-product board (5 checkpoints, not percentages)
| Checkpoint | Photo Organizer | Media Player original |
|---|---|---|
| 1 Historical product/build identity | **PASS** original Android build and named package proved historically; earlier audit corrected | **PASS** package code 16, fingerprint, playback and build trail |
| 2 Complete source + dependency restoration | **PARTIAL**; actual photo Java/icon recovered, many source payloads and binary staging chunks indexed; original source not reassembled | **PARTIAL**; real Java/build specimens recovered, 65 source paths indexed; libVLC external dependencies unresolved |
| 3 Fresh disposable native Android APK | **HOLD — not built** | **HOLD — not built** |
| 4 Fresh Android device/function acceptance | **HOLD** | **HOLD** |
| 5 Owner release/sign/update acceptance | **HOLD** | **HOLD** |

**Position:** Both have **checkpoint 1 PASS, checkpoint 2 PARTIAL** in the recovery-to-working-product roadmap. A previous Photo Organizer 2/5 *design* position refers to a different design roadmap, and does not mean 40% of native product engineering is complete. The Media Player historical RC1 '55%' refers to a historical RC project, not current recovery progress.

## Faster project after recovery discovery
**Recommendation: Photo Organizer remains the faster probable next Android MVP** because its historical build reports `LOCAL_JARS=0`, while the Media Player needs libVLC 3.7.6 AAR/JAR/native assets and many live audio, service, widget and sync tests. Both now have meaningful source-restoration paths, so neither should be coded from scratch first. If an original Media Player source+libVLC dependency package is found intact, the ranking may change to Media Player as fastest to restore *historical functionality*.

**This is a conditional engineering judgement, not a measured schedule or percentage of hours saved.** The immediate next technical job is bounded, read-only systematic export of decoded allowed source paths into an isolated project staging directory with per-file byte hashes, original safeguards, duplicate/version sorting, and dependency inventory. Only then should an Android9 disposable build be considered. Do not replay database commands, remote-write to Grandma, touch original keys, or install anything.

## Crew effect and gate
- **Gertruda:** switched from filename searching to actual historic Grandma source/provenance command records.
- **Dobby:** read and SHA-256 checked actual source payloads; decoded four safe sample files and sealed a ZIP.
- **Jerry/Souffleur:** corrected the Photo Organizer 'idea only' underclaim and kept INSTALL_HANDOFF separate from INSTALL_DONE; separated original and commercial Media Player lineages.
- **Jenny:** compared Android-native external build/dependency needs.
- **Farnsworth:** rejected source-write history as complete checkout and prior builds as fresh runtime proof; checksums for source specimens independently cross-checked.
- **Marusya:** local supplemental recovery record; canonical CURRENT and device states unchanged; no fabricated automatic cross-chat synchronization.
- **Bone Watch:** Use preexisting archived command receipts as a *source-salvage input*, subject to command/data validation. Existing archaeology/QA primitive, not a new tool. Zero unearned XP.

**GPOS opinion:** Both apps have genuinely recoverable historical source payloads; avoid from-scratch redesign until source-reassembly feasibility is checked. Photo Organizer likely still has the shorter MVP path, but previous 'no Android code' conclusion is superseded.

**DM opinion:** Agree; next verify full source inventory and source-to-APK dependency closure, then compare again. Don't assign percentages without accepted milestones.

**NEXT STEP:** Isolated reconstruction of a complete allowlisted source snapshot (read-only database retrieval, local-only copies, no secrets; no overwritten current artifacts). This larger export has not happened in this batch.
**GPOS WILL DO:** On a scoped continuation, recover and independently verify exact source files, map gaps, then judge build feasibility. Never treat old command text as executable instructions.
**YOUR ACTION RIGHT NOW:** NOTHING. No phone/laptop operation, Google Drive use, GitHub CI minutes or production change in this batch.
