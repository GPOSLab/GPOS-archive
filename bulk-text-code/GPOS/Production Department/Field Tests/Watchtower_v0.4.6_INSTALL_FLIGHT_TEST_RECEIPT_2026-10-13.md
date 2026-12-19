# GPOS Watchtower v0.4.6 — Registered In-App Upgrade Flight-Test Receipt

**Status: RESTRICTED WINDOWS FLIGHT TEST / RELEASE HOLD**  
**Date:** 2026-10-13  
**Target:** Installed, adopted v0.4.5 → Owner-confirmed v0.4.6 upgrade on Grandpa. No unapproved modification, install or RGC change.

## Known Grandpa starting point

- v0.4.5 app launched from `C:\GPOS\Projects\STANDALONE\Watchtower Observer\WATCHTOWER.exe` (Owner screenshots).
- Installed executable SHA-256 independently reported by CMD `certutil`: `267629975b441ec42412d25f2c64a25aab0ef47a7cbf8e10b86ac16eac45ae9b`.
- One-time adoption helper reported `WATCHTOWER ADOPTED — INSTALLED EXE UNCHANGED` with backup, metadata and updater receipt. **Independent read-back of these three files is still open.**
- The existing v0.4.5 app pins the original updater helper digest `4a3f3d7f0edc7792f9ddae55f0fc0a54cd0cbea34a037c7418eea305531553ff`.

## Upgrade candidate

- Version `0.4.6`, Windows x64 local upgrade ZIP.
- Feature delta: read-only in-window managed-install/integrity status; version identity updated. **Core recording/capture functions preserved unchanged**.
- Includes byte-identical v0.4.5 updater helper for package compatibility. **Do not run the packaged helper manually**; v0.4.5 should launch the existing registered helper.
- Candidate release package SHA-256: `bba1b6b929d8cde16fb9acc8d03e93145bd747e61edae1af28acf96e05cfbdd7`.
- Candidate WATCHTOWER.exe SHA-256: `a43af13f76bdf8c3ab236ca365d89d16aa52157a362260f99560ee31b9caaa70`.
- Candidate package size 3,827,084 bytes.

## Offline test results

- Go unit tests and Go race tests passed; Windows crosscompile (`PE32+`, x86-64 GUI) and Windows-targeted `go vet` passed.
- Source/structural Dirty Thirteen: 13/13 PASS; internal capture, focus guard, storage, video and installkit source unchanged.
- SHA-256 packaging manifest and all six declared files verified.
- Actual package integration `TestActualReleaseZipIntegration`: v0.4.5 -> v0.4.6 accepted; safe staging succeeded; duplicate stage and same-version were rejected.
- Original updater helper SHA-256 exactly matches the pinned existing digest.
- Pure-file rollback tests passed in disposable directories. Native Windows exit-wait, file replacement, startup handshake, and rollback under failure are **UNVERIFIED**.

## Owner flight test (must be read-only until approval dialog)

1. Download verified ZIP to Grandpa **without extracting** and retain your existing v0.4.5 program and backup untouched.
2. Run v0.4.5 from `C:\GPOS\Projects\STANDALONE\Watchtower Observer\WATCHTOWER.exe`. Stop any recording.
3. Press UPGRADE and choose **the entire v0.4.6 release ZIP**.
4. Confirm displayed *target folder*, *old version*, *new version*, and package SHA-256 equal the receipt above. **Do not approve** if anything differs.
5. Show the approval screen before choosing YES (Owner gate). An authorized YES should close old app, back up old EXE and metadata, install and launch v0.4.6. No admin, network, generic scripts or PowerShell.
6. Verify new v0.4.6 title and read-only `UPGRADE STATUS: MANAGED v0.4.6 / LOCAL HASH CHECKS PASS / PUBLISHER UNVERIFIED` label, plus `Rollback/` and `UpgradeWork/install-0.4.6.txt` artifacts.
7. Recheck file integrity using CMD `certutil -hashfile ... SHA256` if needed; verify brief Diablo recording and emergency stop after install. Do not force a rollback on the working installation; isolated rollback test remains separate.

**Hard bounds:** publisher digitally signed identity is not qualified. Internal package hashes prove consistency only; Owner must authenticate the approved package reference separately. If error, HOLD, missing registration/backup, unexpected new process or empty result, STOP and share screenshot. Never delete, move or overwrite the existing GPOS project files manually.

**SPIKE:** INSTALL/ROLLBACK QUALIFICATION HOLD pending actual native Windows proof.
