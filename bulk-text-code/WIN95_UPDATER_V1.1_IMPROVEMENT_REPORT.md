# WIN95 Updater v1.1 — Hardening Improvement Report

## Before
Pre-publication v1.0 was HOLD because:
1. a behaviorally broken candidate could reach APPLIED;
2. Publican/reviewer identity was only JSON text;
3. Governed Apply had no cross-process exclusive lock.

Additional orange/yellow items included stale verification evidence, no exact parent child-BOM, no per-file CD checksums, ambiguous package history, approval revocation, and post-update name semantics.

## v1.1 improvements
- Staging v0.5 requires disposable candidate behavior proof for versioned scripts.
- Rollback v0.4 refuses old/unproven behavior evidence.
- Governed Apply v0.4 authenticates Publican + every required reviewer with Ed25519 signatures.
- Trust store supports revoked keys and revoked approval IDs.
- Governed Apply uses a real nonblocking cross-process lock (Windows `msvcrt.locking`, POSIX `fcntl.flock`).
- Scanner v0.3 expires stale ACTIVE_VERIFIED evidence by risk.
- Parent Updater has exact six-child SHA256 BOM + component-set hash.
- CD has per-file hashes plus CHECKSUMS.sha256.
- Superseded executables/contracts/reports are moved under ARCHIVE.
- Apply display name is semantically bound to component identity + proposed version.
- POSIX atomic writes now fsync the parent directory after replace.

## Verification
- Scammer: 13/13
- Professor Farnsworth: 13/13
- Jenny: 13/13
- Tom: 13/13
- Maya: 5/5
- Chef: 5/5
- Kirill: 5/5
- Regression Jerry: 13/13
- CC13: GREEN — 13 unique reviewer seats, zero leaks
- Final Jerry Tiny-Leak: 13/13 CLEAN

## Final status
**WIN95 Updater v1.1: GREEN / TEAM PUBLISHABLE for controlled internal tooling use.**

Remaining deployment-hardening YELLOWs:
- real Windows host ACL/owner configuration should be verified during installation;
- candidate behavioral execution is isolated and disposable but is not a full hostile-code OS sandbox, so candidates must remain trusted/proposal-bound.
