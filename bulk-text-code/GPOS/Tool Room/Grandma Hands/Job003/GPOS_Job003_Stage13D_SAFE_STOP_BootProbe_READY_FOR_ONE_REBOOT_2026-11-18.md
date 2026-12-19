# GPOS Grandma Hands / Job003 — Stage 13D STOP-preserving native boot probe READY

Date: 2026-11-18 America/Toronto. Authoritative receiving home: `/GPOS/Tool Room/Grandma Hands/Job003/`.
Action scope: Owner explicitly approved staging **one inactive/one-shot boot probe** and **one S9 reboot**, not receiver activation. Previous PAWS OFF protected originals, STOP and cloud state; no new permission for automatic receiver start, remote arbitrary commands or persistent polling.

## Purpose / latest status
- Existing Samsung S9 evidence: Termux:Boot app installed and first opened on **November 17**; original dormant `99-gpos-hands-job003` SHA `a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375` (1942 bytes, 0700) and new dormant `98-gpos-hands-job003-stage13d-v02` SHA `45bf85e06f9c8aa5433b141812562e3f2b8c91eceba2ea96a810064a0bbec369` (3335 bytes, 0700) are field-placed; STOP remains 0600. Existing v02 boot activation **does not run with STOP present**. Boot invocation after actual reboot remains unproven.
- New additional `97-gpos-stage13d-safe-probe-v01` proposed under `~/.termux/boot/`. Source script `GPOS_Job003_Stage13D_SAFE_STOP_BootProbe_v01.sh`: 3112 bytes, SHA256 `1baffd15e251b6768ae930daf93f176fdfc361d8019179c1f1dcf53181a9fd03`.
- The boot probe does not remove STOP, start any receiver, install anything, change permissions or communicate with cloud. It requires exact local one-time marker `OWNER_STAGE13D_PROBE_ONCE` (not the older worker-enable marker), exact pinned original 98/99 scripts and STOP, absence of worker LOCK and other arm markers, and a changed native boot identity (`boot_id` or `btime` fallback). It consumes only its own marker, writes one local private receipt and remains inert thereafter.
- Installer `GPOS_Job003_Stage13D_SAFE_STOP_BootProbe_INSTALL_v01.py` and one-paste `...ONE_PASTE_v01.txt` are **prepared, not executed on S9**. It checks the existing 98/99 hooks are the only boot entries, validates hashes and modes, creates 97 no-clobber and arms its own one-shot marker last. It fails closed on unknown files or boot identity unavailable.
- Local QA: **20/20** isolated probe fixture tests PASS and **10/10** installer fixture tests PASS (after correction of test harness receipt-collision expectation). Includes test that same-boot manual execution cannot be mistaken for a reboot. This is not Android field proof.
- Fresh read-only Core check at 2026-11-18 20:17:45 UTC: `gpos-core` ACTIVE v16 SHA `f4e997f67fe353b47f8fd53f1391ad20be88514fd944e0eec2167e81d9e5aaf9`; 0 outstanding S9 jobs. No cloud mutations or job dispatch.

## Concrete next task / pass criteria
1. Owner pastes the complete in-chat one-paste installer on **Samsung S9** once. Required output: `S9_STAGE13D_SAFE_BOOT_PROBE_STAGED_STOP_PRESERVED` and `S9_STAGE13D_ONE_REBOOT_PROBE_ARMED_NO_RECEIVER`. Any `S9_STAGE13D_SAFE_PROBE_HOLD=...`: stop, **do not reboot for this test**; report error text.
2. On successful staging, Owner reboots once using Samsung's power menu; **do not remove STOP**, edit boot hooks, or create worker ARM.
3. After reboot, open regular Termux, run `cat ~/GPOS/Hands/Auto/stage13d-safe-boot-probe-v01.receipt` and send text of result (no screenshot). Exact `S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED` plus distinct PREBOOT/POSTBOOT tokens and nonce is device field proof of probe invocation and preserved STOP under script's checks. Missing receipt is inconclusive about why; leave STOP alone and inspect without repeating reboot.

## Continuity / gates
KEEP: original 99, staged v02 98, signed Stage13C ready/STOP receipts and Core v16. NEW: Stage13D safe boot-probe candidate + fixture evidence. HOLD: any worker/remote wake, STOP removal, permanent unattended background operation, broad cloud actions. No actual S9 probe installation/reboot claimed yet. Next after field proof: design explicitly Owner-gated one-shot receiver boot test using separate security acceptance.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate: first prove native boot handler invocation using a one-time, changed-boot-ID attested local receipt while retaining STOP, before permitting an activation path. No Bone or XP awarded.
