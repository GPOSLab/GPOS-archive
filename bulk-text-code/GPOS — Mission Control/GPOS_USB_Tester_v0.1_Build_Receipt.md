# GPOS USB Tester v0.1.0 — Build & acceptance receipt

Date: 2026-10-31

## Proven in this session
- Portable Windows `.exe` artifacts cross-compiled with Go standard library only, no third-party dependencies, `windowsgui` subsystem.
- Linux engine unit/integration tests passed, including 128 MiB actual host filesystem write/readback and cleanup, cancelled write preservation, and injected readback corruption detection.
- `go vet` host + Windows x86 and x64 passed.
- Both EXEs identified by `file` as PE Windows GUI executables.

## Not yet proved (HOLD)
- No Windows 10 actual launch, window interaction, Windows removable-drive enumeration, Kingston USB read/write, field report, SmartScreen behaviour, or real installation/signing verified.
- No Windows auto-updater or certificate of authenticity.
- Not a production-certified or protected backup disk qualification.

## EXE hashes
- x64: `GPOS_USB_Tester_v0.1_Windows_x64.exe` — 1,781,248 bytes — SHA-256 `334f83dc284c2663de18b9df4e2e840efe0eb51c41d7160df8ed674200d8a423`
- x86: `GPOS_USB_Tester_v0.1_Windows_x86.exe` — 1,661,952 bytes — SHA-256 `4fba059f1a7ebd39919b61463ab4e610899ab3d0925b2103614ba21c5a0484a8`

## Owner's exact next action
On Grandpa's Windows 10, run the EXE from the internal disk, select the Kingston removable volume, click Quick (128 MiB), inspect the result and report before attempting Full capacity.

## Update gate
Maintain stable `gpos.usbtester.windows` identity and version number. Future portable upgrades should be explicit signed releases, verified outside the application and approved by Owner; never reuse Android APK certificates as Windows trust without an independent key/certificate plan.

## Crew / continuity
Marge/Jenny: compact classic one-window first slice. Jerry: drive safety, first-use and no-CMD flow. Dobby/Gertruda: recovered Windows Download Manager/KeyGen architecture; no existing production updater claimed. Donkey: real local filesystem test code executed. Farnsworth: flagged Windows runtime and removable-drive field gate. Spike: final release remains HOLD. Marusya: preserve these artifacts/receipts and current candidate status in existing project home when accepted. Bone watch: candidate non-destructive USB qualification engine; no Bone/XP issued.
