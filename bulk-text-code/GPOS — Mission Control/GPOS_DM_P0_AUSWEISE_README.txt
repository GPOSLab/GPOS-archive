GPOS — Download Manager P0 / SOURCE AUSWEISE v0.1
31 October 2026 — READ-ONLY DIAGNOSTIC CANDIDATE

WHAT THIS DOES
One-click, locally running Windows 10 x64 scanner.
Scans ONLY these four candidate Download Manager locations if present:
  D:\GPOS\Projects\GPOS Download Manager
  D:\GPOS\Projects\STANDALONE\GPOS Download Manager
  C:\GPOS\Projects\STANDALONE\GPOS Download Manager
  C:\GPOS\Projects\GPOS Download Manager
Plus immediate child folder NAMES (not file contents) of:
  D:\GPOS\Projects
  D:\GPOS\Projects\STANDALONE

Hashes bounded eligible source/build files (64 MiB/file, 512 MiB/root); caps listing at 4000 files/root.
Does NOT follow symlinks/junctions, delete, rename, modify source, build the Download Manager,
access USB E:, contact a network/cloud, request admin rights, or inspect browser credentials.

HOW TO RUN (WHEN YOU CHOOSE)
1. Download GPOS_DM_P0_AUSWEISE_READONLY_Win10_x64.exe to Grandpa's Downloads.
2. Double-click. Do not run as Administrator. Windows may warn about an unsigned app;
   if Windows security BLOCKS execution, STOP and report the warning. Do not bypass security.
3. A report GPOS_DM_AUSWEISE_READ_ONLY_*.json is written to a local Desktop folder,
   otherwise local Downloads, otherwise the system temp folder (never OneDrive by explicit path).
4. Notepad opens the JSON, and a message displays the report's exact path.
5. Review filenames/paths for privacy, then attach the JSON report to the GPOS chat.
   DO NOT paste the entire report into chat; attach the file.

VALIDATION IN CHAT ENVIRONMENT
- 3/3 synthetic/offline unit tests PASS; Go vet PASS.
- Windows x64 PE GUI build completed, no live Grandpa execution proof.
- October 25 PreviewService.cs reference hash has 63 characters and is INVALID;
  scanner labels it HISTORICAL_FINGERPRINT_INVALID_DO_NOT_COMPARE.
- No decision about duplicate deletion can be made from this report alone.

SCOPE / APPROVAL
This is one bounded collection tool for previously authorized read-only P0 source inspection.
Original app/source protected. No build, install, deletion, migration, cloud or partition actions.
