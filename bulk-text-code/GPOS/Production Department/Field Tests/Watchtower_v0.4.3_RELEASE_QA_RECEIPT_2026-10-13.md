# GPOS Watchtower v0.4.3 — Single-Package Updater Repair
**Date:** 2026-10-13  
**Owner approval:** GO for small safe upgrade packaging fix, then unified normal-release ZIP recognition.  
**Status:** 🟡 ISOLATED FLIGHT-TEST CANDIDATE / SPIKE RELEASE HOLD — Windows native UPGRADE operation not yet device-tested.

## Owner-observed bug repaired
- v0.4.2 correctly opened picker and survived Cancel on Grandpa.
- Its verifier rejected its own ordinary distribution ZIP with `unexpected ZIP member: README_FIRST.txt`.
- Source cause: verifier supported a strict *two-file update ZIP* while factory supplied a different *multi-file distribution ZIP*.

## v0.4.3 implementation
- Ordinary v0.4.3 release ZIP includes `gpos-update.json`, `GPOS_SHA256_MANIFEST.json`, EXE, README, audit and factory receipt.
- The v0.4.3 upgrade verifier accepts that exact type of *normal product release* ZIP for future versions, requires a strictly newer version, validates product/platform, Win64 PE, payload digest, **every listed file size and hash**, closed ZIP member allowlist, and refuses extras/path traversal.
- Old two-file update ZIP contract is still supported. Invalid old distribution files without update manifest get an actionable error.
- All review and staging is local and Owner-initiated. Stage uses exclusive creation and preserves old executable. No installation, update server, network, administrator prompt, bypass, or publication. Self-declared hashes are **not** publisher authentication.
- Capturer, AVI writer, PNG/JPEG, event logs, Focus Guard and storage modules unchanged byte-for-byte from v0.4.2. Original v0.4.2 left untouched.

## Evidence actually run
- `go test ./...` PASS; `go test -race ./...` PASS.
- `GOOS=windows GOARCH=amd64 go vet ./...` PASS.
- Win64 GUI EXE compiled with Go; `file`: PE32+ x86-64.
- Native Windows GUI test EXE compiled but **not executed on Windows**.
- New full-release-unit/integration tests: normal multi-file package accepted as **newer**, staged to temp without overwrite; same-version and downgrade rejected; tampering/extra exe/traversal/unlisted doc/missing manifest rejected.
- **Actual built v0.4.3 ZIP** accepted by portable Go verifier simulating current v0.4.2; copied once to temporary review folder; duplicate stage blocked; rejected as same-version v0.4.3. This is NOT proof that the older deployed v0.4.2 GUI understands v0.4.3 format—it does not.
- Independent Python ZIP CRC, filename list and per-file SHA256 check PASS (5/5 manifest-listed files).
- Dirty Thirteen (source/package offline) PASS 13/13. No native Windows v0.4.3 GUI tests yet.

## Artefacts
- `GPOS_WATCHTOWER_v0.4.3_SINGLE_PACKAGE_UPGRADE_FLIGHT_TEST.zip` SHA-256: `79564134e7e17e5e7a83a0c12329b400af81c77c497d46aed9d93cd23adba522`.
- Embedded `WATCHTOWER.exe` SHA-256: `bcc9a233a12b71a2fd823dec6b4b5184fc2cd391cff3646bcb42aebadcce12a8`.
- `GPOS_WATCHTOWER_v0.4.3_SOURCE_AND_QA.zip` is a separate, not-upgradable source archive.

## On-Grandpa first test
1. Extract normal v0.4.3 release ZIP into a NEW test folder; preserve v0.4.2.
2. Launch `WATCHTOWER.exe` and confirm version v0.4.3.
3. While stopped press UPGRADE, select the **same v0.4.3 release ZIP**. Expect **"update version is not newer"** (not README mismatch), no files staged, no crash.
4. Cancel picker on next attempt; ensure app responsive. Confirm recordings remain intact.
5. Only a future *genuinely newer* approved v0.4.4+ can prove positive-stage on Grandpa through v0.4.3.

## Disposition
**GPOS:** Bound ordinary product package to product-specific update manifest; eliminate separate manually assembled two-file ZIP.  
**DM:** Preserve seamless consumer experience but no auto-install until publisher trust, rollback and native Windows evidence.  
**Spike:** HOLD release until native Win10 check, actual newer-package positive staging, and source/authenticity gates as appropriate.  
**Marusya:** Delta + source/binary identities above.  
**Bone Watch:** Release packager must match its own upgrade consumer's accepted format, validated with the *actual emitted ZIP*, not only synthetic unit tests.
