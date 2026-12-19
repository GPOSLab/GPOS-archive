# GPOS — Grandma Hands / Job003 — Stage 13D dormant one-boot gate source READY

**Date:** 2026-11-18 America/Toronto. **Current work home:** `/GPOS/Tool Room/Grandma Hands/Job003/`.
**Scope:** Owner GO after proposal to prepare an updated STOP-protected boot gate and safety-test it before changing S9 settings. Source engineering, isolated QA and signed additive cloud source shelf only. No S9 installation, reboot, ARM creation, STOP removal, boot-time launch, app permission or persistent operation performed by the assistant.

## My English
The boot-gate file now exists and the source can be fetched securely by the already registered S9. It is **dormant by default**: with the ordinary STOP marker present it exits without starting the receiver. The next Owner step is a **single in-chat Termux paste** that installs this gate as an additional `98-...` hook next to the original `99-...` hook but does not arm it. No ZIP, download-folder file, screenshot or install is needed for delivery. Neither boot-time execution nor native remote wake-up is proved by this work.

## Source, unchanged precedent, and safety boundary
- Original installed S9 hook reported as `~/.termux/boot/99-gpos-hands-job003`, 1,942 B, SHA256 `a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375`; do not overwrite. Stage11B original field placement is historical evidence; Stage13C one-paste client and signed lifecycle are latest physical receiver proof.
- New **`s9_job003_boot_gate_v02_dormant.sh`**, 3,335 B, SHA256 **`45bf85e06f9c8aa5433b141812562e3f2b8c91eceba2ea96a810064a0bbec369`**. Proposed additive S9 path `~/.termux/boot/98-gpos-hands-job003-stage13d-v02`, mode 0700. Source only until Owner runs phone setup. New one-shot token `~/GPOS/Hands/Auto/OWNER_BOOT_V02_ONE_SHOT` is **not created** and is separate from legacy `OWNER_BOOT_ENABLE`. STOP takes absolute priority; no automatic start with STOP present. If a later explicitly authorized test is armed, old boot enable must be absent, source SHA/mode pins must match, ARM is consumed before any start, STOP is restored before launching original pinned Stage13C supervisor; starting is labeled REQUESTED, not field-proven. No arbitrary shell, new action, wake lock or persistence added.
- The new source reuses unchanged Stage13C supervisor SHA256 `9921d659e87d4b869e87e3a04560c0e0cd940a2f72880cf4789c28e3a1a91d51` (4,942 B) and existing reporter SHA256 `9f2c610871f79935c9988bb34af148d5c883a679795371b3ec1dff5cb09c3a17` (7,540 B). Original v02 worker source SHA256 `074c642aff518884af452c1cbe89a7428c94a721eae881f0dfb785e133e49e49` and S9 Core client SHA256 `003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799` retained.
- **20/20 isolated bash fixtures passed:** original pins/syntax; STOP default and STOP-over-arm precedence; STOP symlink/mode failures; unarmed skip; ARM symlink/mode/content rejection; old enable and active lock rejection; original hook/launcher/reporter tamper; log symlink/oversize, directory permission; controlled one-shot consuming arm, restoring STOP before mocked launch; second-boot inert; no wake-lock/persistence. The mock `nohup` request is not a real Termux:Boot success.

## Verified live cloud
- Original Supabase `GPOS Grandma Relay` existing `gpos-core` function deployed **v15 → ACTIVE v16** for one reversible S9-only source-map entry. v15 SHA256 `eb0f2802803f5b7c7a5595094af4627a06719394bdec0a49d4eddddd5686b0ed` retained in release lineage. v16 provider digest independently read back: **`f4e997f67fe353b47f8fd53f1391ad20be88514fd944e0eec2167e81d9e5aaf9`**.
- Signed GET shelf `GET /hands-s9/ppf/v04/s9_job003_boot_gate_v02_dormant.sh` for exact registered S9 RSA/nonce identity. Independently read back a single 3335-character source body with terminal newline and exactly the pinned SHA256 header. Previously approved lifecycle and job endpoints unchanged. No new job, schema change, device wake, background polling or fee/new service. Latest read-only SQL: 0 S9 queued/claimed, existing four signed lifecycle rows.
- One-time phone stager `GPOS_Job003_Stage13D_S9_Dormant_Boot_OnePaste_2026-11-18.txt`: SHA256 `5b023b441acaa18d757e09dff5073970b1220d0820b3622303d51c00fc5663ae` (~3.3 KB). Python AST parse PASS, isolated missing-workshop negative test returned `S9_STAGE13D_SETUP_HOLD=DIRECTORY` exit 45 without creating files. It checks existing protected sources + STOP + no enable/ARM/LOCK, signed S9 GET, exact hash/length, stages initially non-executable mode0600, then chmod 0700 only after the write is complete and verified.

## Status / next action
- 🟢 Stage13C previous physical supervised signed READY+STOP remains FULL FIELD PASS.
- 🟢 Stage13D dormant source, isolated safety QA, active Core v16 signed source shelf PASS.
- 🟡 New S9 hook **not yet placed/field-proven**; actual Termux:Boot app enablement, reboot, background and one-shot activation are not tested.
- 🟠 Ordinary chat→TOOL006 authenticated on-demand wake remains UNSOLVED; boot hook is only for a later permitted startup-at-reboot scenario, not a direct chat-triggerable wake.
- 🟣 Permanent boot auto-start/polling, changing S9 settings, creating any arm marker or deleting STOP, reboot tests, protected apps and broader cloud actions remain Owner-gated. Current GO did not authorize these.
- **Next:** Owner pastes the one in-chat command into S9 Termux once; report success marker as text. No screenshot required. Only then inspect real device proof and plan a separately approved single one-shot boot invocation; no automatic ON state without a new gate.

## Specialist return / continuity / learning
Mario: reuses existing Core→signed S9 source route and existing Stage13C launcher. Tom/Gulchatay: STOP-first and old hook collision gate. Shaun/Farnsworth: 20 fixture tests do not prove Android boot execution. Jerry: one-paste without ZIP/downloads/screenshots and no repeated GO to ask for the actual next action. Marusya: retain original hook/source, v15 history and v16 readback in current Job003 home; no historical records overwritten.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate: on devices with an existing STOP-protected boot hook, keep original bytes and add a separate default-dormant, one-shot arm gate, validating STOP precedence, duplicate-hook collision and conditional-source SHA before any boot-time field test. Dedupe/appraise; no invented Bone IDs or XP.
