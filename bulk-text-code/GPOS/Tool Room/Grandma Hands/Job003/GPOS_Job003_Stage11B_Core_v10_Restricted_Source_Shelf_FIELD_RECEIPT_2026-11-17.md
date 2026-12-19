# GPOS Grandma's Hands / Job003 — Stage 11B signed source-shelf delivery receipt

**Date:** 2026-11-17 (Toronto), ~15:34 EST / 20:34 UTC.  
**Canonical home:** `/GPOS/Tool Room/Grandma Hands/Job003/`.  
**Approval:** Owner explicitly approved *only* addition of the existing exact S9 worker and boot-gate files to the existing authenticated S9-only Core source shelf. No app installation, boot activation, worker launch, widened command policy, signing/release or fresh job approval.

## Owner meaning
The two existing source files are now offered through the already authenticated `gpos-core` signed GET delivery shelf for the one approved S9 identity. The prior Core v9 implementation was preserved byte-for-byte except for two reversible map entries. **They have not been fetched onto S9 or executed.** This is a real Supabase Edge Function deployment and independent source readback, **not** S9 field delivery or unattended runtime.

## Actual cloud action and postcondition
- Existing Supabase project `jovkiokgorpwfblcmyce`, existing function `gpos-core`, S9 identity `core-d881358430718cbea4afcb19`.
- Precondition: live `gpos-core` **ACTIVE v9**, deployment digest SHA-256 `f383819d32932a25ff90ec826d8b88dc34f70920de1ae9f15e0e37401bf4a066`, `verify_jwt=false` (original setting, with custom RSA signed-client authentication in function); exact original `index.ts` fetched.
- Delivered **one additive code delta**: two entries in existing `GPOS_S9_PPF_FILES` map; no changes to `verifySigned`, `gposS9PpfSourceShelf`, device gating, source shelf routes, job-claim guard, action allowlist, polling or receipt logic. Both entries use the map's existing GET-only, exact-device, post-signature delivery mechanism and no-store/source hash response headers.
- New read-only download endpoints, available **only after existing RSA verification**:
  1. `/hands-s9/ppf/v01/s9_job003_ppf_auto_worker_v01.sh` — 3,873 bytes, source SHA-256 `c668659f09c358413233ddea6bbb32b8ae71df3016768e2f890ceab2100e4448`.
  2. `/hands-s9/ppf/v01/s9_job003_boot_gate_v01.sh` — 1,942 bytes, source SHA-256 `a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375`.
- Preflight independently compared actual Library file text to exact source bytes and SHA-256; both passed. Original worker local QA **16/16** and dormant gate local QA **9/9** are prior source-only proofs, not rerun.
- First preflight caught a **JavaScript text replacement expansion of shell `$` sequences**: a candidate patched string failed the byte-exact reverse-diff assertion and was **not deployed**. Repaired using a literal-safe `replace(anchor, () => replacement)` callback.
- Deployed resulting Core **ACTIVE v10**, deployment digest SHA-256 **`c33af7d9e9045e79a923f8a320288ab3b69dcdc32c486dfa6c92865a273b3090`**, `verify_jwt=false` unchanged. Independent live `get_edge_function` exact source readback confirmed `actual === proposed patched source`; removing *only* the two inserted lines reconstructs the **entire original v9 `index.ts` byte-for-byte**. This reversible delta is the recovery path; no blanket rollback executed.
- Live database readback at **2026-11-17 20:34:08 UTC**: exact S9 device remains `enabled=true`; `last_seen=2026-11-17 15:27:28.01+00` (historical, NOT online proof); **3** old S9 jobs, **0** queued/claimed, Stage 10 matched PPF self-inspect `done` / `S9_PPF_SELF_INSPECT_OK`; both original `gpos_core_jobs_action_check` and S9-only `gpos_core_s9_tom_admission_check` remain **VALIDATED**.
- No private signing/device keys read or exported; no new phone job, SQL mutation, background command or S9 boot script created in this operation.

## Current status and gates
- 🟢 **CLOUD SOURCE SHELF DEPLOYED/READBACK** for exactly these two source files; the rest of Core v9 source and signed GET contract is unchanged. Stage 11A admission repair intact; Stages 8–10 real S9 executions remain historical FIELD PASS.
- 🟡 **S9 DEVICE DELIVERY/BOOT STARTUP NOT YET PROVEN**. The Owner's screenshots at 14:44–15:15 EST demonstrate Termux:Boot installed/opened and private `~/.termux/boot` folder created (mode 700). They do *not* demonstrate these files downloaded to S9, a script installed in that boot folder or actual reboot/sleep reliability.
- 🟠 Authenticated native ChatGPT → TOOL006 Owner-command ingress and unattended Android reliability still open.
- 🟣 **OWNER HOLD** continues on auto-receiver activation and local `OWNER_BOOT_ENABLE`, adding a Termux:Boot entrypoint, persistent polling/reboot/sleep testing, expanded commands, Froggy protected source, Lil Baker/APK compile/sign/install/release. The Owner's current authorization applied only to the two existing server-side source entries.

## Exact smallest next action
Under a separately established permitted S9 source-staging step, use the **existing signed S9 Core client** to GET the two exact new routes, verify exact file SHA/length, refuse overwrite/symlinks, and stage privately under existing `~/GPOS/Hands/Auto/`. Do not invoke `--session`, enqueue PING/PPF self-inspect or start worker. After that device receipt, explicitly gate any future boot-hook placement/enable and observe genuine S9 outcome before claiming automatic startup GREEN.

## GPOS crew / learning / continuity
Mario traced the original signed Core → Hands delivery path; Tom/Gulchatay preserved RSA identity versus policy/action permission; Jerry caught the `$` replacement corruption and persistent-launch-vs-readback distinction; Dobby/Gertruda protected existing source SHA and v9-recovery invariant; Farnsworth checked the difference between active cloud code and S9 field delivery. These are actual applied assistant methods, **not** independently running character agents. Marusya stores this additive v10 receipt in existing Job003 home; do not supersede the Stage 10 device receipt or Stage 11A admission findings. The seven Learning v0.5 science candidates remain PENDING; no learning/perk promotion.

**🦴 BONE WATCH / MINING FINDINGS:** Captured candidate: replace a JS source string containing shell `$` **only using literal-safe callback replacement**; assert byte-exact reversible delta *before* touching live server. This stopped one unintentional source mutation prior to deployment. Dedupe against prior S8 boot-string/replacement incidents. No invented Bone or XP.
