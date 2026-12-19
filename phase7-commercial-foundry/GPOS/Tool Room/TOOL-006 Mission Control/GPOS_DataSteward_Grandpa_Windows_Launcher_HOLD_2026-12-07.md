# Data Steward — Grandpa Windows launcher diagnostic
Date: 2026-12-07 (America/Toronto)
Home: existing `/GPOS/Tool Room/TOOL-006 Mission Control/` Data Steward workstream.
Type: additive field-attempt receipt; not replacement CURRENT, source change, install, or release.

## Actual observation
Owner ran the supplied isolated candidate package launcher `RUN_MRO_WINDOWS_CHECK.cmd` on Grandpa. The CMD wrapper invoked `powershell.exe -NoProfile -File "...RUN_MRO_WINDOWS_CHECK.ps1"`.

PowerShell returned `PSSecurityException`, `FullyQualifiedErrorId: UnauthorizedAccess`: the `RUN_MRO_WINDOWS_CHECK.ps1` file could not be loaded because running scripts are disabled on this system. The wrapper displayed `CHECK DID NOT PASS` and stopped. Screenshot supplied by Owner on 2026-12-07.

## Correct status
- Launcher attempt: BLOCKED by host PowerShell execution policy.
- Candidate executable: NOT RUN by this attempt; no application result.
- Windows native acceptance: NOT RUN / HOLD.
- No installation, database access, customer data, or input fixture processing occurred as part of this failed launcher attempt (no evidence of such activity).
- This is not evidence of a Data Steward engine defect.

## Safety / next action
The package README explicitly says to stop if Windows policy blocks the script and not to disable protection or bypass the warning. Do not change PowerShell execution policy, elevate privileges, or retry the same launcher unchanged. Preserve the extracted package and screenshot. Prepare a policy-compliant replacement test harness that preserves the same executable/source/fixture hash preflights, version check, correct-pin audit, wrong-pin HOLD check, input-unchanged check, and receipt generation without requiring execution of a `.ps1` file. That replacement requires a separately reviewed package and must not overwrite FIX019 or the already delivered candidate.

## Verdict
GPOS: ORANGE launcher-method seam; YELLOW application candidate remains untested; PURPLE protected baseline and release gates remain unchanged.
DM: agrees. The host policy worked as configured; the packaging method was not compatible with this machine's policy. Do not treat the wrapper's generic `CHECK DID NOT PASS` as an application FAIL.

Jerry: terminology corrected — blocked launcher, not failed application. Marusya: additive receipt only. No source changes, installation, release, Bone ID, or XP.
