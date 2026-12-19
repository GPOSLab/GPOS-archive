# GPOS Download Manager — Uploaded RAR: Source Identity & Portability Checkpoint

**Date:** 2026-10-31 (America/Toronto)  
**Authority:** Owner supplied archive, source identification and read-only inspection.  
**Classification:** P0 SOURCE INSPECTION RECEIPT, **not** a built portable application, Windows QA or release.  
**Existing system:** GPOS Production Cycle / Download Manager Option C. No new factory or authority.

## 1. MY ENGLISH — RESULT

The Owner's uploaded `GPOS Download Manager.rar` is **byte-identical** to the original `GPOS Download Manager.rar` audited October 25. Its archived C# project is labelled **v2.0 DEV** and includes all six source files. It contains a valid historical **v1.7 RELEASE QUALIFIED / SEALED** receipt (56/56 old checks), but the sealed v1.7 `.exe` is **absent** from the archive. The included `build_v16/v17-ui.exe` is a distinct, **unqualified** v2.0 DEV GUI candidate; do not relabel or silently promote it.

**Practical recommendation:** Treat v1.7 as the historical LKG release and this RAR as an authentic v2.0 DEV source donor. Preserve both identities. Use an isolated candidate if portability work is later authorized/admitted. The Owner's migration cleanup cannot yet delete either live D: folder.

## 2. DIRECTLY VERIFIED BY THIS INSPECTION

- Original archive (unchanged): `GPOS Download Manager.rar` — **126,684 bytes**, SHA-256 `cf3ae8968a624fb174dfb434cb2606eb3eca529ac62a24245ffb4b9aa84c56e0`.
- **44 archive entries** = 39 regular files and 5 directories; all regular files safely extracted read-only for analysis and SHA-256 verified; **373,398 extracted file bytes**.
- Six archived C# source files SHA-256 = **6/6 exact match** to Oct 25 `GPOS_DOWNLOAD_MANAGER_SOURCE_ADMISSION_AUDIT_2026-10-25.json`.
- `src/Program.cs` window title: **GPOS Download Manager v2.0 DEV**.
- Included `build_v16/v17-ui.exe`: **83,968 bytes**; SHA-256 `ff030916755f5849514ca460cd60c77b6cad8a257b9100937cc91c0e0c4fbc63`; has Windows PE headers and embeds v2.0 DEV title. **Not run** on Windows and not a sealed historical executable.
- v1.7 build receipt says historical 56/56 PASS, 81,920-byte `GPOS Download Manager v1.7.exe`, SHA-256 `2E2B8A67BBECBBA972A0130E54F99509504CB64C4CA54165DA105F48D873D8D8`. File **NOT PRESENT** in this RAR.
- v2.0 DEV final seal receipt says historical 60/60 PASS, 83,968-byte `v2-dev.exe`, SHA-256 `76916A9A4DE7EC71DAFAA7DC027F31574950C8118BFC3E3BE20B165F0A3B95F2`. File **NOT PRESENT** in this RAR.
- No C# compiler, Windows binary execution, GUI verification or actual HTTP download test was run in this environment. These remain **UNKNOWN / NOT RUN**, irrespective of historical receipts.

### Source SHA-256 (as inspected)

| Source file | SHA-256 | 25 Oct audit |
|---|---|---|
| `Program.cs` | `817f734277cc75e4d3f50f71745c083a54d6dc21feee605b0573b5cdc28df919` | MATCH |
| `DownloadEngine.cs` | `af659f5251a3438b5aef397fabc7ac0ff18ba5b11e296f178136d851638a24a1` | MATCH |
| `DownloadHistory.cs` | `90b257c96e2fce45a0ecc6a51744bbbde5d3e45c1b90b6bb4dde1ee1fa544a15` | MATCH |
| `DownloadQueue.cs` | `db12eab943da060bed18630409369a4b3d58bae5e7ae783dfae3f4cdc5710429` | MATCH |
| `PreviewService.cs` | `2a537b860b4bc3643511e2096a2d660ecad37747f3f5c2da409435cade827d4b` | MATCH |
| `AdvancedMediaAdapter.cs` | `7e57a8bab57b3262a79938d630cd3bad07555d16d88b36f6c7376e6fbe6aa7a1` | MATCH |

**Historical SHA allegation correction:** The October 31 earlier statement that `PreviewService.cs` had a 63-character SHA-256 was WRONG. Its historical SHA has 64 hexadecimal characters and exactly matches this archive. **No defect in this fingerprint.** Any prior kit claiming this hash is malformed must be corrected before reuse. No valid source hash was silently amended.

## 3. GENUINE PORTABILITY DEFECTS FOUND IN CODE

- `Program.cs` initializes queue persistence using `DownloadHistoryStore.DefaultStateDirectory`.
- `DownloadHistory.cs` defaults to `%LOCALAPPDATA%\GPOS\DownloadManager` and writes queue/history/receipts to host Windows user storage.
- `DownloadEngine.cs` defaults downloads to the host user's `Downloads\GPOS Downloads`.
- `AdvancedMediaAdapter.cs` independently defaults advanced-media downloads to that host Downloads location.
- The advanced-media tool finder checks fixed `C:\GPOS\Tools\...`, a side-by-side `tools/` folder and PATH; optional yt-dlp/FFmpeg/ffprobe are **not present** in this archive.
- `build_v16/build_v2.cmd` and `build_v17.cmd` hard-code old `C:\GPOS\Projects\GPOS Download Manager\src` and output into the archived `build_v16` path. **Do not run unchanged.** Their compiler references do not explicitly include `System.Web.Extensions.dll`, which multiple sources require.
- Source uses .NET Framework WinForms + WPF media preview; a portable EXE can still require supported .NET Framework components installed on the host. **Portable != wholly self-contained**.
- Queue/history writes currently use a write-temp, delete-original, rename flow; USB removal/crash during this gap can risk data loss. A portable variant needs atomicity/backup safety assessment on the actual USB filesystem.

### Proposed smallest isolated portability delta (NOT IMPLEMENTED)

1. Preserve the v2.0 DEV original unchanged and identify desired source branch against current D: before selection.
2. Isolated candidate: central portable-path policy. Put working state/receipts/queue and downloaded files in explicit directories beside the EXE (or user-selected destination), not silently in host user folders.
3. Preserve optional tool behavior, but show truthfully whether side-by-side yt-dlp/FFmpeg/ffprobe dependencies are actually present and permitted.
4. Correct the build road to use the candidate's relative paths, explicit framework references including `System.Web.Extensions`, version-specific new output, and no-overwrite source boundaries.
5. Verify supported Windows launcher behavior, meaningful offline fixtures, actual transfer+restart, path safety, portable state persistence and absence of unwanted host writes. Separate permission and Owner gates apply to later USB copying/release.

## 4. COMMAND AND CREW RECEIPT

- **AUSWEISE / Dobby:** original RAR SHA, archive member count, source 6/6 and included EXE SHA actually computed. **FIRED method, not autonomous worker.**
- **FOG OF WAR / Ray / STALE BREAD:** v1.7 receipt is history; exact current D: copy and actual working state still UNKNOWN.
- **PANDORA'S BOX / Tom:** preserve original v1.7/LKG receipts, source, tests, signing/backup boundaries; deleting/moving real D: folders remains HOLD.
- **FLYPAPER / Jerry:** rejected v1.7-v2.0 version conflation and corrected false historical hash complaint. **FIRED method.**
- **Marge/Jenny/Mario:** Option C design remains frozen as previously approved; portable paths and .NET dependency handoffs identified in source. No visual producer or runtime adapter executed.
- **FAIRIES / DONKEY / HOMER / SPIKE:** NOT FIRED; no qualified actual Windows build, independent full test, field acceptance or release claim performed.
- **Marusya:** this new local checkpoint file; no canonical shelf or connected cloud edits.

## 5. STAGE / OWNER HANDOFF

- **P0: archived source identification** — GREEN (six sources + history + provenance).
- **P0: current Grandpa D: source/working LKG comparison** — YELLOW / UNKNOWN; live disk not inspected. A read-only approved source inventory or field evidence remains the first physical input when needed.
- **v2.0 portable production milestones** — **0/8 verified** in this newly proposed production run; archive admission is only one part of milestone 1.
- **BUILD / RELEASE / CLEANUP** — PURPLE HOLD pending applicable explicit authorization / physical proof; original RAR untouched.
- **NEXT owner-dependent evidence:** either locate exact original v1.7 SEALED EXE and compare with its receipt SHA, or supply the existing one-click P0 scanner JSON for current D: sources; no privilege bypass or destructive step.

## 🦴 BONE WATCH / MINING FINDINGS

Reusable candidates for existing appraisal: (1) a sealed v1.7 receipt in a v2.0 DEV archive does not turn its source or included EXE into v1.7; (2) portability requires host-state and data-location verification, not just copying an EXE; (3) source SHA-format claims must be checked against actual bytes before diagnosis. No new Bone IDs or XP.
