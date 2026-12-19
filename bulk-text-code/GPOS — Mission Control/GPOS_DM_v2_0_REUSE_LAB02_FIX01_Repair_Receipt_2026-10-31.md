# GPOS Download Manager v2.0 — Reusable Engine / LAB02 FIX01

**Date:** 2026-10-31, Toronto. **Mode:** isolated QA/build-road repair of existing LAB02. No canonical promotion, install, USB/Android changes, mass cleanup, signing or external network. Original Owner-uploaded `GPOS Download Manager.rar`, historical v1.7 LKG record, LAB01 and LAB02 are protected.

## Grandpa observed receipt — new evidence

The Owner's real Windows 10 Notepad field-report screenshot shows three successive C# compile operations progressed without visible error: `GPOS.DownloadCore.dll`, the independent second consumer and the offline local integration harness. The next stage, **compilation of the preserved original engine regression harness**, stopped with CS1061 at `qa/EngineTests_Original.cs` line 553 (`ParseCandidatesForTest`) and lines 620/626/643 (`BrowserSessionArgumentsForTest`). **GUI compilation, localhost transfer and actual second-process execution were not reached.** The screenshot is a partial log view; full report has not been supplied. These are REAL WINDOWS compiler observations, not a Linux source-test PASS or evidence of runtime use.

## Root cause — wrong test assembly boundary

Both named helper methods **exist** in `src/core/AdvancedMediaAdapter.cs`, but are correctly `internal` (not public). LAB02 built the original regression harness in a separate EXE while referencing `GPOS.DownloadCore.dll`; an EXE outside the core assembly cannot access these internal test hooks. C# error CS1061 in this context refers to inaccessible methods, **not absent source methods**. Exposing these hooks publicly just to satisfy QA would degrade the reusable public surface.

## FIX01 — exact change

`BUILD_WINDOWS_README_FIRST.cmd` now compiles the archived `EngineTests_Original.cs` **together with the same eight original `src/core/*.cs` sources in the separate regression EXE**, with the same System.Web.Extensions reference. Thus the `internal` members and tests occupy one assembly. The production `GPOS.DownloadCore.dll` continues as a separate library; `GPOS Core Consumer Smoke.exe` and `GPOS Offline Integration Test.exe` both continue to reference the actual shared library. No test assertion was disabled and the full GUI source remains unchanged.

`RUN_ONCE_WINDOWS_QUALIFY.cmd` reports into `FIELD_GATE_LAB02_FIX01_RESULT.txt` and outputs to a fresh `dist/LAB02_FIX01` directory, refusing to overwrite prior output/report. Source-level checks have been updated to understand that revised assembly boundary and run without a sibling LAB01 project directory. Historical source tests/manifests are retained under `provenance/`, clearly labeled as older context.

## Receipts and limits

- **11/11 C# source/test files byte-identical** to LAB02 in independent archive comparison (eight core sources, GUI, second consumer and original QA tests).
- **37/37 new source/contract checks PASS** on the isolated FIX01 candidate, including the precise `internal` test-hook and compiler-source-list assertions.
- **C# compilation NOT performed in the Linux sandbox.** FIX01 compile repair is strongly indicated by same-assembly accessibility semantics, but must pass Grandpa's real Windows compiler; further errors might surface afterward.
- **Runtime, queue/history behaviour, UI appearance, media/advanced modes, browser handling, USB portability and public internet downloads remain OPEN.** No v2.0 release claim.
- **Original RAR and LAB02 ZIP were not modified.** No action on Grandpa/Grandma/Kingston by this FIX01 creation.

## Exact next Owner boundary

Extract `GPOS_DM_v2_0_REUSE_LAB02_FIX01_Windows_Field_Kit.zip` to a **new empty folder** on Grandpa and double-click `RUN_ONCE_WINDOWS_QUALIFY.cmd` without administrator privileges. Attach `FIELD_GATE_LAB02_FIX01_RESULT.txt`; if Windows blocks it, stop and show the warning. Do not rerun the old failed LAB02 script, delete any previous test output, or treat this candidate as production ready.

## Command/crew checkpoint

- **FOG OF WAR / SHOW ME THE RECEIPT:** User's Windows screenshot establishes exact CS1061 and preceding compile-stage evidence; no fabricated completed tests.
- **AUSWEISE / STALE BREAD / GERTRUDA / DOBBY:** preserved original source, original QA, and earlier candidate identities; 11/11 byte comparison.
- **FLYPAPER / MARIO / JENNY:** misrouted internal test hook across DLL/EXE boundary corrected by adjusting only compiler composition.
- **JERRY / NDT / TOM / PANDORA:** avoid making test hooks public, bypassing Windows security, overwriting existing reports or altering protected originals.
- **DONKEY / HOMER / FARNSWORTH:** local checks only; real Windows regression, independent consumer runtime, and release checking still not FIRED.
- **FAIRIES:** no standalone Fairy worker invoked. Original Factory Stage/TOOL006 cross-chat automation still not field-proven.
- **MARUSYA:** LAB02 failed field compile gate; LAB02 FIX01 candidate prepared with real QA still OPEN. Official portable v2.0 remains not yet compiled/qualified end-to-end.

**GPOS OPINION:** 🟢 precise minimal repair prepared, 🟠 Windows build failed at regression harness, 🟣 release HOLD. **DM OPINION:** agree; preserve internal API and fix test assembly rather than weaken the production engine surface.

**🦴 BONE WATCH / MINING FINDINGS:** Candidate: shared-library test adapters using internal methods must be compiled into a friend/test source assembly or a precisely scoped test-visible boundary; recompiling exact sources in a test-only binary is viable when genuine DLL behavioural verification remains independent. Deduplicate/appraise later; no new Bone/XP.
