# GPOS DOWNLOAD MANAGER — SOURCE SURGERY PLAN — CURRENT

Date: 2026-10-04
Status: 🟡 PREPARED / WAITING FOR LIVE GRANDPA SOURCE ACCESS
Mission: modify the original Download Manager, not rebuild it from scratch.

## 1. PRESERVATION ORDER

1. Recover the original Windows source first because that is the historically stronger, user-proven implementation.
2. Recover the Android/APK branch second and treat it as a weaker client/port until source evidence says otherwise.
3. Preserve v1.7 sealed baseline and v2.0 resolver lineage.
4. Do not rewrite working downloader, browser/session, resolver, queue, resume, preview, open-file, or open-folder logic merely to fit RC1.
5. Design RC1 is a visual transplant, not an engine replacement.

## 2. FIRST LIVE READ-ONLY ARCHAEOLOGY ON GRANDPA

Target:
`C:\GPOS\Projects\STANDALONE\GPOS Download Manager`

Collect before editing:
- complete source-tree listing;
- file sizes + SHA-256 for source/build/config files;
- README/current/handoff/version records;
- build scripts and toolchain;
- Windows entry point and engine/resolver modules;
- Android/APK project if present;
- package/application ID;
- versionCode/versionName lineage;
- signing configuration and certificate identity;
- dependency locations for yt-dlp / ffmpeg / browser/session helpers;
- download destination rules;
- queue/resume persistence;
- file-open/folder-open behavior;
- v1.7 baseline artifacts;
- v2.0 DEV/resolver artifacts and tests;
- active old-path references left from migration compatibility junctions.

No source mutation before this inventory is recorded.

## 3. MODULE CLASSIFICATION

Each recovered component gets exactly one class:

- KEEP — proven engine/behavior; no surgery.
- WRAP — keep logic, change presentation/binding only.
- TRANSPLANT — UI/visual layer replaced by RC1.
- REPAIR — demonstrable defect only.
- LEGACY/HOLD — historical or incomplete material preserved for archaeology.
- UNKNOWN — no mutation until identified.

Expected separation:
- engine/resolver: KEEP unless failing tests;
- browser/session adapter: KEEP/WRAP;
- media detection: KEEP;
- queue/resume: KEEP;
- file management/open actions: KEEP;
- UI shell/layout/styles: TRANSPLANT;
- icon/resources: TRANSPLANT.

## 4. RC1 FUNCTIONAL TRANSPLANT MAP

Preserve behavior while remapping presentation:

- URL input -> URL workstation strip
- Find / Analyze -> primary orange ANALYZE action
- Browser session / Open Page -> quiet secondary action
- All Useful / Photos / Video / Audio -> filter chips
- detected-result area -> dominant content card/list
- Preview / Stop Preview -> contextual secondary control
- Select Visible -> selection control
- Download Selected -> contextual primary download action
- Resume Queue -> queue control
- Cancel Download -> destructive secondary action
- Open File / Open Folder -> contextual completed-item actions
- downloader / yt-dlp / adapter readiness -> quiet system-status footer

Functional sequence:
PASTE -> ANALYZE -> SELECT -> DOWNLOAD -> MANAGE

## 5. NON-REGRESSION ACCEPTANCE MATRIX

The transplanted build must prove all preserved functions that exist in the original source.

A. Input / analysis
- plain HTTP URL
- HTTPS URL
- invalid URL rejection
- repeated Analyze
- browser-session/open-page handoff

B. Detection / resolver
- ordinary direct downloadable asset
- video
- audio
- photo/image
- generic player resolver
- referenced manifest: relative path
- referenced manifest: absolute path
- ROT13 fixture where preserved in v2 qualification
- Referer / base metadata preservation where required

C. Selection / preview
- All Useful
- Photos
- Video
- Audio
- Select Visible
- Preview
- Stop Preview

D. Download / queue
- Download Selected
- progress reporting
- queue continuation
- Resume Queue
- Cancel Download
- interrupted/resumed item if original engine supports it
- multiple detected items without cross-item state corruption

E. File actions
- completed file exists
- Open File
- Open Folder
- intended destination path
- filename preservation/sanitization behavior

F. UI/runtime
- RC1 geometry/touch envelope
- no hidden/clipped primary controls
- state changes remain legible
- no equal-weight button wall reintroduced
- small-screen pass
- S20 FE pass

## 6. VERSION / UPDATE SAFETY

Before any install/update claim:
- recover exact package/application ID;
- recover current/previous signing identity;
- recover version lineage;
- build with the original signing road where available;
- compare certificate/package identity before staging;
- never present a guessed package as an update;
- preserve rollback/LKG artifact.

If the historical Android app is not installed on the phone, call the eventual action an INSTALL unless Android/package evidence proves UPDATE semantics.

## 7. FACTORY ROUTE AFTER SOURCE ACCESS

Grandpa read-only archaeology
-> Gertruda + Jerry source classification
-> Jenny exact transplant order
-> backup/LKG pin
-> UI/resource transplant only
-> build
-> engine/resolver regression suite
-> UI Forge qualification
-> Kolobok precision check
-> NDT interface/structural check
-> Scammer adversarial paths
-> Michelin fresh-eyes pass where useful
-> Team Karren reconciliation
-> Farnsworth checks coverage
-> Spike final gate
-> Grandma Supervisor installer handoff
-> Owner physical installer confirmation
-> runtime proof
-> Marusya final CURRENT writeback

## 8. CURRENT HOLD

Only live-source access is blocked.
Do not rebuild from memory.
Do not substitute a new downloader engine while original source remains recoverable.
Do not use RDC.
Do not use image_gen.
