# GPOS Download Manager v2.0 — LAB01 Reusable Engine Engineering Receipt

**Date:** 2026-10-31 (Toronto). **Mission:** Owner GO: redesign the genuine v2.0 **around reuse now**, not after a one-off release. **Level:** isolated source candidate only. No separate factory or new governing authority.

## My English / practical outcome
Recovered actual owner-supplied v2 DEV C# downloader (RAR intact), separated its existing downloader machinery into a future `GPOS.DownloadCore.dll`, kept the WinForms interface as its first consumer, added a second independent C# consumer, moved state/downloads beside the EXE in the candidate, corrected ordinary downloads failing to populate queue/history, and prevented serialized queue destinations from becoming stale when the USB drive letter changes. The entire package is SOURCE, **not a finished Windows executable** and not a legitimate v2.0 release.

## Source and artifacts
- Original RAR unchanged: SHA256 `cf3ae8968a624fb174dfb434cb2606eb3eca529ac62a24245ffb4b9aa84c56e0` (6/6 archived source fingerprints confirmed).
- Original historical v1.7 sealed 56/56 remains prior LKG **receipt only**, its actual EXE absent from this RAR; no current field runtime assertion.
- LAB01 candidate source ZIP: `GPOS_DM_v2_0_REUSE_LAB01_SOURCE_CANDIDATE.zip` (81558 bytes); SHA256 `e256ecb0a42a91817641b4ae085b056a420c7955ee4db4ef45f0ec9d103e2e19`. ZIP CRC and every member hash were reverified after packaging.
- The Windows build script compiles `GPOS.DownloadCore.dll`, `GPOS Download Manager v2.0 LAB01.exe`, `GPOS Core Consumer Smoke.exe`, and the preserved C# engine regression harness as distinct deliverables, **WHEN RUN ON AN APPROVED WINDOWS BUILD ROAD**.
- Existing approved Option C desktop design is retained as future finish target; this slice does **not** claim to implement the frozen full visual spec.

## Exactly what changed in candidate
1. `src/core/DownloadEngine.cs` = preserved actual algorithm plus configurable destination and adapter injection, no host Downloads default.
2. `src/core/DownloadService.cs` = `IGposDownloadService` interface and adapter the GUI and second consumer share.
3. `src/core/DownloadWorkspace.cs` = portable Data/Downloads paths, fail-closed writability checks and drive-letter-safe queue destination resolution. Legacy external absolute paths are refused.
4. `src/core/PortableStateFiles.cs` = backup-aware state saving/restoration, with explicit non-atomic fallback limitation on USB filesystems. Missing/corrupt queue isn't silently discarded on launch.
5. Original `DownloadQueue.cs` and `DownloadHistory.cs` use this state helper instead of delete-before-rename without recovery.
6. `src/windows/Program.cs` = shared library consumer; ordinary Download Selected jobs now enter the persistent queue and history, in contrast to archived DEV code.
7. Original media preview service is included in the shared DLL for Windows/.NET consumers; no visual redesign.
8. `src/consumer/GPOS_DM_CoreConsumer_Smoke.cs` = separate executable using the same `IGposDownloadService` and DLL once compiled. Its actual runtime remains NOT RUN.
9. `docs/reuse_contract_v0_1.json` and Owner-direction note = proposed future Android/Browser/ChatGPT interface, **not** working integrations.

## Local evidence and limitations
- Local 12/12 static source-and-contract tests PASS. Archived original 6/6 source hashes match manifest and RAR unchanged.
- `qa/test_server_original.py` and `qa/test_lab01_static.py` Python compilation PASS; C# files inspected structurally with lexical bracket balance.
- **NO C# compiler, .NET runtime or Windows execution host in this assistant container.** C# compilation, original 60/60 historical engine functional regression, new 2nd consumer execution, actual HTTP transfer, Win10 visual acceptance, USB-drive safety tests: **NOT RUN**. A build script is not a compile receipt.
- `ReadOnly P0` legacy D: source/currentness remains UNKNOWN until an authorized field inventory proves it. Uploaded archive is an authentic original development donor, not latest live D: automatically.
- Crash recovery on FAT/ExFAT, active-job cancel/restart, credentials/browser-session access, output SHA receipts, private-host SSRF and provider rights are later targeted QA/security gates. No claim of safe arbitrary internet/file connector fetching.
- Old EXE untouched; no installer, Windows services, network access, Dropbox, Google Drive, GitHub, phone, Grandpa, USB disk or source archive modifications.

## Commands and one-team results
- **RIGHT MEMORY / CELLAR / AUSWEISE / Gertruda/Dobby:** actual source extracted earlier; 6/6 hashes and current archive verified here.
- **FOG OF WAR / STALE BREAD / Jim/Ray:** current live D: and native build unverified, retained UNKNOWN.
- **PANDORA / Tom:** original source, other apps, protected v1.7 identity and filesystem modifications HOLD. Workspace containment implemented as source code but not runtime proven.
- **Jenny / Mario:** core, UI consumer, secondary consumer and platform contract source prepared; no genuine live worker/host for Android or ChatGPT.
- **Jerry:** two concrete source seams (ordinary queue omission, USB drive-letter absolute paths) addressed in candidate.
- **Donkey:** existing `qa/test_lab01_static.py` executed 12/12 source checks; no autonomous tester agent was run.
- **Fairies:** Source/Evidence/Archive/Delivery qualified methods considered; **NOT FIRED** as real workers in this mission.
- **Chef / PUMPKIN / FLYPAPER:** smallest standalone source candidate, no parallel factory, no repeated unqualified test campaign.
- **Karren/Farnsworth:** ZIP hash integrity verified; test depth still insufficient for product acceptance; no independent character-worker proof.
- **Spike / TASTE THE BATCH:** final product release explicitly HOLD.
- **Marusya:** local noncanonical candidate receipt; project authoritative home unchanged.

## Eight milestone heartbeat
`GPOS-DM-v2-REUSE | 0/8 certified production milestones | SOURCE LAB01 PREPARED | local 12/12 static checks | NEXT: authorized Windows compilation & actual runtime; live D: source admission unresolved | BLOCKER: Windows compile/runtime + live source currentness`

**OWNER TURN:** No immediate input needed during this source build. The next genuine Owner/device gate is approved isolated Windows build/field check or one read-only D: source report, rather than repeated screenshots/CMD work. Do not ship to Kingston as released software until Spike/release/Owner gates.

## 🦴 BONE WATCH / MINING FINDINGS
- Candidate: Every new GPOS application should identify its reusable engine/contract and platform adapters at first design; a proposed interface becomes *qualified reuse* only after a real second consumer PASS.
- Candidate: Portable queue destination must survive drive-letter changes and avoid hidden host-specific paths.
- Candidate: A v2 DEV feature described as persistent queue/history may omit the default UI path; verify every user path, not merely the queue-resume path.
No new Bone ID or XP claimed.
