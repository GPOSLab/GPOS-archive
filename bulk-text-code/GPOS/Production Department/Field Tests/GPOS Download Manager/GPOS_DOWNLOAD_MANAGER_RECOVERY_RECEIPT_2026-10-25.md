# GPOS Download Manager — Authentic source recovery receipt

Original: `GPOS Download Manager.rar` (owner-uploaded). Read-only extraction; no originals modified.

## Present
- 39 regular files, 6 original C# files in `src/`, `tests/EngineTests.cs`, Python local test server, build scripts, development receipts, legacy scraps, one GUI candidate EXE.
- Source identifies as **GPOS Download Manager v2.0 DEV**.
- Historical receipts claim v1.7 sealed 56/56 and v2.0 development 60/60. Those historical runtime tests were **not** rerun here.

## Independently checked in this recovery
- RAR5 extracted via libarchive, all member sizes checked; SHA-256 per file recorded.
- The **existing** GPOS v2 Watchtower-route `qa/source_preflight.py` checked all 6 original sources against newly computed manifest: **PASS**, source available and intact.
- Existing gate's self-tests: **3/3 PASS** (synthetic gate tests only).
- Windows compilation, Windows GUI and real file download: **NOT TESTED** in this environment (no C#/.NET build/runtime).

## Version caveat
- Included `build_v16/v17-ui.exe` is an **unqualified development candidate** (83,968 bytes). Its SHA-256 differs from both the historical v1.7 sealed executable and historical v2.0 DEV executable; it contains the `GPOS Download Manager v2.0 DEV` UI string. Do not present it as the sealed v1.7 release or a qualified v2.0 release.
- Neither receipt-named sealed EXE is in this RAR.
- No proof exists that this source is the latest working copy beyond the uploaded archive; update comparisons to newer records remain necessary.
- Owner-approved Option C v2.0 GUI freeze, retained separately in the GPOS Library, is **not proved implemented** by this source.

## Candidate build cautions
- Archived CMD scripts hard-code `C:\GPOS\Projects\GPOS Download Manager\src` and old build paths. Do not run unchanged on a new Windows installation.
- `DownloadQueue.cs`, `DownloadHistory.cs` and `AdvancedMediaAdapter.cs` use `System.Web.Script.Serialization`, but existing CMD does not reference `System.Web.Extensions.dll`. Isolated build needs compiler/reference validation.
- Advanced downloads optionally depend on yt-dlp, FFmpeg and ffprobe and require independent availability and runtime QA.

## Verdict
- **GREEN: original source recovered and source-hash gate passed.**
- **YELLOW: full Windows application and feature readiness not yet verified.**
- **PURPLE HOLD: release / installer / v2.0 Option C production signoff.**

Preserve the original RAR. This portable ZIP is an additional recovery copy, not a newly released application.
