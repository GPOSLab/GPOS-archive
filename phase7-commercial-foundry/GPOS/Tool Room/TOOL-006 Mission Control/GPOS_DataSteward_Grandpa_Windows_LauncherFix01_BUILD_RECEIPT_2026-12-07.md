# Data Steward — Grandpa Windows LauncherFix01 build receipt

**Date:** 2026-12-07 (Toronto)  
**Home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`

## My English — what changed
The first Windows package failed before Data Steward ran because its CMD file launched a PowerShell script, and Grandpa's current policy blocks PowerShell scripts. The corrected package replaces only that launcher method. A small standalone Windows helper now performs the checks directly. It does not change the Data Steward engine or protected FIX019.

## Source and artifact custody
- Previous candidate package preserved: SHA-256 `94657cc9dda0b15c03e64b0d1eeae7a9035012223baef04c56c97d19fc1c473e`.
- Protected FIX019 parent archive: SHA-256 `9fc0507579ce2f423fec490aad813ab20ccf4170b5ee3dbd5e870ae5e8975fa9`; 636,396 bytes; 53 members; CRC PASS.
- Candidate source ZIP: SHA-256 `367d428d39c334400ecc91c0c9398d00752fe1c6c530a9f18f494a78770713e0`; 702,723 bytes.
- Data Steward Windows candidate executable is unchanged: SHA-256 `7a0bb5cce2839a70bae1ad1d8ed13c91411e4a84783909b108a3b28c483954ba`; 4,171,264 bytes.
- Five-row / seven-column metadata fixture is unchanged: SHA-256 `618485a98d5c3a2c5e268c5136217f706611e5fcaa43985950c020f63e936699`.
- New helper: `GPOS_DataSteward_Windows_Check.exe`; PE32+ x86-64; 2,485,760 bytes; SHA-256 `ed35d16e5e39f47e1e8ab5a5fddd5be348a57f0c145017439947c8122695ade0`.
- Corrected package: `GPOS_DataSteward_Grandpa_Windows_Candidate_LauncherFix01_2026-12-07.zip`; 4,183,328 bytes; SHA-256 `db4c1b2c4620272614cf339192cbdd9f7efb4f37bb2b0abe1420b26557f78886`.

## Reused machinery / design
- Reused the existing Windows CMD-launcher pattern already present in the Data Steward source (`START_HERE_WINDOWS.cmd` / prior Windows test wrappers).
- The new helper is separate from the Data Steward engine, built with Go 1.23.2 and the standard library only.
- No `.ps1` file is included; no PowerShell command or policy change is used.
- Helper preflights the candidate executable, candidate source ZIP, fixture, embedded FIX019 parent ZIP and candidate manifest before it launches the candidate.
- It then checks version, correct-pin AUDITED, wrong-pin HOLD/exit 3, absence of review/summary files after wrong-pin HOLD, and unchanged input hash.
- It writes a PASS or FAIL JSON receipt and exact stdout/stderr files into a new `RESULTS-*` folder.

## Donkey practical proof — assistant-side execution
| Check | Result |
|---|---|
| Harness `go test -count=1 ./...` | PASS |
| Harness `go vet ./...` | PASS |
| Windows helper cross-build | PASS; PE32+ x86-64 |
| Linux integration rehearsal using the same harness source and actual Linux Data Steward candidate CLI | PASS |
| Correct-pin audit | AUDITED / PIN_MATCH; 5 rows x 7 columns; zero issues/review/changes |
| Wrong-pin audit | HOLD / PIN_MISMATCH; exit 3; zero rows/columns; no review/summary output |
| Input fixture | Same SHA-256 before and after both audit cases |
| Negative preflight: one-byte altered fixture | Rejected before candidate version execution; FAIL receipt written; input state correctly left unclaimed |
| Package ZIP CRC and file manifest hashes | PASS |
| `.ps1` file / PowerShell invocation in new package | None |

**Proof boundary:** The integration rehearsal ran on Linux against the Linux candidate CLI, with the helper source's executable hash pinned to that Linux binary for the rehearsal build. It validates the harness logic and candidate CLI contract, not Windows runtime behavior. The shipped helper is separately cross-compiled for Windows x64 and pins the exact Windows candidate executable hash.

## Actual Grandpa event
The previous launcher attempt is a historical **BLOCKED** result: PowerShell refused the `.ps1` file (`PSSecurityException / UnauthorizedAccess`). The Data Steward candidate was not run by that attempt. The new Windows-native test has **NOT RUN** yet.

## Open gates / restrictions
- No installation, replacement, live database access, customer/workplace data, C LIGHT change, or external release.
- Candidate engine protocol remains `DataSteward-RECOVERY03-FIX12-2026-11-23`; this is not FIX020.
- Full Windows regression, long-duration reliability, GUI, independent QA, Cletus first-look comprehension, customer-data handling and commercial release remain unqualified/HOLD.
- If Windows blocks the CMD file, helper or candidate, stop and report the exact message. Do not disable security, change execution policy, elevate or bypass.

## Next action
Owner extracts the corrected ZIP into a **new folder** separate from the old package and any installed Data Steward folder, double-clicks `RUN_MRO_WINDOWS_CHECK.cmd`, and returns the entire `RESULTS-*` folder or at minimum `WINDOWS_NATIVE_RECEIPT.json` plus both JSON reports. Only that actual Grandpa run can close the narrow Windows field-test gate.

## Opinions
- **GPOS:** GREEN corrected package and bounded Linux harness rehearsal; YELLOW Windows-native execution; PURPLE protected FIX019, C LIGHT, install/replacement and release.
- **DM:** agrees. The root cause was the launcher handoff, not a Data Steward engine failure. The correction is deliberately isolated and still awaits actual Windows execution.

## Continuity
- Previous package and launcher HOLD receipt remain preserved.
- This package supersedes only the previous PowerShell-dependent launch method.
- Existing Data Steward source candidate, FIX019, fixture, C LIGHT and prior receipts remain unchanged.
- No new Bone ID or XP.

## BONE WATCH / MINING FINDINGS
Reusable method candidate: on a Windows host with restrictive PowerShell policy, keep the launcher in the already-proven CMD lane and move verification into a separately built, hash-pinned helper rather than asking the Owner to weaken security. Existing methods reused; no new Bone or XP awarded.
