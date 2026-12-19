# GPOS — Grandma Folder Perk v1 · one bounded job

Date: 2026-10-30 America/Toronto. Authority: Owner specifically requested automated folder creation, a safe check for contents, deletion of unneeded empty folders and preservation of useful GPOS files. Existing project; no new factory or application.

## My English
The Samsung S8's physically deteriorating touchscreen makes repeated taps painful. The first automation perk must set up the visible GPOS Applications, Downloads, Test, APKs and _ASSISTANT shelves in one run, without making the Owner browse or sort. APKs/TEST, APKs/RELEASED and APKs/ARCHIVE are established approval classes, not alternative app installations. _ASSISTANT is disposable scratch; BACKUPS, LIBRARY, Builder, Projects, Tools and Tests are established machinery and kept even when empty.

## Live device evidence at hand
- Owner My Files screenshot 2026-10-30 22:09 showed Internal storage/GPOS Applications (0 items), Downloads (9), APKs (5), _ASSISTANT (4), legacy APK singular (1), BACKUPS (2), Builder (0), LIBRARY (0).
- Earlier Owner Termux result `PLAYER_TEST_COPY_OK` indicates existing GPOS/Test folder. No status claim beyond specific evidence.
- The `APK` folder with one item is NOT empty and must be preserved. No package moves or deletion of files is approved by this perk.

## Implemented candidate source and tests
- `GPOS_Grandma_Folder_Perk_v1.sh` is an additive Bash source file for the existing Termux runtime. Root is fixed to `$HOME/storage/shared/GPOS`; refuses missing root, symlink target and file collision before mutation.
- Ensures 12 already-defined shelf paths. Idempotent: no new directories on repeated run if they already exist.
- One narrow removal: `rmdir` of exact `$HOME/storage/shared/GPOS/APK` (singular), and only if empty. No `rm -rf`, recursive deletion, moves, installs, credential handling or content rewriting.
- Counts direct items in the five owner-facing shelves, without listing filenames or private key material.
- Local Linux/Termux-style Bash fixture tests: 8/8 PASS after correcting the test harness's idempotence fixture setup; exact one-liner independently executed twice in disposable fixture, PASS.
- Script SHA256: `69b24b69dac70ca6657d9fec710d0d12918b3c3b7101fe94ef1bf5c0db2e1f99`.
- Exact phone one-line command stored as `GPOS_Grandma_Folder_Perk_v1_Phone_One_Liner.txt` for low-touch fallback.

## Fairies and crew (real distinction)
- Source Fairy technique: fixed allowlist, exact artifact and verification. No claim that Android Fairy Dwelling was installed or ran on S8.
- Evidence Fairy technique: tests + real-device receipt required. No fake independent Fairy binary execution.
- Archive and Delivery Fairies parked; no archive/delivery job.
- Jerry: user-facing root shelves cannot be confused with installed apps; keep five visible roots, avoid extra taps.
- Gertruda/Dobby: preserve all existing protected/current paths; no blind cleanup of empty engine folders.
- Jenny/Mario: existing Termux path; current S8 Hands cloud allows only PING/TOOLS and no autonomous job; no new remote permission/relay deployment.
- Marusya: classified offline pass separately from device execution.

## Execution boundary / required real proof
Supabase S8 Hands remains an owner-invoked PING/TOOLS-only client; connected Remote Desktop Commander lists only offline DESKTOP-ERC405G. No live S8 remote terminal, so **NO PHONE FILESYSTEM MUTATION PERFORMED IN THIS CHAT**. To apply, Owner must manually run the already-prepared one-liner once in existing Termux. Receipt requires actual `GPOS_FOLDER_PERK_PASS` from Grandma. No need to browse folders or tap through files. Until observed: OFFLINE PASS / PHONE HOLD.

## Next exact action
Only one phone-side paste if/when physically comfortable. Longer-term reconnect a least-privilege S8 job worker so future housekeeping does not require any paste. Do not make this small task a prerequisite to restoring the key or player.

## Bone Watch
Candidate: a bounded, idempotent shelf-maintenance command should keep reserved empty working directories and remove only provably empty obsolete directories. No new Bone or XP assigned.
