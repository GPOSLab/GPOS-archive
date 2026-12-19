# GPOS — Mission Control | Lil Baker v13 `go`-only candidate checkpoint

**2026-10-29 | Owner authority:** Upgrade existing bakery and prove two bounded usability improvements; **only `go`**, no `kg` or `go ykg`. No new department or signer authority. Existing go dispatcher has NOT been recovered from Grandma; no device install or live deployment.

## Recovered current state (prior verified read-only evidence)
- Existing GPOS Grandma Relay function `gpos-s8-keygen-lilbaker-v1` ACTIVE v11, provider digest `bf9432b1f8ff5f84cd099dd29132f51769dec622caf2ce4131c20e4deb5700b5` at last live inspection. This is not a claim of a fresh live inspection this turn.
- October 29 Android 9 synthetic native signing field PASS previously observed, not repeated. No real permanent identity, independent backup restores, released APK, or device self-update proof.

## Corrected candidate
- `go`: **LOCAL TEST FIXTURE ONLY**, stand-in command that accepts zero args; not Grandma's existing `go` and NOT to be installed over it.
- `go-keygen-adapter.sh`: zero-argument internal candidate; runner SHA check, fail-closed trust checks, no keygen signing secrets, no remote access, no runner stdout/stderr in receipt; 0600 local receipt with source hash, exit and PASS/HOLD. PASS explicitly only `synthetic_runner_exit_only`. Configuration via environment is a test fixture, not a qualified immutable production trust root.
- `test-adapter.sh`: executable synthetic smoke/failure suite; local execution 16/16 checks PASS on 2026-10-29. Test covers exact `go`, rejecting `go ykg`, hash, file errors, symlinks, receipt mode, success/failure, and output exclusion.
- **v13 auto-delivery still NOT proven**: candidate makes only local receipts (`delivery=local_only_unverified`); no authenticated external evidence handoff, no provider deployment, no Termux evidence. Claim neither full v13 nor full phone integration.
- Neither the existing live v11 service nor GPOS production signer nor installed app changed.

## Correct next action
On Grandma/Termux, **read-only** run `type go` and share the resulting text/screenshot. This identifies whether `go` is an existing shell function, script, alias, executable, or absent. Do NOT replace, redefine, or execute unknown `go` just to determine its identity. GPOS must then inspect the real implementation before proposing a minimal, reversible integration that preserves last-known-good; no repeated native signing trials.

## Verdict
GPOS GREEN local command prototype; YELLOW live integration. DM ORANGE unproven existing-dispatcher/receipt endpoint. PURPLE permanent signing, independent backup and production release HOLD.

**BONE WATCH:** Tests prove strict zero-argument local entry and sanitized local receipts. No Bone/XP from unqualified device functionality.
