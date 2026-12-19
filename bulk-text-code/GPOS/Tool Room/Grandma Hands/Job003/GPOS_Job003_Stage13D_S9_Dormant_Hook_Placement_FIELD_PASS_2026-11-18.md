# GPOS — Grandma Hands / Job003 — Stage 13D dormant boot-hook placement FIELD PASS

**Date:** 2026-11-18, America/Toronto. **Home:** `/GPOS/Tool Room/Grandma Hands/Job003/`.

## New physical S9 evidence
Owner screenshot `Screenshot_20261118-124032_Termux.jpg` (747×1536, 128407 B, SHA-256 `e34ac889378480bc9f078dade789032a7968564fc5c00df25c352347e2ad9550`) shows exact markers emitted by the prior pinned S9 source stager:

```
S9_STAGE13D_DORMANT_BOOT_GATE_STAGED_NO_ACTIVATION
S9_STAGE13D_STOP_PRESERVED_OLD_HOOK_UNCHANGED
```

A normal Termux `$` prompt returned. Thus the new default-dormant boot script was staged at `~/.termux/boot/98-gpos-hands-job003-stage13d-v02`, source-pinned 3335 B SHA-256 `45bf85e06f9c8aa5433b141812562e3f2b8c91eceba2ea96a810064a0bbec369`, mode 0700, **under the checks of that exact stager**. Original `99-gpos-hands-job003` remained untouched; STOP empty mode 0600; no ARM/old enable/LOCK before placement. This is phone-field placement proof, **not automatic boot execution**.

## Source seam check / next bounded step
Read `s9_job003_boot_gate_v02_dormant.sh` and original pinned Stage13B supervisor source again. STOP has unconditional veto before any arm check. If a *separately authorized* one-shot boot trial is ever armed, the one-shot ARM must be explicitly provisioned and STOP temporarily absent before boot; v02 hook consumes ARM, exclusively recreates STOP, and launches the existing Stage13C supervisor which requires STOP initially present and handles the temporary start/restore. Existing `99-...` hook is inert without its legacy enable. Merely rebooting in the current STOP state cannot cause work; it should produce `S9_STAGE13D_BOOT_SKIP=OWNER_STOP` if the OS fires the hook at all.

Installed/first-launched Termux:Boot package and actual OS launch after reboot still unknown. Before a protected reboot trial, one **read-only** S9 package-presence probe is justified:

```
if pm list packages 2>/dev/null | grep -Fxq 'package:com.termux.boot'; then echo S9_BOOT_ADDON=VISIBLE; else echo S9_BOOT_ADDON=NOT_CONFIRMED; fi
```

`NOT_CONFIRMED` is not proof that the app is absent (Android package visibility/command restrictions possible). No one-shot ARM/reboot/persistent enable should be performed without separate scoped Owner authority. The goal of removing routine phone starts remains unresolved; a boot-time hook is not remote wake-on-demand.

## Independent existing cloud verification after screenshot
Connected `gpos-core` active **v16**, SHA-256 `f4e997f67fe353b47f8fd53f1391ad20be88514fd944e0eec2167e81d9e5aaf9`. At 2026-11-18 17:42:50 UTC, S9 job ledger had 4 historical jobs and 0 outstanding. Most recent signed lifecycle row remained Stage13C `STOP_VERIFIED` received 2026-11-18 16:54:16 UTC. No new job or lifecycle event was made for this staging. These cloud facts do not independently inspect S9 local files.

## Current / continuity
- **GREEN:** Stage13D default-dormant hook staged on physical S9; original hook and STOP preserved; Core v16 source shelf remains active.
- **YELLOW:** Termux:Boot package presence, native OS boot invocation, one-shot field behavior and screen-off reliability unproven.
- **ORANGE:** Ordinary ChatGPT→TOOL006 authenticated remote wake still open; no always-on listener verified.
- **PURPLE HOLD:** ARM creation, STOP removal, reboot, boot/background enable, broad commands, protected apps, signing, new spend require specific Owner consent. Existing approval was engineering and dormant placement, not activation.
- **Next:** minimal read-only package presence check, then decide whether an Owner-authorized single-boot trial is feasible. Do not ask for another screenshot or rerun Stage12/13C milestones.

**Jerry:** reduce phone gestures; differentiate installed hook from Android package that invokes it. **Marusya:** additive field checkpoint; supersedes only Stage13D phone placement PENDING. **Bone Watch:** candidate `dormant boot hook + STOP invariant + one-shot ARM consumed before supervised signed READY/STOP` awaiting native field qualification; no invented Bone/XP.
