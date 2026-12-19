# GPOS / Micrathene Local / S02 / Independent Dual-Line Assurance

**Date:** 2026-10-24 Toronto
**Scope:** Newly created *local* Micrathene S02 source ZIP, not KeyGen, Player, other apps or legacy browser, and not a qualified Android APK.

## Line P — Production (Jenny / Marge / Chef)
- Protected S01 ZIP verified unchanged: SHA-256 `35f033b3dcec5b63d0a6ed55e0de1e4311c417e43a785622a90088589efb84a0`.
- Implemented NEW `ControlLayoutPolicy.java`: normalized draggable placement, top-quarter physical-screen dead-zone clamp, invalid-coordinate rejection, orientation-unique keys, safe default and rectangle collision check.
- Implemented `MainActivity.java` changes: Back / Reload / Menu draggable only during Edit; fixed Layout recovery; synchronous preference commit at drag end; different portrait/landscape keys; reset per orientation; negative overlap rejection; emergency Back/Reload/Menu; rotation-aware reposition. Existing S01 plain WebView and HTTPS rules retained.
- Original S01 provisional owl icon unchanged in all 5 density bitmaps and 512 original.
- No installed build platform toolchain was found beyond Java. Real API28 compiler, packaging, APK signing and phone runtime not attempted; the offline build script returns HOLD on missing AAPT2.

## Line A — Independent challenge (Donkey / Jerry / Farnsworth / Spike)
- Host Java URL contract: **14/14 PASS**.
- Pure Java layout contract: **26/26 PASS** including destroyed upper touch zone, orientation key separation, safe restore, unsatisfiable canvas refusal, malformed coordinates, overlap denial.
- Separate seeded geometry audit: **9,000/9,000 bounded cases PASS**, checking onscreen rectangles, damaged-zone avoidance and normalized idempotence. These cases do not exercise actual Android views/touches.
- Independent manifest/UI static review: package `com.gpos.micrathene.local`, SSL cancel path, no WebView local file/content access, settings writes, Edit guard, emergency return and rotation hook inspected. Static inspection cannot establish Java/Android runtime semantics.
- S02 source ZIP SHA-256: `92d7f5cc3504ded6a43b56de905809d19496bfe8755bf8912f9ed2c0f82fdf48`.
- Fresh independent archive extraction check: **18/18 recorded SHA-256 entries match** archived file bytes, no class files, APK, keystore or .git tree.
- Distinct evidence from S01 (both separate snapshots); no source overwrite.

## Precise verdict
- 🟢 SOURCE / PURE-JAVA LOGIC: PASS within bounded checks.
- 🟡 ANDROID UI INTEGRATION: implemented as source but not compiled or run in an Android system. Drag listener, on-device persistence, keyboard resizing, TalkBack and rotation behavior require native acceptance.
- 🟠 LOCAL BUILD HOST: no AAPT2/D8/android.jar available in current container. Existing Grandpa remote desktop offline. This is an infrastructure limitation, not a proven application build failure.
- 🟣 OWNER HOLD: install, debug/production signing decisions, device permissions, release and replacing any existing installed app.
- Provisional owl icon: byte integrity PASS, final design approval HOLD.

## Concurrency fence
Micrathene local Line P/A and KeyGen's Line P/A are distinct. Micrathene accepts no source, keys, signing permissions, tests or milestone claims from KeyGen; KeyGen retains its independent CURRENT and gates. Concurrent execution does **not** mean unattended agents or 24/7 assurance. No KeyGen data changed in this turn.

## Exact next useful action
When a qualified LOCAL Android build machine (not cloud CI) is accessible, unpack S02 to a new folder, validate its SHA-256, confirm AAPT2/D8/android.jar and a harmless disposable debug-signing method, run `build-local.sh`, inspect the actual package/application identity, and test on a permitted Android9 target. Do **not** do repeated mock tests in place of device proof. The source itself is ready for that boundary.

## Marusya / Bone Watch
S01 remains last archive-integrity LKG (not APK LKG); S02 is newer source candidate. Current blocker is locally absent Android packaging toolchain, not an app defect. Reused safe-zone personalization, safe restore, tester-first and vertical/horizontal evidence routing; no new Bone/XP minted. Jerry identified unmovable Layout recovery, emergency Menu and overlap preventing unusable UI.
