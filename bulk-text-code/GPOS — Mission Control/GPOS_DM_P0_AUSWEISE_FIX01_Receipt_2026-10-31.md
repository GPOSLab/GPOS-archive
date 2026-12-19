# GPOS DM P0 AUSWEISE — FIX01 QA/Source Receipt
**Date:** October 31, 2026; **status:** 🟢 local source tests, 🟡 Windows field unverified; 🟣 no build, source mutation or cleanup authorization.

## Root cause
Original October 25 source SHA-256 for `src/PreviewService.cs` was correct: `2a537b860b4bc3643511e2096a2d660ecad37747f3f5c2da409435cade827d4b` (64 hex). The initial P0 scanner `main.go` copied it as 63 hex by omitting the final `b`; its unit test codified that typo, making its earlier claimed 3/3 PASS impossible under the preserved code. The incorrect previous field-gate memo also blamed the historic audit. That claim is **SUPERSEDED/RETRACTED**.

## Minimal repair
Isolated candidate source copy; changed only one reference digest suffix, changed one assertion from expecting 1 malformed digest to requiring six valid digests and checking exact PreviewService value; changed tool report version `v0.1` → `v0.1.1`. Original scanner source, EXE, source RAR, C# originals not modified.

## Actual checks
- `go test -count=1 -v ./...`: **3/3 PASS** after repair (initial attempt failed, not hidden).
- `go vet ./...`: **PASS**.
- Direct independent comparison against all six actual C# archive files: **6/6 SHA-256 exact MATCH**.
- Cross-compiled Windows GUI PE32+ x86-64, size **2,116,608 bytes**, SHA-256 `26aa28126586d316d5ea845e6fc3eeff5b9d6be34a6e361ccd309b47a7acfa8d`.
- Native execution on Grandpa: **NOT RUN**. No claimed field PASS.

## Next field gate
When needed, Owner runs FIX01 scanner as normal user and provides its local JSON. No privilege bypass. The report can distinguish D: versions without opening or executing unqualified archived Download Manager binaries. Do not use v0.1 scanner's source verdict for PreviewService.cs.

## 🦴 BONE WATCH
Real finding candidate: a source-audit tool can itself silently corrupt a correct historical reference and encode that error into its own tests. Validate original bytes, tool fixture, and unit-test expectations against each other before calling verification GREEN. No XP or new Bone issued.
