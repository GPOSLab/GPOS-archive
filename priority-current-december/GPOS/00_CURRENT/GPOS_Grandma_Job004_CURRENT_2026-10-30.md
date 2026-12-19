# GPOS Grandma — Folder Organization Job004: Offline Inventory CURRENT

**Date:** 2026-10-30 (America/Toronto). **Role:** Existing Grandma local folder workstream, NOT a new factory or remote worker. **Owner intent:** Keep working without Owner input until a genuine device boundary; minimize painful typing/tapping. Offline own-tools-first: NO Supabase, GitHub, Pocket Helm, RDC, paid providers, polling, or application installation for folder organization.

## Preceding actual proof / baseline
- Job001 REAL Samsung S8 Android9 Termux owner screenshot PASS: `GPOS_FOLDER_PERK_PASS`, `OLD_APK_KEPT`, top direct-child counts `Applications=0`, `Downloads=9`, `Test=1`, `APKs=5`, `_ASSISTANT=4`. This is evidence of folder creation and limited counts, not a full filename inventory.
- `Screenshot_20261030-215539_My Files.jpg` shows 8 of the 9 Downloads items: `01460812.jpg` (coin image), test-player FirstBun DEBUG APK, four distinct KeyGen Python file rows (UI truncates their full names), NDT Lesson PDF, `GPOS_What_If_System_Desktop.jpg`; ninth unseen. Don't infer or auto-move any of these.
- `Screenshot_20261030-220333_Termux.jpg` shows verified original `GPOS_FirstBun_IconDraft_v02_DEBUG.apk` copied from Downloads to `Test` using `cp -n` followed by `cmp -s`, with `PLAYER_TEST_COPY_OK`. The `Test` artifact is a copy, not a commercial released or installed original player.
- Legacy singular `GPOS/APK` contains one unknown item, and `rmdir` retained it. Preserve it; do not force delete/merge. Protect `BACKUPS`, `Builder`, `LIBRARY`, `Projects`, `Tools`, `Tests`, KeyGen v1/v2 lineage, signing keys and original GPOS player.
- GPOS Local Files v1.1 exists in GPOS Tool Room, locally qualified 21/21; NOT installed on S8. For this read-only inventory do not require its installation; use one short built-in Termux command instead.
- Job003 continuous Supabase 5-minute worker remains on HOLD, NOT installed on phone. Pocket Helm is a separately planned remote-control product, NOT prerequisite for offline folder work. Don't run queued cloud jobs as a side effect.

## Job004 implemented here
- Produced `GPOS_Grandma_Job004_Inventory_OnePaste.sh`: exact ONE-LINE offline shell statement for manual paste into already installed Termux. SHA256 e0b712fb032ba08ed7918db4104b33e6cc1aa94462b6270fa643ca4e76803447.
- Reads ONLY whitelisted paths directly inside `~/storage/shared/GPOS`: `Downloads`, `Test`, `Applications`, legacy `APK`, `APKs/TEST`, `APKs/INSTALLED`; lists at most two levels inside each, sorting names. Does not read backups, protected installed apps, keys, archives or release shelf; does not follow symlink roots or child symlinks, rejects a linked `APKs` parent and labels bad target shelves HOLD.
- No network, downloads, install, file moves/deletions, filesystem writes, new folders or scripts on Grandma. The terminal prints `GPOS_OFFLINE_INVENTORY_COMPLETE_NO_CHANGES` only if command reaches the end. A screenshot is device evidence, not proof that every underlying file is independently verified.
- `test_job004_inventory.py`: **10/10 local disposable test PASS**, covering syntax, inventory + preservation, bad/missing root, root symlink, parent `APKs` symlink, `Downloads` symlink, unexpected file in shelf, no network/mutating commands, filenames with spaces, absent installed-copy folder unchanged. All tests used disposable Linux fixtures; no live S8 test claimed. Test SHA256 230eabe8ddcefa5006fd07595231c48b254e4d79cf2583f4b15d39883aea1375.

## Stage / whose turn / next step
- **STAGE:** 🟢 P0/Production Stage 9 offline scan command completed; 🟢 Stage 10 local disposable 10/10 PASS; 🟡 Stage 10 native S8 read-only inventory pending; Stage 15 current checkpoint recorded.
- **WHOSE TURN:** 🟣 Owner ONLY for one unavoidable copy → Termux paste → Enter, if physically comfortable, because no authorized local control/transfer channel connects this chat directly to S8. NO typing GO or multiple steps, no new install. GPOS has completed all actionable work without physical device access.
- **NEXT:** Owner sends smallest practical screenshot(s) of scan result, no retyping. GPOS reads actual file names and proposes precise no-overwrite file movement without touching owner-protected classes. Any moves remain an Owner approval gate. Prefer user sending one/small screenshot set instead of manual file transcription. If output shows HOLD, do not improvise or rerun.

## GPOS vs DM, crew and Bone
- GPOS 🟢 offline inventory first / zero cloud. DM 🟢 agrees; no new worker needed. Jerry corrected excessive scope drift and reduced Owner clicks; Gertruda/Ray recovered current folder protection; Dobby/test runner hash-pinned and witnessed unchanged fixtures; Marusya checkpoint at current home; Shaun recurring handoff defect remains open until natural unprompted compliance; no fictitious Fairy native test or Donkey plugin run.
- Bone candidate: for damaged touchscreens, deliver a bounded direct-paste read-only local probe before distributing a full utility, with visible hold semantics and SOURCE→PROOF→OWNER-BOUNDARY handoff. No Bone or XP awarded.
