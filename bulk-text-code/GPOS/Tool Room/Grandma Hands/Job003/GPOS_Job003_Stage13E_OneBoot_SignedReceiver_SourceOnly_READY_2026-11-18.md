# GPOS — Grandma Hands Job003 | Stage 13E safe one-boot receiver activation SOURCE-ONLY candidate

**Date:** November 18, 2026; America/Toronto. **Home:** `/GPOS/Tool Room/Grandma Hands/Job003/`.
**Nature:** Reuse/proportional lab safety testing after Stage13D real STOP-preserving native boot probe FIELD PASS. No S9 phone staging, ARM creation, STOP changes, reboot, Core/DB changes or remote jobs performed for Stage13E.

## Owner meaning / exact next test
The previous 98 hook requires STOP removed before reboot, leaving a safety gap if Android boot receiver fails. Do NOT use that path to arm a live worker. Proposed Stage13E **additional, one-shot** 96 hook permits STOP to remain in place before/during reboot. Only if a separate exact Owner-approved marker with expected current boot identity, nonce and ≤30-minute deadline exists *and* the native boot ID changes, it consumes that marker and requests exactly one existing Stage13C supervised shift. The Stage13C launcher itself controls temporary STOP removal, watchdog, signed READY and STOP receipts. The default installed hook remains inert without a token. The original 97 STOP-only probe and 98/99 dormant hooks stay untouched; they remain inert without their respective tokens.

## Artifacts / hashes
- New candidate `GPOS_Job003_Stage13E_OneBoot_SignedReceiver_Gate_v01.sh` 4999 bytes, SHA256 **`4865f04c7229bade5f019444448c2d8077d7db75ce8d456b9ed70a4a6a2fb967`**, source only. Path if later authorized: `~/.termux/boot/96-gpos-stage13e-oneboot-v01`, mode 0700. Strict original/probe/source pins and token validation, received native boot identity check; no key exports or arbitrary action strings.
- One-shot prospective local stager `GPOS_Job003_Stage13E_OneBoot_Installer_v01.py` 7876 bytes, SHA256 **`c3aeb94396755680d4402031a9321af2fad853a4e96ab392dfd8a5db86e2a759`**. For a future in-chat paste, not an owner phone download. In restricted scoped execution it would verify exact 97/98/99 and Stage13D receipt / STOP, stage new 96 no-clobber, then create `OWNER_STAGE13E_ONE_BOOT` with current boot ID + random nonce + 30-min expiry. No STOP removal, no worker launch or reboot in the installer.
- `test_GPOS_Job003_Stage13E_OneBoot_Gate_v01.py`: **25/25 isolated fixture cases PASS**, including valid single mock launch, second invocation inert, STOP missing/symlink, marker tamper/mode/expiry, wrong boot, old enable/ARM conflict, source tamper, unauthorized active worker, malformed or symlink log.
- `test_GPOS_Job003_Stage13E_Installer_v01.py`: **16/16 isolated fixture cases PASS**, including real raw source integrity and mode, old hook tamper, missing STOP/receipt, wrong boot, extra boot entries, duplicate ARM and fail-close. These tests use local fake `nohup`; **not** physical S9 execution or Android boot reliability evidence.

## Security / qualification
- **GREEN:** Stage13D native probe evidenced by Owner screenshot; source-only Stage13E 25+16 fixture checks PASS.
- **YELLOW:** New one-shot worker boot candidate READY for separately authorized FIELD test, not yet staged on phone; any cloud READY/STOP remains unproven for boot automation.
- **PURPLE:** Require explicit Owner approval of **one Stage13E phone installer/ARM + one S9 reboot + exactly one temporary bounded receiver shift using existing Stage13C supervisor** before giving the active paste or operating it. Preserve original Core v16, STOP, all last-known-good bits. No persistent startup, generic terminal commands, expanded permissions or app installation.
- **ORANGE:** Boot-on-restart is distinct from ChatGPT-driven wake-on-demand; solving it later still requires a separately qualified Android transport and TOOL006 ingress.

**Tom/Gulchitay:** ARM expires in 30 minutes and is consumed before requesting the shift; STOP stays until existing supervisor takes over. A failed boot leaves STOP intact; no auto-retry.
**Jerry:** After the specific GO, deliver one direct in-chat paste with no ZIP/download/screenshot; verify signed READY/STOP through cloud and allow user to reply `done`.
**Marusya:** Supersedes no protected originals. Keep Stage13D FIELD PASS distinct from Stage13E SOURCE-ONLY.
**Bone Watch:** Candidate reused: avoid STOP-before-reboot hazard by moving one-shot authorization to an early boot hook with source pins and short expiry; no Bone/XP awarded.
