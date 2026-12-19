# GPOS — USB Tester 0.2.0-RC1 | Windows native portable production checkpoint

**Date:** 2026-10-31 (Toronto); **authority:** Owner requested GPOS-standard correction and compact Windows 95/XP/7 visual combination; **target:** Grandpa, Windows 10; **mode:** separate non-overwriting candidate. **This is a field-test release candidate, not a qualified release.**

## My English
The original v0.1 USB-test engine was preserved. We made a smaller native Windows GUI with **Win95-style classic furniture, XP-era Tahoma typography, Windows-7-inspired compact spacing**. These are *visual cues only*, not support for Windows 95, XP, or 7. Two real Windows GUI EXEs are available for field testing. The Win95-like preview is an illustration based on source geometry; **not a Windows screenshot or Owner-approved design freeze**. The update control reports truthful OFFLINE / NOT AVAILABLE / OWNER HOLD — it cannot update itself or execute packages yet.

## Governing recovered standards
- `GPOS_PRODUCTION_CYCLE_CURRENT_2026-10-04_GRANDMA_CORRECTED.md`, with Owner-approved Oct 9 T08/P0/T20, Kirill/Mayya/Ned, Homer TASTE THE BATCH and final gates.
- `GPOS_APP_UPGRADE_CONTROL_STANDARD_CURRENT_2026-10-13.md`, mandatory GUI UPGRADE/CHECK FOR UPDATES and trusted update verification, fail closed when no trusted origin.
- `GPOS_Mission_Control_Migration_Inventory_2026-10-25.md`, existing single factory and platform-specific lane provenance.
- `GPOS_USB_Tester_v0.1_Production_Audit_2026-10-31.md` and original source/artifacts (immutable preserved baseline).

## Marge Master Brief / appearance decision — *candidate for Owner review*
Deliver practical small Windows desktop utility, no CMD, no installer, minimal whitespace, recognizably classic Win95 but readable under Windows 10. Prefer source-based geometric truth over invented features. Do not deviate into Winamp-style chrome or unsupported custom windows skins. Candidate native window 660 × 463 exterior pixels, body grey system colors, Tahoma 15px body/20px bold header; clear drive, mode, progress, log, version and Upgrade control. The preview is a static review aid, not a tested DPI screenshot. **Owner design approval remains open.**

## Jenny technical brief — actual execution scope
- Preserve v0.1 engine byte-for-byte; candidate source and version tag are separate.
- Native Win32 GUI using Go standard library; `GOOS=windows` both amd64/386 and `-H=windowsgui`, no attached CMD.
- No drive selected on launch or refresh. Quick/Full disabled until explicit selection.
- Revalidate removable volume root, label, serial and capacity immediately before work, including after Full confirmation.
- Full writes and verifies new temporary files across previously free space less reserve, then cleans only its own files. Quick samples 128 MiB. Preserve Cancel and report output.
- Existing required Upgrade control announces no qualified channel and refuses network/install/update. Do not fake production upgrade.
- No new services, admin elevation, installer, update signing, release or cloud dispatch.

## Specialist method findings — no fabricated machine execution
- **Ray + Gertruda / P0 CELLAR:** existing governing standard and v0.1 original recovered, reused unchanged engine; no second factory or invented Windows-specific department.
- **Marge / Jenny:** above human-readable brief and executable bounded Windows instructions; original source remains intact.
- **Design / Marge's UI crew, UI Forge lens:** source-based layout at 660×463 reviewed in preview. Actual UI Forge application was **not run**; do not claim geometry engine passed.
- **Kolobok lens:** controls fit design model with compact spacing. Actual Windows DPI and font rendering **unverified**.
- **Jerry:** no automatic drive selection; truthful upgrade status; short labels; disabled unsafe actions initially.
- **Ned:** no installer, CMD, external dependencies, administrator privileges or forced account; field test still requires Owner.
- **Dobby:** non-overwriting v0.2 source, deterministic cross-build, hash manifests and zip candidates.
- **Mario/UFO:** source and artifact identity documented, but no actual live multiworker bus/relay executed.
- **Donkey Laboratory (local method):** Go engine 8 tests pass including 128 MiB write/readback, injected corruption and cancellation cleanup, plus Go `-race -short`, host and Windows target vet; 13/13 static GUI/safety contracts pass. No actual Grandpa/Windows field check performed.
- **Kirill/Mayya/Scammer lenses:** check first-use ambiguity and wrong-drive risk; explicitly requested selection; no actual independent child/operator participated or external pen test.
- **Farnsworth:** offline proof does not show real Windows GUI launch, Kingston write/read, DPI, cancellation or SmartScreen behaviour; upgrade channel still HOLD.
- **Spike final gate:** **RESTRICTED FIELD-TEST CANDIDATE**, not released/approved for critical data protection; production release HOLD pending Windows field proof and Owner design acceptance.
- **Marusya:** this is local handoff only, not proof of synchronized authoritative Project records; v0.1 preserved as LKG engineering prototype; v0.2 RC1 separate.
- **Dobby/Gertruda/Bone Smuggler:** candidate reusable Windows native GUI profile plus update-state honest fallback; no Bone ID/XP award.

## Actual proof
- 8 Go engine tests PASS on Linux host; full test does real 128 MiB write/readback/cleanup on host temp filesystem. Host `go test -race -short` PASS; `go vet` host/windows-amd64/windows-386 PASS.
- 13/13 source-contract safety checks PASS.
- 64-bit and 32-bit Windows PE GUI artifacts built. Independent second compilation byte-identical by SHA-256 for both architectures.
- No Wine, Windows GUI runtime, Windows 10, Kingston 128GB device, code signing, installer or update channel test in this environment. Prior v0.1 proof does not transfer into hardware proof.

## Exact candidate files
| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `GPOS_USB_Tester_v0.2_RC1_Windows_x64.exe` | 2,652,160 | `2917d497ca8ef99622a59e7fa0a01ba5219fdec7e9577569abfa6eb2ed37111f` |
| `GPOS_USB_Tester_v0.2_RC1_Windows_x86.exe` | 2,487,808 | `1059068df49d9a305286fa07a1e7a1e5e566d9e026f2d0a39bf7192cc3bbf12e` |
| `GPOS_USB_Tester_v0.2_RC1_Source.zip` | 14,257 | `79453f726ce9d10afbb497240840f193c13a502e28520f9b089db40f48065eab` |
| `GPOS_USB_Tester_v0.2_RC1_Field_Test_Kit.zip` | 3,173,127 | `37e7824e3ded7eb0c2039847cd1e8675669a314cba921a1e4fcaae8ae7fc72e0` |
| `GPOS_USB_Tester_v0.2_RC1_Classic_Preview.png` | 100,324 | `6a58d4be07229641fd7e3bfde0cafd45f02d1b424061784d7eb9f6afd75f73d2` |

## Release/review gates
1. **🟢 BUILT:** non-overwriting versioned source and both .exe files; Linux engine regression passed.
2. **🟡 DESIGN:** static preview ready; Owner KEEP/CHANGE/REJECT requested; native DPI/layout pending actual screenshot.
3. **🟠 UPGRADE:** visible and genuinely responds with offline HOLD, but no trusted package channel or install/rollback qualification; do not call this a finished updater.
4. **🟣 DEVICE:** Owner's real Windows 10 test, Kingston volume identification, Quick 128 MiB sample, real receipt and cancellation needed before even limited acceptance. Full test only after that.
5. **🟣 SPIKE FINAL RELEASE:** full factory release HOLD, final LKG remains earlier version unless Owner chooses otherwise and field evidence supports.

## Recommended Owner-first-use field sequence
Copy x64 EXE to Grandpa's internal drive; double click; inspect window and drive list; do not run if antivirus/Windows warns unexpectedly until verified. Plug in Kingston, Refresh, select exact drive using size, label and serial. Click Quick. Review result and report saved at `%LOCALAPPDATA%\GPOS\USBTester\Reports`. Report any visual clipping/errors. Do not use full-space test if valuable files lack backups. Run Full only after Quick works and Owner decides to proceed; do not unplug while running.

## BONE WATCH / MINING FINDINGS
Candidate reusable finding: native Windows v0.2 compact UI should be tied to real preflight, no-autoselection removable-drive safety, truthful update limitation, deterministic PE hashes, source-based preview versus Windows screenshot distinction, field QA and release gate. Pending dedupe/appraisal; no XP minted.
