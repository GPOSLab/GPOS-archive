# GPOS Grandma Hands / Job003 — Stage 11B DORMANT boot hook placement, READY (not yet S9 field PASS)

**Date:** November 17, 2026, America/Toronto.  
**CURRENT home:** `/GPOS/Tool Room/Grandma Hands/Job003/` — additive work, no new factory or authority.  
**Exact Owner approval:** "Approve" to the explicitly scoped operation of copying the existing, hash-verified dormant S9 boot gate into Termux:Boot, without enabling or starting the receiver. Does NOT approve background operation, reboot, `OWNER_BOOT_ENABLE`, wake-lock, additional jobs, privileged commands, Froggy/Lil Baker/APK changes.

## Pre-existing real evidence recovered
- Real S9 screenshot `Screenshot_20261117-160352_Termux.jpg`: both previously published Stage11B files staged under `~/GPOS/Hands/Auto`, two matching `PIN_OK` markers, and `S9_STAGE11B_SOURCE_STAGED_ONLY_NO_EXECUTION`.
- Stage11B real S9 signed Core contact at 2026-11-17 21:03:29.032 UTC; Core `gpos-core` still **ACTIVE v10**, source digest `c33af7d9e9045e79a923f8a320288ab3b69dcdc32c486dfa6c92865a273b3090`. This is historical authenticated contact, not a live phone process probe.
- Original dormant `s9_job003_boot_gate_v01.sh` 1,942 bytes, SHA256 `a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375`, and original receiver `s9_job003_ppf_auto_worker_v01.sh` 3,873 bytes, SHA256 `c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448` re-opened from Library and byte/hash verified. Original boot gate exits **before any log or launch** when private `OWNER_BOOT_ENABLE` is absent; STOP also takes precedence. Boot gate source is unchanged, receiver source unchanged.
- Previous S9 screenshots: Termux:Boot app installed and opened; empty `~/.termux/boot` directory created with mode 700, no S9 boot/reboot proof.

## New narrow placement delta (SOURCE-ONLY)
- File: `s9_stage11b_place_dormant_boot_hook_v01.sh` SHA256 `f4772d961a8fbfcb14f22040b8f88f9fe541e0a09d706176df0539f1f9889761`, 1,800 bytes.
- No download, new Core endpoint, remote command, worker invocation, reboot or app installation. One-time locally executed snippet copies the exact, previously staged file to `~/.termux/boot/99-gpos-hands-job003` with 700 mode. Uses Termux file checks, existing SHA pinning, exclusive `set -C` no-clobber output (avoids S8 hardlink failure), post-copy hash, and no enable marker. It rejects unexpected existing boot directory contents, incorrect source paths/modes, symlinks, bad SHA, or preexisting enable marker. This does not place any other file or touch original source.
- The user **has not yet executed this snippet on S9**. A successful field marker is `S9_STAGE11B_DORMANT_HOOK_STAGED_NO_EXECUTION` after all checks. Until actual screenshot, installation remains pending.
- Proportional isolated tests: `test_s9_stage11b_place_dormant_boot_hook_v01.py` **10/10 PASS** on Linux disposable fixture with original pinned source bytes: syntax; positive exact copy with no worker/logs; tamper source/worker; pre-existing boot content; unexpected enable; symlink boot directory; weak boot mode; second execution no-clobber; missing source. This is local QA, NOT Android FIELD PASS.
- A first local test harness invocation failed due its helper overriding `unittest.TestCase.run`; renamed it `run_stage`, original snippet unchanged. No cloud/phone action associated with the harness issue.

## Next exact job and protected gates
1. Owner executes the single copyable placement snippet in regular S9 Termux (only physically necessary step); screenshot the final marker or HOLD. No reboot or boot test now.
2. GPOS reconciles the real screenshot and, only if helpful, read-only cloud state. Source/staging field proof is not automatic startup proof.
3. Maintain **PURPLE HOLD** for creating `OWNER_BOOT_ENABLE`, executing boot gate/receiver, background polling, reboot/screen-off reliability qualification, adding commands, Froggy production, Lil Baker signing/install/release. Obtain separate, exact Owner decision if activation is proposed.

**Specialist methods:** Mario reuses unchanged existing source/Termux path; Tom/Gulchatay separate S9 device authentication from this Owner permission; Jerry preserves no-duplicate/no-manual-courier boundary and refuses misleading 'startup achieved'; Farnsworth applies scope-correct 10/10 local QA; Marusya records CURRENT status without superseding earlier S9 FIELD receipts; Dobby/Gertruda/Bone Smuggler retain exact source provenance and candidate improvement.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate: for a preinstalled, already hash-staged Android worker, safely bridge Termux:Boot with an exclusive fixed-source dormant hook, but require absence of local enable permission; file placement proof does not establish execution. Dedupe against existing S8 hardlink and boot hook identity findings. No new Bone or XP.
