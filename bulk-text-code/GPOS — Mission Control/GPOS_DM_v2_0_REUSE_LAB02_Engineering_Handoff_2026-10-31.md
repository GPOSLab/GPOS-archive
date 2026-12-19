# GPOS Download Manager v2.0 — LAB02 isolated development and field handoff

**Date:** 2026-10-31 (Toronto)  
**Mission:** Continue Owner-authorized v2.0 development with reusable-engine architecture from the beginning. Existing project, not a new factory.  
**Authority:** Owner → GPOS → existing Download Manager.  
**Status:** 🟢 local LAB02 source QA 33/33, 🟢 intentional source-negative control rejected 1/1, 🟡 C# native compilation NOT RUN, 🟣 app release / migration cleanup / phone / USB operations HOLD.

## My English

The archived download engine is still our source donor. LAB01's initial portable v2.0 architecture had a dangerous hole: any path within the portable application root counted as an allowed download target, including its own `Data/` queue/history folder. LAB02 limits payloads to `Downloads/` or approved descendants, rejects detected redirected directories, refuses partial/corrupted job histories, and replaces the old potentially destructive regression-harness setup. It also creates a double-click Windows compile-and-offline-test gate so the Owner doesn't need a long CMD recipe.

## Protected originals / sources

- `GPOS Download Manager.rar` SHA256 `cf3ae8968a624fb174dfb434cb2606eb3eca529ac62a24245ffb4b9aa84c56e0`; preserved.
- LAB01 candidate preserved at its original path. Only a distinct LAB02 source copy was modified.
- v1.7 historically sealed 56/56 and v2.0 DEV historically 60/60; these are NOT present-day Windows acceptance.
- Six-source original archive admission 6/6; current Grandpa D: source lineage UNKNOWN (FOG OF WAR).
- Option C approved UI remains protected; LAB02 has not done a visual transplant.

## Changed in LAB02

1. Core `DownloadWorkspace.ResolveDestination()` now restricts downloaded files to `Downloads` (or descendants), not all of root; blocks `Data`, `tools`, siblings, traversal and detected junction/reparse routes.
2. `DownloadQueue.Load()` rejects malformed/duplicate jobs and JSON `null` instead of silently discarding records. Serializes/mutates under one in-process lock to reduce GUI/worker races; NOT a multi-process DB.
3. `DownloadHistoryStore.Load()` rejects malformed `null`/record values.
4. Resume-queue handler captures the browser-session text from the GUI before the background worker accesses it.
5. Save failure before first download removes the unstarted batch from memory and stops, instead of leaving ghost queue entries.
6. The original engine regression harness no longer deletes an existing sandbox recursively. It requires a distinct, explicit path within the field-kit folder, and is **compiled only** by the one-click gate (server for the full historical suite is not automatically started).
7. New `GPOS_DM_Offline_Integration.cs` tests core consumer on a local `TcpListener(IPAddress.Loopback,0)` fixture, SHA-256 equality, basic destination/queue/history negative cases, and a truly independent compiled process consuming `GPOS.DownloadCore.dll`.
8. `BUILD_WINDOWS_README_FIRST.cmd` compiles the DLL, independent console consumer, offline harness, archived engine regression harness and WinForms GUI into a separate LAB02 output. Compiler references have bounded Framework/GAC/Reference Assembly fallback checks. No original build script is executed.
9. `RUN_ONCE_WINDOWS_QUALIFY.cmd` invokes the isolated build and local integration test, writes a one-time TXT report and opens it in Notepad. It refuses to overwrite a prior test receipt or LAB02 output; no admin/PowerShell/Internet needed.

## Actual evidence generated in this assistant environment

- `python3 qa/test_lab02_source.py`: **33/33 PASS** source-contract, original RAR fingerprint and lexical bracket assertions. Script+full output included in ZIP.
- Negative control: intentionally weakened destination boundary in disposable copy; static guard refused with exit code 1 and expected test failure. Exact record included.
- No available local C# compiler or .NET runtime; package-manager/network access cannot be used in this environment. C# source was **NOT COMPILED** and no download-test code was executed. Windows 10 `.exe` v2.0 has **NOT BEEN CREATED HERE**.
- No native Fairy/TOOL006 worker dispatched; manual retrieval, C# source editing, Python checks and local zip packaging are actual operations. Full One Team cross-chat auto-dispatch still unproven.
- No Grandpa access, files changed on D:, phone, Kingston, signing, apps, GitHub, Supabase, Google Drive or third-party cloud actions.

## Real next Owner/Grandpa gate

Extract the candidate source ZIP to a **new empty** normal Windows folder (NOT the original GPOS project, NOT Kingston during an unverified full USB test). Double-click `RUN_ONCE_WINDOWS_QUALIFY.cmd` as a normal user once. Attach its `FIELD_GATE_LAB02_RESULT.txt` to this project. It will attempt to compile and run **local-only** tests without actual internet downloading. Stop if Windows warns/blocks the unsigned script; no bypass or administrator prompt. Do not rerun unchanged or delete failed evidence. Note that this is a field test only, not the release gate.

After those receipts, resolve D: live-source currentness, actual Windows GUI Option C display, real permitted downloads, long/interrupt handling, queue/history, secure redirect policy, portable USB drive-letter and exFAT crash conditions, second machine, proper checks and eventual Spike/Owner release. ChatGPT/Android integration remains future adapter work, not included in v2.0 runtime claim.

## Mission heartbeat and two opinions

**0/8 official production milestones certified**: historical archived source verification and LAB02 source checks are distinct from the current live D: admission/build/field steps.  
**GPOS:** 🟢 LAB02 safety improvements evidenced at source; 🟠 missing native compiler and live D: identity; 🟣 v2 production/release HOLD.  
**DM:** Agrees; isolated source improvement is practical but cannot be called finished until genuine Windows runtime and independent second-consumer tests pass.

## Routing, one-team results and unused machinery

- Gertruda/Dobby + AUSWEISE/CELLAR: preserved original donor and source hashes; original RAR not modified.
- Jerry/MOUSE HOLE + NDT: caught Data-vs-Downloads seam and the test harness's unexpected recursive deletion; repaired candidate source.
- Jenny/Mario: kept one core and two potential consumers; introduced explicit offline consumer test and Windows build contract.
- FOG OF WAR/STALE BREAD: recorded current Grandpa D: and Windows functionality UNKNOWN; no fake green.
- Tom/PANDORA: held original/deletion/remote/credentials/unsafe path operations; source-level mitigations explicitly unproven at runtime.
- Donkey: local static 33/33 and tamper negative test; actual independent C# runtime QA **NOT FIRED**.
- Fairies: Source/Evidence/Archive/Delivery method fit considered; independent Fairy worker **NOT FIRED**. No new supervisor/department claimed.
- Chef/PUMPKIN: kept one bounded candidate and no infinite retesting; reusable-engine method already established in existing GPOS.
- Karren/Farnsworth: required next proof layers documented; no formal independent acceptance.
- Spike/TASTE THE BATCH: final product release **HOLD**, actual field not executed.
- Marusya: source/limits/handoff recorded here; this file is a new isolated artifact, NOT automatically synced into the Download Manager's canonical GPOS home.

### 🦴 BONE WATCH / MINING FINDINGS

Candidate 1 (for existing dedupe/appraisal): portable download destinations must exclude the app's own state, tool and executable directories even if they share the same USB root.  
Candidate 2: tests that delete their destination on startup can destroy migrated files; use new-only sandboxes.  
Candidate 3: a reusable library requires a real second consumer and negative path tests, not only two source-level class references.  
No invented Bone or XP.
