# GPOS Watchtower v0.2.1 — Independent Proof Receipt

Date: 2026-10-10
Target: Windows 10 Grandpa — C:\\GPOS\\Projects\\STANDALONE\\Watchtower Observer
Scope: Capturing an ordinary foreground window and storing valid PNGs; STOP and EMERGENCY STOP; no network or game control.
Status: **RELEASE HOLD — NOT PROVEN FUNCTIONAL**

## Evidence executed in current isolated Linux working environment
- Reopened actual preserved `watchtower_v021_work/v021` candidate source.
- `go test ./...`: PASS (capturelog and raster packages).
- `go test -race ./...`: PASS (capturelog and raster packages).
- `GOOS=windows GOARCH=amd64 go vet ./...`: PASS.
- `GOOS=windows GOARCH=amd64 go test -c -o watchtower_capture_windows_tests_not_executed.exe ./cmd/watchtower`: compiled, NOT EXECUTED.
- `python3 qa/audit.py`: 13/13 offline structural checks PASS, including Win32 capture implementation and absence of network/game-input source imports.
- `file WATCHTOWER.exe`: PE32+ x86-64 Windows GUI executable.
- Executable SHA-256: `e2ba795f22622cbd1afe07153a3392939a9fa81102c04716577d59f5ef0e73ee`.
- Manifest validation: 15/15 listed files match source sizes and SHA-256 hashes.
- ZIP integrity: passed; 16 entries = 15 manifest-listed files + manifest; no unexpected files.
- Repair inspection: `CreateDIBSection` and `BitBlt` replaced failing `GetDIBits` approach. This is source evidence only.

## Required functional proof NOT obtained
1. Windows real `CreateDIBSection`/`BitBlt` native API test execution.
2. Native Windows test-window capture producing semantically correct image pixels, not merely a decodable PNG.
3. Real Notepad capture on Grandpa producing a valid screenshot with expected visible text.
4. Repeated frames, foreground pausing, target exit/minimize safety, disk-error handling.
5. Normal STOP and EMERGENCY STOP halting capture and preventing further PNG writes.
6. Diablo II window observation after ordinary-window acceptance.

## Allowed/prohibited actions
- No executable was transferred to Grandpa or delivered as a working release.
- No RDC, OS security-policy relaxation, network upload of captures, game input automation, external AI, paid runner or unrelated-repository mutation.
- The existing Grandpa F1 worker was last recorded offline; the other observed worker's declared capabilities do not qualify it as a Windows interactive capture runner.
- Production checkpoint: candidate compiled and offline tests pass; **Spike = HOLD**.

## Resume criterion
Secure an Owner-authorized, least-privilege, interactive Windows test road; execute native GDI tests then end-to-end Notepad capture, visually validate PNG contents, and confirm normal/emergency stops. Reconcile receipt with independent QA before any versioned transfer to Grandpa target.

Grandma temporary pacemaker: stopped at HOLD; unverified runtime tasks do not count as completed milestones.
Marusya: preserve this as the current evidence checkpoint, without upgrading to RELEASED.
Bone Watch: compiling native Windows code and structural 13/13 audits cannot substitute for real Windows capture proof.
