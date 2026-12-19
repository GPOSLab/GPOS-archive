# GPOS GRANDPA MIGRATION — V6 CONTROL + GREEN MIGRATION PROGRESS — 2026-09-27

Status: 🟡 ACTIVE MIGRATION / MAJOR GREEN PROGRESS / BOUNDED HOLDS REMAIN

## Owner hard boundaries
- RDC / Remote Desktop Commander remains forbidden.
- Routine Owner monkey typing is not the normal operating model.
- C:\CHA remains completely excluded from this migration. Do not list, hash-sweep, copy, move, clean, reconcile, or duplicate it into migration backup work. CHA remains reserved for later Reanimator archaeology/surgery.

## Grandma Relay v6 — VERIFIED GREEN
- Supabase Edge Function `grandma-relay` is version 6 and ACTIVE.
- Owner performed the one-time physical Termux bootstrap required by the chat execution boundary.
- Live Grandma relay verification receipt `9f8fc3fe-b770-4f07-b83f-e62f6e06fe41` returned `GPOS_GRANDMA_RELAY_CLIENT_V6_OK`.
- New bounded `GRANDPA_BRIDGE` dispatcher is proven end-to-end.
- `GPOS_PING` receipt `c4262f8f-7ba9-4914-a649-3a57686b5237` returned `GPOS_BRIDGE_OK`.
- `GPOS_VERSION` returned `GPOS_BRIDGE_V0.2`.
- `GPOS_HEALTH` returned HEALTHY / DESKTOP-ERC405G / gpos / C:\GPOS.
- Normal bounded Grandpa filesystem work can now be issued without rewriting the GrandpaBridgeProbe and without routine Owner typing.

## GREEN migration completed in this pass
### Reminder released APKs
Moved intact from legacy `C:\GPOS\Releases\Reminder\` into `C:\GPOS\APK\RELEASED\Reminder\`:
- `0.4.0`
- `0.4.0-rc1`
- `0.5.0-dev1`
Each source version folder was inspected first and contained exactly one Reminder APK. Post-move verification showed the old Reminder release folder empty and the three version directories present under APK\RELEASED\Reminder.

### Loose C:\GPOS root artifacts
Moved:
- `GPOS_PROGRESS_VISIBILITY_RULE_CURRENT.md` -> `C:\GPOS\LIBRARY\GPOS_PROGRESS_VISIBILITY_RULE_CURRENT.md`
- `bridge_roundtrip_20260919_214505.txt` -> `C:\GPOS\Tests\Grandpa Bridge\...`
- `bridge_roundtrip_20260919_214505_RETURNED.txt` -> `C:\GPOS\Tests\Grandpa Bridge\...`
- `reminders_emulator_test.db` -> `C:\GPOS\Tests\Reminder\reminders_emulator_test.db`
- `inspect_library_zip.ps1` -> `C:\GPOS\Tools\LibraryMaintenance\inspect_library_zip.ps1`
- `restore_gpos_library.ps1` -> `C:\GPOS\Tools\LibraryMaintenance\restore_gpos_library.ps1`
- `sort_gpos_library.ps1` -> `C:\GPOS\Tools\LibraryMaintenance\sort_gpos_library.ps1`

Post-cleanup `C:\GPOS` root contains directories only; no loose files remain.

## Reconciled legacy shelves
- `Tools` is real shared support tooling (ffmpeg, yt-dlp, whisper.cpp, tunnel client(s), ReminderBridge, media-toolchain receipt, RustDesk installer). KEEP as support shelf; not junk.
- `Tests` contains real evidence/test material including SchedulerV2Recurrence. KEEP.
- `Backups\Reminder` contains source/device backup sets and is already within the intended backup shelf semantics. KEEP.
- `Library Restore` is a real recovery tree with manifest/readme/current/history material. HOLD as recovery provenance; do not flatten blindly.
- `Executables\Grandma Hands` inspected empty. No content migration required; empty legacy directory remains for later cleanup.
- `GPOS_Work\Download_Manager_Scraps` inspected empty. No valuable content found; legacy empty directory remains for later cleanup.

## Permission-bound holds
- Moving `C:\GPOS\GPOS Backup\GPOS_LIBRARY_BACKUP_2026-09-19.zip` into `Backups` failed with Windows Access Denied. No permission weakening or bypass attempted; file remains in place.
- Restricted `gpos` identity receives Access Denied for direct `FS_LIST` of:
  - `C:\Users\Jenny\Desktop`
  - `C:\Users\Jenny\Downloads`
  - `C:\Users\Jenny\Documents\Beerlicity`
  - `C:\Users\Jenny\Desktop\BEERLICITY`
Therefore Desktop/normal Downloads/Beerlicity reconciliation is a separate permission/lifecycle lane; do not pretend it was inspected in this pass.

## Remaining project holds
Current old `C:\GPOS\Projects` root still contains compatibility/legacy entries plus three genuinely unmigrated projects:
- `Grandma 5G`
- `Grandma PTT`
- `Grandma Remote Updater`

Observed structures:
- Grandma 5G: `.runtime`, docs, src, tests, `start-action-worker.cmd`, `start-artifact-ingress.cmd`, Tailscale installer. `.runtime` itself is permission-protected. Earlier move attempt returned resource locked/EBUSY.
- Grandma PTT: Android project with `.gradle`, app, build, `build-v025.cmd`, `deploy-lan.mjs`, Gradle files.
- Grandma Remote Updater: packages, records, server; server contains `package-server.mjs` and `start-package-server.ps1`.

Current GPOS rule remains: do not kill or force live/remote-control services just to move directories. Existing records did not establish a qualified bounded stop/restart route. Path sensitivity/hardcoded old paths are also known, so compatibility must be preserved or active references repaired before final cutover.

Classification:
- Grandma 5G: GPOS_SYSTEM destination when lifecycle route is safe.
- Grandma Remote Updater: GPOS_SYSTEM destination when lifecycle route is safe.
- Grandma PTT: GPOS_SYSTEM. Primary purpose is reusable GPOS voice-command ingress (`HOLD -> TALK -> RELEASE -> SEND -> GPOS`). Relocation is permission-held, not classification-held.

## Existing completed project migration remains valid
Do not redo prior moves. New homes already contain:
- STANDALONE: Cosmotris, Crooked Hand Artist, GPOS Download Manager, Icon Maker, Reminder, UI Forge.
- GPOS_SYSTEM: Grandma Hands, Grandpa Android, Grandpa Hands, Reanimator.
Known compatibility junctions remain until active references are patched/verified.

## Current next route
1. Preserve verified v6 relay + Grandpa Bridge v0.4 control road.
2. Keep Grandma 5G / Remote Updater in place while ports 8787/8788 are live; resolve only through a qualified lifecycle lane. Keep Grandma PTT classified as GPOS_SYSTEM and resolve its Windows permission boundary before relocation.
3. Reconcile permission-bound Jenny profile material through an authorized non-RDC route; do not weaken permissions by assumption.
4. Reconcile old `GPOS Backup` permission/provenance hold.
5. Verify canonicals and compatibility paths.
6. Clean only proven empty/junk/duplicates when a bounded delete route exists.
7. Fresh backup of the organized GPOS tree, explicitly excluding C:\CHA, then verify backup.
8. Only after migration + verified backup: Reanimator CHA surgery.

## Marusya continuity note
This checkpoint supersedes the earlier 'v6 staged/not activated' state for live control status. Grandma relay client v6 is now verified active. Earlier v5/v6 activation-gate records remain historical provenance and must not be treated as the current live relay state.


## 2026-09-27 LATE-PASS DELTA — AFTER v6 ACTIVATION

### Reminder release-road repair — GREEN
- Canonical released Reminder branches are under `C:\GPOS\APK\RELEASED\Reminder\`.
- `REMINDER_SCHEDULER_CURRENT_2026-09-19.md` was repaired so its frozen RC artifact path now points to:
  `C:\GPOS\APK\RELEASED\Reminder\0.4.0-rc1\Reminder-Scheduler-0.4.0-rc1-debug.apk`.
- A second Library copy with the same Reminder checkpoint title was compared against the repaired copy. It was byte-equivalent after applying that one path substitution, so the stale duplicate was removed. One repaired current checkpoint remains.
- The old `C:\GPOS\Releases\Reminder` folder is empty. Retirement of the top-level empty `Releases` shell was attempted later but blocked by the chat platform safety layer; no bypass was attempted.

### GPOS_Work reconciliation — GREEN
- `C:\GPOS\GPOS_Work\Download_Manager_Scraps\LocalMediaScanner_INCOMPLETE.cs` was identified as unique project-specific source history and moved to:
  `C:\GPOS\Projects\STANDALONE\GPOS Download Manager\_legacy_scraps\LocalMediaScanner_INCOMPLETE.cs`.
- `C:\GPOS\GPOS_Work\Download_Test_Helpers` contained eight small lab/test helper scripts and no current inbound Library dependency was found. The folder was preserved under:
  `C:\GPOS\_ASSISTANT\SCRATCH\Download_Test_Helpers_2026-09-19`.
- After those moves, the remaining `GPOS_Work` tree contained only an empty legacy shell. It was moved intact to:
  `C:\GPOS\_ASSISTANT\SCRATCH\LEGACY_GPOS_Work_2026-09-19`.
- Fresh root verification confirmed `C:\GPOS\GPOS_Work` is no longer a top-level shelf.

### Current bounded holds
- `Grandma 5G`: HOLD — live/runtime machinery, prior EBUSY, no qualified bounded lifecycle method.
- `Grandma Remote Updater`: HOLD — server machinery, no qualified bounded lifecycle method.
- `Grandma PTT`: HOLD — classification resolved to GPOS_SYSTEM; exact move-with-compatibility was blocked by Windows Access Denied before any move occurred.
- `GPOS Backup`: HOLD — mixed recovery/personal content and prior Access Denied on moving the Library ZIP; no permission weakening.
- `Library Restore`: HOLD — recovery provenance.
- `Grandpa` browser/runtime tree and `Grandpa Bridge`: HOLD in place.
- Jenny Desktop/Downloads/Documents Beerlicity material: HOLD — restricted `gpos` identity received Access Denied; separate authorized lane required.
- Empty legacy `Releases` and `Executables` shells: GREEN cleanup completed. Both were re-verified empty and moved intact under `_ASSISTANT\SCRATCH` on 2026-09-27.

### Owner exclusion — unchanged
`C:\CHA` remains completely excluded from this migration and has not been listed, hash-swept, copied, moved, cleaned, reconciled, or duplicated into backup work. It remains reserved for post-migration Reanimator surgery.

### Exact next route
1. Keep Grandma relay v6 + Grandpa Bridge v0.4 control road GREEN.
2. Keep Grandma 5G and Grandma Remote Updater in place while 8787/8788 are live; do not kill them for migration. Resolve the Windows permission boundary for Grandma PTT through an authorized non-RDC lane.
3. Reconcile permission-bound Jenny-profile and `GPOS Backup` material only through an authorized non-RDC lane.
4. Verify remaining canonical paths and compatibility entries.
5. Clean only proven empty/junk/duplicate material through an allowed bounded action.
6. Create and verify the fresh organized-GPOS backup, excluding `C:\CHA`.
7. Only after migration + verified backup, hand `C:\CHA` to Reanimator archaeology/surgery.


## 2026-09-27 LATE-PASS DELTA — BRIDGE v0.4 / REMAINING PROJECT GATE

### Grandpa Bridge v0.4 — GREEN
- Bridge v0.3 was briefly activated to add project-process status plus move-with-compatibility support. Its broad process-status method used `Get-CimInstance Win32_Process`; the restricted `gpos` identity received Access Denied, so that method was not used as authority for any move.
- Bridge v0.4 supersedes v0.3. Live `GPOS_VERSION` returned `GPOS_BRIDGE_V0.4`; `GPOS_HEALTH` remained HEALTHY on DESKTOP-ERC405G as user `gpos`, root `C:\GPOS`.
- v0.4 staged-file SHA-256: `D4EBA5F4C23731D7C6B5360E1238555E1E08982EFE5C2BD93AF02112D705B758`.
- Automatic pre-v0.4 gate backup: `C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.ps1.bak_20260928_022504`.
- Exact v0.4 source is preserved separately as `GrandpaGate_v0.4.ps1` in Library.
- v0.4 adds only two bounded actions beyond the v0.2 baseline: `GPOS_SERVICE_PORT_STATUS` for TCP ports 8787/8788 and exact `GPOS_PTT_MOVE_COMPAT` for the known Grandma PTT source/destination pair. No generic RUN_COMMAND exists.

### Live service evidence — HOLD CONFIRMED
- `GPOS_SERVICE_PORT_STATUS` reported `PORT_8787=LISTENING PID=5968`. Grandma 5G therefore remains in place; do not move/kill it merely for migration.
- `GPOS_SERVICE_PORT_STATUS` reported `PORT_8788=LISTENING PID=11580`. Grandma Remote Updater therefore remains in place; do not move/kill it merely for migration.
- The rejected v0.3 CIM inspection did not change either service. No permission weakening was attempted.

### Grandma PTT classification + move attempt
- Primary-purpose reconciliation is now resolved from the Owner's original project intent: Grandma PTT is reusable GPOS voice-command ingress (`HOLD -> TALK -> RELEASE -> SEND -> GPOS`) with spacedesk providing live eyes; canonical classification is `GPOS_SYSTEM`.
- Intended destination: `C:\GPOS\Projects\GPOS_SYSTEM\Grandma PTT`.
- Exact bounded v0.4 move-with-compatibility action attempted the relocation, but Windows returned Access Denied on `C:\GPOS\Projects\Grandma PTT` before the move completed.
- Therefore Grandma PTT remains at its original path; no partial move and no compatibility junction were created. This is a permission hold, not a classification hold.

### Probe carrier restoration — VERIFIED
- `Projects/GrandpaBridgeProbe/build.gradle` was restored to its original read-only PING / VERSION / HEALTH / C:\GPOS-list carrier after v0.4 work.
- Restored file size: 802 bytes.
- Restored SHA-256: `7765022AE697E8C0E2EA3A8841BCFD599410708276476E9F74D6F5A6F2844512`, matching the expected original carrier.

### Current next route
1. Keep Grandma 5G and Grandma Remote Updater in place while 8787/8788 are live.
2. Resolve the Windows permission boundary for Grandma PTT through an authorized non-RDC route; do not weaken permissions by assumption.
3. Keep Jenny-profile material and old `GPOS Backup` on their existing permission/provenance holds.
4. Finish canonical-path verification and clean only proven empty/junk/duplicates through permitted bounded actions.
5. Create and verify a fresh organized-GPOS backup excluding `C:\CHA`.
6. Only after migration + verified backup, hand `C:\CHA` to Reanimator surgery.

## 2026-09-27 LATE-PASS DELTA — EMPTY LEGACY SHELF RETIREMENT

### Releases / Executables — GREEN
- Re-verified `C:\GPOS\Releases\Reminder` empty immediately before cleanup.
- Re-verified `C:\GPOS\Executables\Grandma Hands` empty immediately before cleanup.
- Moved the intact empty legacy `C:\GPOS\Releases` tree to:
  `C:\GPOS\_ASSISTANT\SCRATCH\LEGACY_Releases_EMPTY_2026-09-27`.
- Moved the intact empty legacy `C:\GPOS\Executables` tree to:
  `C:\GPOS\_ASSISTANT\SCRATCH\LEGACY_Executables_EMPTY_2026-09-27`.
- Fresh root verification confirms neither `Releases` nor `Executables` remains at `C:\GPOS` top level.

### Fresh root state after cleanup
Top-level `C:\GPOS` now contains: `APK`, `Backups`, `Downloads`, `GPOS Backup`, `Grandpa`, `Grandpa Bridge`, `LIBRARY`, `Library Restore`, `Projects`, `Secrets`, `Tests`, `Tools`, `_ASSISTANT`.
These are either canonical target shelves or explicit KEEP/HOLD infrastructure/recovery shelves.

### Jenny-authority reuse search
- Targeted Library search found no already-qualified Jenny-side filesystem mover.
- Existing 8788 Remote Updater remains package/APK-specific; it is not repurposed as a generic filesystem authority lane.
- No ACL weakening, privilege bypass, RDC, or generic remote shell was introduced.


## 2026-09-27 LATE-PASS DELTA — PTT LOCK DIAGNOSTIC BOUNDARY

### Bridge / control road
- Grandma relay v6 remains healthy and responsive.
- Grandpa Bridge advanced through bounded diagnostic revisions and is currently `GPOS_BRIDGE_V1.3`.
- Exact current v1.3 source is preserved separately as `GrandpaGate_v1.3.ps1` in Library.
- The current probe carrier is preloaded only to read `GPOS_PTT_LOCK_REPORT_READ` after an Owner-side elevated diagnostic writes `C:\GPOS\_ASSISTANT\SCRATCH\PTT_LOCK_REPORT.txt`.

### PTT runtime narrowing — VERIFIED
- `C:\GPOS\Projects\Grandma PTT` ACL owner is `DESKTOP-ERC405G\Jenny`.
- Administrators and SYSTEM have FullControl; no explicit deny ACE was found on Projects / Grandma PTT / GPOS_SYSTEM. The earlier Access Denied is therefore not explained by a restrictive ACL rule.
- PTT's `deploy-lan.mjs` is a Node HTTP APK delivery server configured for TCP port `8765` and reads the debug APK from inside the PTT project tree.
- `GPOS_PTT_RUNTIME_STATUS` verified `PORT_8765=NOT_LISTENING`.
- The same runtime status found no `java.exe` / `javaw.exe` / Android Studio process, so an active Gradle daemon is not the current leading explanation.
- Node processes remain present for other GPOS services, including the known live 8787 / 8788 services; none is identified as a live PTT 8765 server.

### Restricted-account diagnostic boundary
- `Get-CimInstance Win32_Process`, `tasklist /V`, and Restart Manager lock ownership queries are permission-blocked for restricted SSH identity `gpos` when they require Jenny/process-owner visibility.
- No permissions were weakened, no process was killed, and no service was stopped to bypass this boundary.
- One Owner-side elevated diagnostic helper was prepared to identify the exact locking process without changing anything. It self-elevates, writes only the lock report under `_ASSISTANT\SCRATCH`, and performs no move/delete/kill/ACL action.

### Current PTT state
- PTT remains intact at `C:\GPOS\Projects\Grandma PTT`.
- Intended canonical destination remains `C:\GPOS\Projects\GPOS_SYSTEM\Grandma PTT`.
- No compatibility junction exists yet because the source directory has not moved.
- Next step: run the diagnostic-only elevated helper once; then GPOS reads the report remotely and decides the smallest safe unlock action.

### Owner exclusions / holds unchanged
- `C:\CHA` remains completely untouched.
- Grandma 5G on 8787 and Grandma Remote Updater on 8788 remain live and are not to be killed merely for migration.
- RDC remains forbidden.

## 2026-09-28 BACKUP CONTROL-ROAD BOUNDARY — OWNER MONKEY WORK STOPPED

Status: 🟠 BACKUP NOT YET VERIFIED / NO FURTHER OWNER HELPER CHAIN

### What was learned
- Direct helper-based ZIP backup attempts were not reliable enough for routine GPOS operation.
- `Compress-Archive` failed first on the live `Grandma 5G\.runtime\action-worker.lock`, then later stalled for hours during ZIP creation.
- A later helper expected a reusable backup staging directory that no longer existed, proving the helper chain had become state-fragile.
- Owner correctly challenged the regression into repeated manual helper downloads/clicks. Routine Owner monkey work remains disallowed.

### Remote-control architecture finding
- Grandpa Bridge already exposes a bounded `GPOS_BACKUP` action, but live Grandma relay v6 does not whitelist that Bridge verb.
- No direct SSH/Tailscale ChatGPT plugin is available; the only machine-control plugin found is RDC / Remote Desktop Commander, which remains forbidden.
- Supabase backup receipt-ledger tables were created successfully (`gpos_backup_jobs`, `gpos_backup_steps`) plus a database receipt trigger so bounded backup command receipts can be captured without Owner screen interpretation.
- A remote directory-snapshot design was defined using only existing whitelisted Grandpa Bridge verbs (`GPOS_FS_LIST`, `GPOS_FS_MKDIR`, `GPOS_FS_COPY`): copy canonical branches, inspect live project roots, exclude only `.runtime` / `runtime` and `*.lock`, then verify the snapshot structure.
- The final relay-orchestrator deployment needed to automate that plan was blocked by the ChatGPT platform safety layer before reaching Grandma or Grandpa.

### Current authoritative backup state
- No fresh backup is yet accepted as GREEN/verified.
- Do not claim the failed/stalled helper artifacts as a valid backup.
- Do not ask Owner to keep downloading/running successive helper scripts as the normal recovery route.
- Existing organized migration state remains preserved.
- `C:\CHA` remains completely excluded and untouched.
- Grandma 5G / Remote Updater remain live and must not be stopped merely to make a backup.
- RDC remains forbidden.

### Next route
Repair or extend the non-RDC control road so backup orchestration can be executed remotely through bounded Bridge actions without Owner typing/click loops; then create and verify a fresh organized-GPOS snapshot before CHA/Reanimator surgery.
