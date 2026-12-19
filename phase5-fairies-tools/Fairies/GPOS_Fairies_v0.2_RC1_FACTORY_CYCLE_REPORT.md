# GPOS Fairies v0.2 RC1 — Production Factory Checkpoint

**Type:** Actual Windows executable candidate, not a mockup/image.
**Date:** 2026-10-10
**State:** Build and offline QA PASS. Windows runtime acceptance HOLD. Release NOT approved.
**Origin:** Preserved v0.1 RC1 Fairy registry, preview and legacy Python Source Ferry engine.

## Owner intent and design control
- Owner explicitly requested building the application using the existing complete GPOS Production Factory, not generating an image.
- Keep the warm neutral, navy/orange **GPOS Fairies Workshop** interface already liked by Owner. No new image generation.
- First smallest executable slice: Source Fairy. Others locked.
- Preserve v0.1 source and previous project records, never change Grandpa and never use RDC.
- No subscription, cloud dependency or extra paid service.

## Implemented actual software
- A native 64-bit Windows PE executable compiled from Go 1.23.2 standard library, CGI-free, 5.9 MB, with embedded workshop UI and registry.
- Local server listening on OS-assigned `127.0.0.1` port, random session token, same-origin/host checks and no CORS allowance. Default browser launches through native Windows URL handler; no remote listener.
- Working actions: Inspect adapter, Validate selected existing source files, Create ZIP after explicit authorization checkbox, Verify ZIP. Controlled limits match prior Source Ferry schema and manifest contract.
- Other Fairies are visible as locked concepts and have no execution handlers.
- Existing Source Ferry Python code preserved unchanged separately; the Go implementation is a new independently tested port, not evidence of Windows field equivalence.

## Production Cycle — evidence-bound 15-stage ledger
| Stage | Responsible GPOS lens | Result | Proof/boundary |
|---|---|---|---|
| 01 Owner intent | Owner | FIRED | Explicit build application instruction; visual mistake corrected |
| 02 Marge master brief | Design synthesis | FIRED | Reused Owner-liked existing workshop layout; no new illustration |
| 03 Smallest production slice | Mission Control | FIRED | Source Fairy only, all other Fairies locked |
| 04 Jenny technical brief | Architecture | FIRED | Go standard library Windows binary; embedded UI; bounded local HTTP actions |
| 05 Specialists preflight | Tom / Gertruda / Ray methods | FIRED | Previous v0.1 inspected; no RDC; source engine preserved; no elevated authority |
| 06 UFO provenance & artifacts | Dobby / UFO method | FIRED | Source, legacy engine, adapter and test receipts packaged; hashes in SHA256SUMS |
| 07 Marge final cut | Owner visual direction | FIRED in scope | Existing approved clean Workshop style kept; functional section added, no claim that Owner reviewed final running UI |
| 08 Jenny final technical order | Engineering | FIRED | Fixed actions inspect/validate/export/verify; no generic shell |
| 09 Producers integration | Dobby / Mario methods | FIRED | Genuine Windows x64 GUI PE compiled; reproducible build hash |
| 10 Character QA & Homer | Jerry / Kirill / Mayya / Ned / Homer lenses | PARTIAL / HOLD | Go tests, Python regression, Linux app HTTP filesystem E2E pass; browser navigation blocked by environment; no Windows GUI Homer run |
| 11 Team Karren | Records/counts/cost | FIRED | 27 Go tests; 31 legacy Python tests; 13 API/related assertions; no paid provider |
| 12 Professor Farnsworth | QA-of-QA | PARTIAL | Independent Python verifier accepted Go ZIP; separate 64-bit PE header verified; real Windows audit pending |
| 13 Spike | Release authority | HOLD | No actual Windows startup/runtime evidence. No green release. |
| 14 Release pack | Packaging | RESTRICTED | Source and Windows **candidate** archives only; no signed or installed release |
| 15 Marusya | Checkpoint/continuity | FIRED for candidate | Artifacts and exact states registered under existing `/GPOS/Tool Room/GPOS Fairies/` |

**Crew FIRED convention:** the names identify GPOS review methods in this record; this work was executed by the assistant/tools, not independent human testers or autonomous specialists.

## Technical QA evidence
- Go unit/API tests: 27/27 PASS; `go vet` and Go race test PASS.
- Existing Python v0.1 family/source tests: 31/31 PASS, preserved unchanged.
- Actual compiled Linux-port binary exercised via authenticated loopback and real temporary source files. Real ZIP was created/verified, second export did not overwrite, original hash unchanged.
- Original Python `verify()` independently accepted ZIP created by Go implementation.
- JS parse: `node --check` PASS.
- Windows executable: verified `MZ/PE`, machine x86-64, PE32+, Subsystem=Windows GUI. Rebuilt twice with identical binary hash.
- Browser-navigation acceptance: NOT TESTED successfully. Chromium reported `ERR_BLOCKED_BY_ADMINISTRATOR` for both loopback URL and file URL; did NOT bypass the environment restriction. Functional API E2E is not equivalent to a user-visible GUI test.
- No actual Windows OS run, installation, antivirus scan, signing, Owner handoff, Android build or network delivery performed.

## Grandma temporary milestone status
`GPOS FAIRIES v0.2 | VERIFIED: CODE/BUILD/OFFLINE QA COMPLETE, WINDOWS ACCEPTANCE HOLD | LAST: executable/hash and tests | NEXT: authorized Windows test | BLOCKER: no qualified Windows runtime acceptance path`.
No background pacemaker or automatic ongoing monitoring is running.

## Bone Watch
Reusable: Source-export handlers can be ported into self-contained Windows binaries while keeping the prior manifest format, preserving predecessor code and requiring independent cross-engine verification. Candidate Bone only, no promotion to Core and no new Tool Room number.

## Next gate
Complete real Windows launch and synthetic end-to-end user-facing test. Only then Homer/Spike may release; delivery to an existing Windows GPOS folder is a separate authorized operation. Windows build success is not Windows-good proof.
