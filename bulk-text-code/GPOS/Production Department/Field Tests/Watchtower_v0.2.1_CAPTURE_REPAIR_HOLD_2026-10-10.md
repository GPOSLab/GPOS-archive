# GPOS WATCHTOWER v0.2.1 — CAPTURE REPAIR FACTORY RECEIPT

**Status:** 🔴 RELEASE HOLD — no Windows functional capture proof for repaired EXE.
**Owner authorized:** GO for scoped capture repair and Dirty Thirteen.
**Preserved original:** v0.2 native EXE SHA-256 `e4acacf453773419304a14565a69c14e947bdd092d74d3004f9cac53389e8ba1`.
**Target:** Windows 10 64-bit, read-only/local observer; no RDC, no PowerShell policy changes, no game input or memory reads.

## Defect
The real Grandpa v0.2 test targeting Notepad showed `STOPPED / CAPTURE ERROR: GetDIBits failed`, frames 0.
Therefore v0.2 functional-release claim FAIL despite successful Windows GUI launch and prior offline tests.

## Surgical delta
`GetDIBits` capture path replaced with top-down 32-bit `CreateDIBSection` direct pixels, `BitBlt`, Windows `RtlMoveMemory` to Go-owned buffer, BGRA-to-RGBA PNG encoder. GDI lifecycle and bounds remain guarded. Main window shows v0.2.1.

## Tests executed here — evidenced results
- Original Windows screenshot failure: **FAIL** (Owner image, on v0.2 only).
- Existing `capturelog` tests: **6/6 PASS on Linux**.
- New `raster` tests: **4/4 PASS on Linux**, covering pixel colors, top-down ordering, alpha, invalid bounds/buffers, determinism.
- Go race-enabled unit tests: **PASS on Linux**.
- Windows Go test suite: **COMPILED ONLY**; no Windows-host execution.
- Windows-targeted `go vet`: **PASS**.
- Win64 GUI `WATCHTOWER.exe` cross compilation: **PASS**.
- Independent static audit: **13/13 PASS** (does NOT exercise Windows API).
- v0.2.1 actual Windows launch/capture: **NOT TESTED / HOLD**.

## Dirty Thirteen release acceptance ledger
| Area | Result |
|---|---|
| 01 Win launch no admin | HOLD: v0.2.1 not launched |
| 02 Window selection | HOLD: new build not run |
| 03 First valid Notepad PNG | HOLD: runtime not run |
| 04 Captured PNG matches pixels | HOLD: runtime not run |
| 05 Consecutive frames | HOLD: runtime not run |
| 06 Foreground pause | HOLD: runtime not run |
| 07 Close/minimize | HOLD: runtime not run |
| 08 STOP | HOLD: runtime UI not run; session closure unit tests PASS |
| 09 EMERGENCY STOP | HOLD: runtime UI not run |
| 10 MARK MOMENT / event log | HOLD: runtime UI not run; log unit tests PASS |
| 11 Retention/disk/partial writes | PARTIAL: retention/log portable tests PASS; disk error runtime needed |
| 12 Multi-size/DPI/GDI edge cases | PARTIAL: raster validation PASS; native Windows capture tests compiled only |
| 13 Diablo II 1.14d/no input/no network | HOLD: game not run; read-only source guards PASS |

## QA characters and gates
- **Jenny / Dobby:** isolated source build, candidate identity and sha. FIRED.
- **Jerry / NDT / Tom:** reviewed capture and safety paths and test gaps. Method simulation only, not independent human execution.
- **Kirill / Mayya / Ned:** Windows first-use acceptance NOT FIRED; cannot simulate actual human tester evidence.
- **Homer TASTE THE BATCH:** functional Windows test NOT FIRED.
- **Team Karren:** offline counts, source identity, package review only.
- **Farnsworth:** offline checks explicitly rejected as sufficient for runtime acceptance.
- **Spike:** 🔴 HOLD — no delivery as working binary.
- **Grandma Temporary Pacemaker:** milestone evidence reported, not a background worker.

## Exact next gate
Run both `TestWindowsNativeDIBSectionBitBltPixelReadback` and
`TestWindowsActualWindowCapturePNG` on a qualified Windows GUI environment,
then run the 13 acceptance areas with real screenshots/logs and no permission elevation.
Release only if the required native tests pass; preserve v0.2 unchanged.

## Bone Watch
Windows GDI API usage can compile correctly and still fail on real Windows. For future
Win32 products, a native runtime test is non-negotiable before a working-release claim.
