# GPOS DOWNLOAD MANAGER — WINDOWS v2.0
## OPTION C: CLASSIC WINDOWS + MODERN WORKBENCH
### Jenny technical transplant brief / Mission Control bounded production work package

**Work-order checkpoint:** 2026-10-09 (Owner-local)  
**Status:** Design direction OWNER APPROVED; technical build **HOLD until qualified road/current source admission**.  
**This file is a production brief, not executable source, a newly built `.exe`, or a runtime-test receipt.**  
**Authority:** Owner → GPOS Mission Control → existing GPOS Download Manager project.  
**Scope:** Existing Windows Download Manager; NOT Android Download Manager, Watchtower, Diablo II companion, CHA, or a new factory.

## 1. OWNER DECISIONS / CURRENT

- Produce a genuine Windows executable named **GPOS Download Manager v2.0.exe** once qualified.
- Preserve historical v1.7 release baseline, v2.0 DEV source, originals, earlier design and all existing LKGs.
- Owner approved **Option C**: Windows 7-inspired desktop organization + restrained modern Workbench Ticket styling. Direction is frozen; pixel-level Windows implementation remains subject to real QA.
- Full materially applicable October 4 / October 8 / October 9 factory chain, with Grandma's temporary pacemaker, Homer TASTE THE BATCH, Team Karren, Farnsworth, Spike, Marusya and Bone Watch.
- No Canva, unnecessary remote desktop or shell carousel, paid subscriptions, administrator-rights workarounds, policy weakening, public exposure, deployment, or in-place source replacement.
- Apply T08 least privilege and T20 optimistic locking to shared/versioned writes where applicable.

## 2. EVIDENCE CLASSIFICATION (NOT INFERRED)

**Observed by read-only inspection of Grandpa, `DESKTOP-ERC405G`:**
- Existing Windows project folder: `C:\GPOS\Projects\STANDALONE\GPOS Download Manager` (historical script refers to pre-migration `C:\GPOS\Projects\GPOS Download Manager`).
- Six C# source files in `src`: `Program.cs`, `DownloadEngine.cs`, `DownloadQueue.cs`, `DownloadHistory.cs`, `PreviewService.cs`, `AdvancedMediaAdapter.cs`.
- Tests folder: `EngineTests.cs`, `MediaPreviewSmoke.cs`, `test_server.py`, `hls-segment.ts`, `tone.mp3`.
- `build_v16` contains `build_v2.cmd`, `build_v17.cmd`, `patch_v16.py`, `organizer_snippet.txt`. Earlier build receipts/checkpoints and `_legacy_scraps` also exist.
- `Program.cs` contains a WinForms `MainForm`, WPF media player preview, a 980x720 starting window, 760x600 minimum, and title `GPOS Download Manager v2.0 DEV`.
- UI code exposes URL analysis, browser-session selection (None/Edge/Chrome/Brave/Firefox), content categories/results, selected-item download, cancel, persistent-queue resume, image/audio preview controls, progress, open-file and open-folder actions.
- `DownloadHistoryStore` persists history and receipts under `%LOCALAPPDATA%\GPOS\DownloadManager`; downloads default to `%USERPROFILE%\Downloads\GPOS Downloads`.
- `build_v2.cmd` targets framework compiler `Framework64\v4.0.30319\csc.exe` and still references the pre-migration project path.
- Historical v1.7 `.exe` and v2 DEV `.exe` were **not present at their recorded `build_v16` file paths** during spot checks. This does not prove deletion elsewhere.

**Historical receipts, not repeated tests in this work order:**
- v1.7 sealed receipt, September 20 2026: 56 PASS / 0 FAIL, Owner UI acceptance documented; old binary SHA-256 `2E2B8A67BBECBBA972A0130E54F99509504CB64C4CA54165DA105F48D873D8D8`.
- v2.0 DEV Checkpoint 02, September 20 2026: 60 PASS / 0 FAIL historical suite; old DEV binary SHA-256 `76916A9A4DE7EC71DAFAA7DC027F31574950C8118BFC3E3BE20B165F0A3B95F2`; **development only, not release qualified**.
- October 4 prior Workbench Ticket Design RC1 is an approved historical visual direction; prototype geometry tests were **mobile profiles** and do not certify Windows layout or implementation.

**Unverified:** current source checksums, compiler dependencies at execution time, compilation, PE architecture, actual `.exe` launch, original screenshot matching, 100/125/150/200% DPI, real network download flow, security tests, actual Windows acceptance.

## 3. MARGE MASTER BRIEF — APPROVED OPTION C

**Appearance:** polished Windows 7-era desktop application, *not* a faithful 2009 skin nor a touchscreen phone layout. Use slim bevels/gradients sparingly, light work surface, navy structure, controlled orange signaling, readable labels and progress, no giant equal-weight button wall.

**Reusable historical Workbench Ticket tokens (guidance, not a replacement for Windows visual QA):**
- canvas `#F3EEE6`; surface `#FCF9F4`; navy `#16243B`; secondary ink `#2E3B51`;
- muted `#7A8391`; border `#D9D1C6`; signal orange `#F46A2C`; ready `#2FA66A`;
- destructive `#A93D2A`.

**Workflow:** `PASTE → ANALYZE → SELECT → DOWNLOAD → MANAGE`. Preserve function first, then upgrade presentation.

## 4. JENNY TECHNICAL LAYOUT BRIEF — WINDOWS DESKTOP

Baseline: resizable native desktop window, start approximately 1000x720 logical px; establish actual minimum dimensions only after measuring content. No hard-coded 360x800 mobile geometry. Layout containers must resize without clipping.

**Region A — Top toolbar:** compact application identity and key status; quiet help/about/settings only if backed by working handlers. Avoid wasted vertical space. Windows title bar remains accessible; close/minimize/restore behave normally.

**Region B — Analyze workstation:** URL text field (fills width), large `ANALYZE` action, safe input errors; browser-session combo as a clearly labeled secondary control. Keep keyboard Enter-to-analyze and focus flow.

**Region C — Results:** category selectors (All Useful, Photos, Video, Audio, Documents, Archives, Streams, Other; preserve existing category semantics), count, and a vertically expanding result grid. Columns for existing data `Type | Filename | Size | Content type | Quality/note`; long URL in accessible details/tooltip or scroll rather than permanently demanding a 500px visible column.

**Region D — Selection/action zone:** `SELECT VISIBLE`, `DOWNLOAD SELECTED` dominant only when selection exists, `PREVIEW`/`STOP PREVIEW` contextually enabled; preserve image/audio preview surface and feedback. Do not conceal relevant failure text.

**Region E — Current transfer and queue:** clear per-task state and progress indicator, bytes received/total if known, cancel with clear destructive affordance, `RESUME QUEUE` only when pending jobs exist. Surface download destination. Unknown total must display indeterminate progress, not an invented percentage.

**Region F — Footer/history:** current status/errors and destination path, buttons `OPEN FILE` and `OPEN FOLDER` only on valid completion. Executable-like downloads remain non-auto-executable. A history UI requires explicit integration/proof, not just existence of history classes.

**Interaction and accessibility acceptance:** usable at 100%, 125%, 150%, 200% Windows scaling; keyboard Tab/Shift+Tab/Enter/Escape, proper disablement and labels, resizing, minimum size, long filenames, slow server/unknown content length, no horizontal app-level scrolling, visible error messages, predictable focus and cancellation.

## 5. FUNCTION-TO-SCREEN TRUTH MAP

| Intended UI | Existing observed path | Decision |
|---|---|---|
| Paste/analyze URL | `AnalyzeButton_Click` → `engine.Analyze` | KEEP + restyle |
| Browser session | `SessionBox_SelectedIndexChanged` | KEEP/WRAP; preserve protections |
| Category filtering | `CategoryTab_Click`, `RefreshResults` | KEEP + restyle |
| Select visible | `SelectVisibleButton_Click` | KEEP |
| Download selected | `DownloadButton_Click` → `engine.Download` | KEEP; re-test queue/persistence integration |
| Cancel download | `CancelButton_Click` / `cancelRequested` | KEEP; test cleanup and state |
| Resume queue | `ResumeQueueButton_Click`, `DownloadQueue.PendingJobs()` | KEEP only for pending queue; **not proof of paused transfer resume** |
| Preview/stop | `PreviewButton_Click`, `StopPreview` | KEEP image/audio paths; test errors |
| Progress/bytes | `UpdateProgress(received,total)` | KEEP; reconcile indeterminate and determinate |
| Open file/folder | `OpenFileButton_Click`, `OpenFolderButton_Click` | KEEP; no executable auto-launch |
| Download history | `DownloadHistoryStore` exists | Existing storage; UI/ordinary download wiring needs verification |
| Live **PAUSE / RESUME** | **Not verified in inspected GUI** | NO WORKING BUTTON CLAIM until implemented/tested |
| Speed / ETA | **Not verified in inspected GUI** | DESIGN TARGET ONLY, not fabricated live readout |
| Download location picker | Engine destination support may exist | NOT APPROVED AS WORKING until code/UX proof |

## 6. TECHNICAL INSPECTION / PRESERVATION BEFORE BUILD

1. Verify exact current canonical folder and whether earlier path is a junction/alias; avoid writes through unknown aliases.
2. Dobby produce read-only source + relevant dependencies manifest (paths, file sizes, SHA-256, read timestamps, build-tool versions).
3. Verify current working source corresponds to intended v2.0 development checkpoint, including referenced-manifest resolver changes; labels alone are insufficient.
4. Preserve untouched originals and sealed LKG record; build in a separate versioned candidate folder (not `build_v16` and not the current `src`).
5. Read historical Windows compile script; resolve the old absolute `cd` without mutating originals. Confirm assembly reference availability. `DownloadHistory.cs`/`DownloadQueue.cs` use `System.Web.Script.Serialization`; explicitly check `System.Web.Extensions` reference in the qualifying build command rather than assuming compiler resolution.
6. Check `csc` and dependencies on Windows; determine actual target architecture, PE/CLR flags, .NET Framework runtime requirements and any external yt-dlp/FFmpeg requirements. Compiling with `Framework64` does not by itself prove the produced PE is x64-only.
7. Verify no background/admin permissions, system-policy changes, credential exfiltration, DRM bypass or external publishing are required.
8. Choose qualified existing build road; F1 prior auth bridge was HOLD and must be re-qualified if used; PPF's proven APK lane is NOT evidence of Windows .exe qualification. No fallback to retired GrandpaGate / prohibited RDC production path.
9. If shared/versioned library state is updated, apply T20 expected-version check before commit (or preserve new named file without overwriting the canonical one).

## 7. PRODUCTION IMPLEMENTATION SLICES (AFTER ADMISSION)

**Slice A — safe mechanical build proof:** independent v2.0 DEV source snapshot, isolated compiling (no UI restyle), actual PE identity, smoke Windows startup; STOP if this fails. The objective is to prove source and toolchain before mixing new UI.

**Slice B — Option C UI transplant:** retain engine/parser/queue classes; replace or wrap only presentation and state bindings, with whole-application data/state flow verified. Keep any unfinished planned controls disabled or absent.

**Slice C — functional maturation, only if needed/approved:** implement real active-transfer pause/resume, speed, ETA, robust queue/history exposure as separately testable tasks; do not pretend they were already present. Where an MVP cannot do these safely, mark unimplemented and obtain Owner decision before final v2.0 feature freeze.

**Slice D — release candidate:** independent `GPOS Download Manager v2.0.exe` artifact, dependencies/package, reproducible receipt and Windows run proof.

## 8. TEST MATRIX — ADMISSION + WINDOWS FLIGHT

- Build identity: original protected, separate candidate, command, exit status, exact SHA-256, PE headers, signature if any, release contents.
- Native startup: appropriate Windows system, launch and close; no PowerShell policy bypass/admin prompts; repeated start; no stale orphan process.
- Visual: Option C design match, no clipped controls, proper resizing and DPI tests, long filenames and error texts.
- Analyze: HTTP/HTTPS, direct file vs page, invalid URL, redirects, repeated analyze, category count/selection.
- Transfers: known-size, unknown-size, large, interrupted, sequential/multiple selection, progress bytes integrity, file SHA-256 match source fixture.
- Queue: restart persistence and pending-job resume, idempotence/duplicates, completed/failed/cancelled histories, no inadvertent re-execution.
- Pause/resume: include only if actually implemented; interrupted-transfer resume and HTTP Range semantics independently verified; distinguish this from queue resume.
- Preview: image/audio, unsupported media, oversized image, timeout, `STOP PREVIEW` and end-of-stream cleanup.
- File safety: path normalization/traversal, filename collisions, permission errors, disk full, cancellation partial-file cleanup, no executable auto-launch, unexpected content types.
- Browser sessions: permissions, profile access behavior, no credential values in app history/receipts, no DRM/auth bypass; external yt-dlp/FFmpeg fallback consistent with available dependencies.
- Threat/failure tests: malformed manifests, malicious filename/header, SSRF/local-network boundary where applicable, decompression/size guards if any, timeouts, stale stored queue data.
- User: Kirill first-use comprehension, Mayya evidence questions, Ned install/permission friction, Jerry micro seams, Kolobok precision, NDT propagation, Tom least privilege, adversarial Scammer/Angry Jury/Karren as applicable.
- Homer: real cooked executable launched on representative Windows, direct test transfer and file-open/folder postcondition verified; a source pass is insufficient.
- Team Karren: expected artifacts vs actual recorded artifacts and storage/expense; Farnsworth challenges test depth; Spike issues PASS / RESTRICT / HOLD with explicit conditions.

## 9. GRANDMA TEMPORARY PACEMAKER — PREPARED, NOT ARMED

Only arm for an admitted long build; denominator 8 independently evidenced milestones:
1. current source/road identified and hashes captured;
2. isolated baseline build/PE proof;
3. isolated Windows baseline startup smoke;
4. Option C functional UI transplant completed;
5. automated regressions/security and feature matrix completed;
6. representative Windows UI/runtime acceptance + Homer Taste the Batch;
7. Team Karren/Farnsworth/Spike completed;
8. Release Pack hashes, rollback, Marusya closeout.

Report `JOB | VERIFIED % | ACTIVE / DONE / HOLD | LAST VERIFIED | CURRENT/NEXT | BLOCKER` after verified milestones only. A completed design brief is NOT 12.5% of an unstarted build. Shaun investigates actual stalls, not routine milestones. Stop pacemaker on HOLD, DONE or handoff.

## 10. GATE RESULT / HANDOFF

- **Marge creative direction:** GREEN — Owner chose Option C.
- **Jenny brief:** GREEN — this bounded mapping/specification exists.
- **Ray source identity:** GREEN for C# WinForms project family; YELLOW for exact current hashes/compile consistency.
- **Dobby live inventory:** YELLOW — files and historical receipts inspected; full SHA-256 source manifest pending.
- **UI Forge Windows proof:** HOLD — past evidence covers mobile prototype route geometry, not Windows native UI.
- **Technical production build road:** HOLD — current qualified write/build execution path not yet proved for this project. F1 auth may be disabled; PPF previously qualified for Android, not automatically Windows.
- **Windows executable:** NOT CREATED in this work order.
- **Homer runtime taste:** NOT FIRED — no release candidate exists.
- **Spike:** NOT FIRED — no release claim for final acceptance.
- **Marusya delta:** Owner approved Option C; source preservation and design/technical constraints recorded; next exact action is qualify bounded Windows build/source-hash road, then isolated baseline compilation proof.

### Source records cited by name (for provenance)
- `GPOS_DOWNLOAD_MANAGER_SOURCE_SURGERY_PLAN_CURRENT.md` (2026-10-04).
- `GPOS_DOWNLOAD_MANAGER_DESIGN_RC1_TRANSPLANT_SPEC.md` (2026-10-04).
- `GPOS_DOWNLOAD_MANAGER_PRODUCTION_TEST_01_CHECKPOINT_2026-10-04_v2.md`.
- `GPOS_DOWNLOAD_MANAGER_65PCT_TOPOLOGY_CORRECTION_2026-10-04.md`.
- `GPOS_PRODUCTION_CYCLE_CURRENT_2026-10-04_APPROVED_2026-10-09.md` and Grandma-corrected addendum.
- `GPOS_CREW_RUNTIME_LOCK_CURRENT.md`; `GPOS_GAME_MANUAL_LIVING_CURRENT.md` (October 8 Mission Control SOP).
- Grandpa read-only inspection from this chat's prior work; no new independent launch/build claims.

### BONE WATCH / MINING FINDINGS
- **Candidate (not promoted):** *Visual feature parity must be checked against actual event handlers and transfer-state semantics.* Specifically, `RESUME QUEUE` cannot be relabeled as an active-transfer Pause/Resume control.
- **Candidate (not promoted):** *A migrated old-path Windows build script must be re-based/re-qualified in isolation without overwriting the LKG.*
- **Candidate (not promoted):** *A qualified Android packaging road is not proof of a Windows executable production lane.*
- **No XP awarded.**
