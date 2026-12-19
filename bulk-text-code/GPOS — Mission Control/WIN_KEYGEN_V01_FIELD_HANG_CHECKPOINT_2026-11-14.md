# WIN KEYGEN disposable self-update v0.1.0 — Field UI hang checkpoint
Date: 2026-11-14 America/Toronto
Scope: read-only source inspection + Owner screenshot; NO build, install, release, key copying, or source modification.

## Observed
Grandpa Windows screenshot of WIN KEYGEN v0.1.0 has title suffix `(Not Responding)` after button 1. Status visible: `Created OFFLINE disposable Ed25519 key. Fingerprint: 0f88fe4d465ea472ba03... | Never use this key for production.` First Windows launch separately seen. No evidence button 2, 3 or 4 executed. No receipt for end-to-end update.

## Source inspection (current local candidate)
Source: `GPOS_WIN_KEYGEN_SELF_PROOF_2026-11-14/source/cmd/keygen/main_windows.go`.
- WM_COMMAND dispatches synchronous `doCreate()`; the Go goroutine creates the Win32 window and pumps `GetMessageW` without `runtime.LockOSThread()` (search verified import/runtime absent). A locked GUI thread is required for reliable Win32 thread-affinity; this is a **candidate cause** for nonresponsiveness, NOT verified root cause.
- `custody.Generate` calls OS random, DPAPI CryptProtectData, writes `TEST_KEY_USER_DPAPI.bin` and `TEST_PUBLIC_IDENTITY.json` with exclusive creation. UI success message appears only after `Generate` returned nil, indicating the writes were reported successful at time of display; independent on-disk check pending.
- There are synchronous operations inside UI callbacks; handlers should not perform potentially blocking work on the message-pump thread.

## Required next action
1. HOLD steps 2-4; do not delete or overwrite the disposable folder or either test-identity file. Close the window if still unresponsive, using Windows End Task only if needed.
2. Use File Explorer to check only whether `TEST_KEY_USER_DPAPI.bin` and `TEST_PUBLIC_IDENTITY.json` exist in `WIN_KEYGEN_SELFTEST_ONLY` (do not open, share or upload key contents). This is filename existence only, not key verification.
3. Repair in isolated source copy: lock GUI goroutine to OS thread before RegisterClass/CreateWindow/GetMessage (main entry), move blocking key/sign/verify operations off GUI message pump with UI-safe completion notification, preserve v0.1 and test identity, add watchdog/real-Windows responsiveness QA, and separately approve any replacement/field run.
4. Do not call v0.1 UI a PASS beyond initial launch; do not claim v0.1->v0.2 self-update PASS.

## Status
GPOS 🟠 ORANGE: created-identity status visible; UI responsiveness failure.
DM 🟠 ORANGE: architecture-level thread-affinity and synchronous-work risks justify repair; exact cause not established.
Owner 🟣 HOLD for installation/signing and any changes to field files.
Jerry: expose actual freeze in status, reduce multi-step friction.
Marusya: v0.1 original protected, v0.2 proof not complete.
Bone watch: candidate native GUI message-loop/thread-affinity field QA gate, no Bone/XP.
