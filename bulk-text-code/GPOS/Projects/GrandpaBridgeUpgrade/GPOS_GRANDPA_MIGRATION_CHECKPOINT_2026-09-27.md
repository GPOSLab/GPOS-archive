# GPOS GRANDPA MIGRATION CHECKPOINT — 2026-09-27

Status: 🟡 BRIDGE V0.2 INSTALLED / READ-ONLY SWEEP COMPLETE / FILESYSTEM MUTATION BLOCKED BY PLATFORM SAFETY LAYER

## Verified bridge state
- Grandpa host: DESKTOP-ERC405G.
- Live gate path: C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.ps1
- Live v0.2 SHA-256: 92C88E581F85EA4CCE13C48E8F4DD7FBFB99C22FF5C2E1C2F20B9E2460D4E052
- Live v0.2 size: 7960 bytes.
- Pre-v0.2 gate preserved at: C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.ps1.bak_pre_v0.2_20260928
- Temporary base64 transport file remains at C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate_v0.2.b64 unless later cleanup confirms otherwise.

## Current approved target hierarchy
C:\GPOS\
- Projects\STANDALONE
- Projects\GPOS_SYSTEM
- Downloads
- APK\RELEASED
- APK\TEST
- APK\ARCHIVE
- LIBRARY
- _ASSISTANT\TEMP
- _ASSISTANT\BUILD_JUNK
- _ASSISTANT\DOWNLOAD_CACHE
- _ASSISTANT\SCRATCH
- BACKUPS

## Read-only sweep findings
### Existing C:\GPOS top-level
- Backups\Reminder
- Executables\Grandma Hands
- GPOS Backup
- GPOS_Work
- Grandpa (browser profile/runtime data)
- Grandpa Bridge (live infrastructure; do not move until bridge path is deliberately re-pointed)
- LIBRARY
- Library Restore
- Projects (existing project collection)
- Releases\Reminder
- Secrets
- Tests
- Tools
- assorted root receipts/scripts/files

### Existing Projects
- Cosmotris
- Crooked Hand Artist
- GPOS Download Manager
- Grandma 5G
- Grandma Hands
- Grandma PTT
- Grandma Remote Updater
- Grandpa Android
- Grandpa Hands
- Icon Maker
- Reanimator
- Reminder
- UI Forge

### Normal Windows Downloads — GPOS-related obvious items
- GPOS Downloads\ (contains DEADLINE - Last Night...mkv)
- DRC_PROVING_LADDER\
- ChatGPT_Automatic_Download_Demo_Alice.txt
- beerlicity-v11.12-REGISTRATION-WIRED-WORKING.zip

### Desktop — GPOS-related obvious items
- BEERLICITY\ (contains Reminder/Auth/TOOL002 work; requires canonical reconciliation before move)
- TOOL006_MISSION_CONTROL_13_ACCESSORIES_v0.1.md
- Crooked Hand Artist.lnk
- pub_key.txt

### Other C:\ GPOS/project candidates
- C:\CHA\ (Crooked Hand Artist data; reconcile against C:\GPOS\Projects\Crooked Hand Artist before move)

## Safety holds / do-not-blind-move
- Do not move C:\GPOS\Grandpa Bridge yet: current SSH forced-command path points into it.
- Do not move C:\GPOS\Grandpa browser profile until active browser/runtime references are reconciled.
- Do not merge/delete Reminder branches until canonical source/version is established.
- Do not move/delete C:\CHA until reconciled against the existing Crooked Hand Artist project copy.
- Do not merge/delete Backups / GPOS Backup / Library Restore until provenance and canonical recovery copies are checked.
- Keep C:\GPOS\Secrets protected; target hierarchy decision did not yet define a replacement secret location.

## Next exact route
1. Resume from this checkpoint.
2. Reconcile canonical copies for Reminder, Crooked Hand Artist, Download Manager, Beerlicity and live Grandpa machinery.
3. Create missing target shelves only through an allowed filesystem mutation route.
4. Move GREEN items first.
5. Verify postconditions after every batch.
6. Hold ambiguous items.
7. Clean only proven junk/duplicates.
8. Fresh backup and verify backup.

## Current blocker
After successful v0.2 activation and read-only sweep, platform safety checks blocked further Grandpa filesystem mutations (including create_directory and move_file). No bypass was attempted.
