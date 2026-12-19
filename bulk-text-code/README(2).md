# GPOS Lifeboat Dispatcher v0.1 — Candidate

Purpose: provide one bounded control surface for the already-installed Grandpa Lifeboat.

Fixed device:
- grandpa-desktop-erc405g

Allowed actions only:
- STATUS
- START_RDC
- RESTART_RDC
- START_DOWNLOAD_INGRESS
- RESTART_DOWNLOAD_INGRESS
- START_SSHD
- START_TAILSCALE
- RESTORE_BRIDGE_LKG

Design:
- No arbitrary command text.
- No file paths or payloads from caller.
- No shell / PowerShell / executable arguments.
- Fixed 10-minute command expiry.
- Refuses if another queued/claimed command is already outstanding.
- Dispatcher authentication uses a SHA-256 hash of a separate dispatcher token.
- RLS remains enabled; public/anon/authenticated have no table access.
- Receipts are read by command UUID only for the fixed Grandpa device.

Status:
- OFFLINE CANDIDATE ONLY.
- Not deployed from this chat because the platform blocked the live dispatcher mutation.
- Existing Lifeboat v0.1.3 remains installed and heartbeating.
