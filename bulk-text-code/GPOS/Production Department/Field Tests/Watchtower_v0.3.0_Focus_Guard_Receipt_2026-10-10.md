# GPOS Watchtower v0.3.0 — Focus Guard / Factory Development Receipt

**2026-10-10 / authorized by Owner request "let's build 0.3"**

## Scope / baseline
- Original v0.2.1 source and screenshot pipeline copied and preserved, unchanged.
- Minimal delta: minimized/hidden/background window pause; same-window return auto-resume; HWND-process identity guard; bounded 5-tick capture failures; transition evidence.
- v0.2.1 actual Windows capture verified by Owner with 10 frames and PNG of Notepad. That is NOT v0.3 Windows proof.
- No modifications or access to Owner's Grandpa filesystem, no RDC, no new cloud subscription, no game control/AI, no cleanup.

## Real tests executed here
- `go test ./... -count=1`: PASS, including focus state-machine simulation.
- `go test -race ./... -count=1`: PASS.
- `GOOS=windows GOARCH=amd64 go vet ./...`: PASS.
- `GOOS=windows GOARCH=amd64 go build -trimpath -ldflags='-s -w -H=windowsgui' ...`: PASS. PE32+ Windows GUI x86-64.
- `GOOS=windows GOARCH=amd64 go test -c ... ./cmd/watchtower`: PASS (Windows native test binary compiled, NOT executed).
- `qa/audit_v030.py`: 13/13 OFFLINE structural checks PASS. Audit itself corrected two false failures caused by overly literal source formatting assumptions.
- Fullscreen Diablo visual capture, actual focus recovery, foreground and background, STOP/EMERGENCY STOP on Windows: NOT EXECUTED IN THIS ENVIRONMENT.

## Testing limits
Win32 GDI and exclusive fullscreen Diablo must be proven on an interactive Windows 10 session before release. A successfully compiled binary and Linux-state-machine tests cannot establish that outcome. Window re-creation by fullscreen games intentionally causes a safe stop (no automated reattachment).

## Release decision
**SPIKE: RESTRICTED FLIGHT TEST / RELEASE HOLD.** Candidate ZIP may be delivered to Owner only with explicit testing label and instructions, not as a functional release. Production `C:\GPOS\Projects\STANDALONE\Watchtower Observer` remains untouched pending proof.

## Bone Watch
Ensure QA-of-QA detects regex/string checker false positives; require actual Windows capture tests and evidence of PNG content and state transition logs. Future video/AI/fairies are future scoped versions, not granted by this build.
