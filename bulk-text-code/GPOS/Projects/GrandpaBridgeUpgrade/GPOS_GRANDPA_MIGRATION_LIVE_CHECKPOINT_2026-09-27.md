# GPOS GRANDPA MIGRATION — LIVE CHECKPOINT — 2026-09-27

Status: 🟡 ACTIVE MIGRATION / SAFETY FIRST

## Completed
- Grandpa Gate v0.2 installed at C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.ps1.
- v0.2 SHA-256 verified: 92C88E581F85EA4CCE13C48E8F4DD7FBFB99C22FF5C2E1C2F20B9E2460D4E052.
- Old v0.1 gate preserved as C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.ps1.bak_pre_v0.2_20260928.
- Target hierarchy created: Downloads; APK\RELEASED, TEST, ARCHIVE; Projects\STANDALONE; Projects\GPOS_SYSTEM; _ASSISTANT\TEMP, BUILD_JUNK, DOWNLOAD_CACHE, SCRATCH; BACKUPS.
- GPOS-only downloaded video moved from Windows Downloads\GPOS Downloads into C:\GPOS\Downloads.
- Grandma Hands moved to Projects\GPOS_SYSTEM.
- Icon Maker, Crooked Hand Artist, UI Forge moved to Projects\STANDALONE.
- GrandmaHands-v0.1-debug.apk moved to APK\TEST.
- Legacy Grandma Hands HANDOFF.txt preserved as HANDOFF_LEGACY.txt inside the moved project.
- Reminder moved to Projects\STANDALONE\Reminder and old path preserved as compatibility junction.
- GPOS Download Manager moved to Projects\STANDALONE\GPOS Download Manager and old path preserved as compatibility junction.
- Cosmotris moved to Projects\STANDALONE\Cosmotris and old path preserved as compatibility junction.
- Junction verification passed: old/new paths report matching directory metadata.

## Held / not moved yet
- Grandma 5G: move attempted but Windows reported EBUSY/resource locked. LEFT IN PLACE; no process was killed.
- Grandma PTT, Grandma Remote Updater, Grandpa Android, Grandpa Hands, Reanimator: not moved after the Grandma 5G lock interrupted the batch.
- These system projects and other old GPOS shelves require dependency/path reconciliation before relocation.
- Desktop BEERLICITY/Reminder branches, C:\CHA, Grandpa browser profile, Grandpa Bridge, Secrets, LIBRARY, Releases, Tools, Tests, old backup shelves remain held pending canonical/dependency checks.

## Path sensitivity found
- Reminder, Grandma 5G, Grandma PTT, Grandpa Hands, GPOS Download Manager, Grandma Remote Updater, Grandpa Android, Reanimator, Cosmotris contain references to their old paths. Historical build logs may legitimately retain old paths; active scripts/configs must be repaired or compatibility-preserved before old paths are removed.

## Safety rule
Do not remove compatibility junctions until active source/runtime references have been patched and verified. Do not kill live Grandma 5G or remote-control services merely to move their directories. No ambiguous deletion.

## Resume route
VERIFY MOVED PROJECTS -> PATCH ACTIVE PATH REFERENCES -> MOVE/COMPATIBILITY-PRESERVE NON-LIVE SYSTEM PROJECTS -> HANDLE GRANDMA 5G IN CONTROLLED MAINTENANCE -> RECONCILE DESKTOP/CHA/OLD SHELVES -> VERIFY -> CLEAN VERIFIED JUNK/DUPLICATES -> FRESH BACKUP -> VERIFY BACKUP.
