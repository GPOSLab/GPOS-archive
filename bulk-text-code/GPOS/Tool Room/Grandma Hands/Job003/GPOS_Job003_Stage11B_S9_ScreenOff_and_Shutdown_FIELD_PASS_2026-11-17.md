# GPOS — Grandma's Hands / Job003 · Stage 11B short screen-off + STOP FIELD PASS

**Date:** November 17, 2026, America/Toronto (final screenshot phone clock ~19:01).  
**CURRENT home:** `/GPOS/Tool Room/Grandma Hands/Job003/`.  
**Evidence class:** real Samsung Galaxy S9 Termux screenshot + authenticated-device-specific live Supabase log evidence; bounded trial only. Additive completion of interim `GPOS_Job003_Stage11B_S9_ScreenOff_CORE_POLL_FIELD_PASS_SHUTDOWN_PENDING_2026-11-17.md` (supersedes its **shutdown pending** status, not its measured evidence).

## Owner-facing result
Owner screenshot `Screenshot_20261117-190111_Termux.jpg` shows the exact completed bounded-trial markers and a returned ordinary `$` prompt:

```
S9_SCREENOFF_WORKER_RUNNING_ENABLE_REMOVED
S9_SCREENOFF_WINDOW_START_UTC=2026-11-17T23:32:40Z
S9_SCREENOFF_LOCK_SCREEN_NOW
S9_SCREENOFF_WINDOW_END_UTC=2026-11-17T23:35:05Z
S9_SCREENOFF_WORKER_ALIVE_AFTER_WINDOW
S9_SCREENOFF_STOP_RESTORED
S9_SCREENOFF_NEW_SHIFT_STOP_VERIFIED_STOP_PRESENT
```

The last marker is emitted by the exact previously saved `s9_stage11b_screenoff_trial_v01.sh` only if a *new* SHIFT_STARTED and matching *new* SHIFT_STOPPED line have appeared in the original bounded worker log compared to its preflight baseline, the lock path is absent, temporary `OWNER_BOOT_ENABLE` is absent, and the private STOP marker is present. The command returned to the prompt without a visible HOLD marker. This supports **local short screen-off trial and controlled STOP/worker exit FIELD PASS**. Do **not** claim a precisely measured STOP response time from phone screenshot timestamp 19:01: screenshot may have been taken after command completion.

## Independent authenticated cloud observations
Earlier live `query_logs` for exact UTC test window **2026-11-17 23:32:40Z–23:35:05Z** found five `POST | 204 | .../functions/v1/gpos-core/poll` requests at `23:32:42.009`, `23:33:12.721`, `23:33:43.565`, `23:34:14.769` and `23:34:45.839` UTC. Matching device-specific `PATCH | 204 | .../gpos_core_devices?device_id=eq.core-d881358430718cbea4afcb19` events appeared at `23:32:41.921`, `23:33:12.662`, `23:33:43.432`, `23:34:14.642`, `23:34:45.757` UTC. These corroborate **actual S9 authenticated communication during the reported locked-screen window**; HTTP 204 means no queued job was claimed. This is not proof of deep Android Doze, overnight durability or after-reboot startup.

New read-only connected SQL at **2026-11-18 00:01:55.014963 UTC**: S9 device `core-d881358430718cbea4afcb19` enabled=true, last authenticated contact `2026-11-17 23:42:28.839+00` (historical, not proof of currently running worker); S9 jobs total=3, outstanding queued/claimed=0, last job completion unchanged `2026-11-17 15:27:28.072+00`. Live `gpos-core` remains **ACTIVE v10**, SHA-256 `c33af7d9e9045e79a923f8a320288ab3b69dcdc32c486dfa6c92865a273b3090`. No cloud mutations from this verification.

## CURRENT disposition and protected gates
- 🟢 **FIELD PASS:** real S9 short screen-off (145-second nominal trial window) Core contact, new worker start, new cooperative shutdown, STOP restored, temporary boot enable absent. The exact phone's screen-lock state is Owner-reported and timestamped via trial output, not an independent OS screen-state attestation.
- 🟢 Preserved: Stage 8 remote PING, Stage 9 source staging, Stage 10 real PPF inspect, Stage 11A S9 admission repair, Stage 11B signed source staging and dormant hook, prior supervised start/STOP field passes. No replay performed.
- 🟡 OPEN: deep Doze/overnight durability, actual boot after reboot, automatic launch without a supervised command, precise worst-case STOP latency, recovery from process eviction.
- 🟠 OPEN: native authenticated Owner-chat instruction → original TOOL006/RouteGuard → authorized Core job ingress, and useful additional narrowly allowlisted Termux operations. No direct chat-to-S9 command was field-proven by this test.
- 🟣 HOLD: permanent background operation, removal of STOP, creation of `OWNER_BOOT_ENABLE`, reboot/Doze endurance trials, wake-lock, new cloud jobs or action expansions, Froggy protected source, Lil Baker APK build/sign/install/release. Owner's approval covered **one** supervised screen-off trial and is consumed.

## Routing / next step
Mission Control A08/A09 returns to original Owner objective: authorized instruction → original TOOL006 → existing Core → S9 Hands → Pocket Finger → real receipt, without Owner courier. Recover existing TOOL006 RC1/RouteGuard and Stage 06 read-only receipt join, identify existing authenticated Owner-message ingress contracts and exact missing join, proceed under permission boundaries with no new factory/controller. Do not demand further replays of Stage 8–11B to prove already-passed layers.

**Jerry:** Avoid calling any background operation 'proven persistent', or reporting the screenshot time as STOP latency. **Marusya:** Supersede interim shutdown-pending only. **Mario / Tom / Gulchatay:** Existing Core v10, S9 identity, admission constraints retained. **Farnsworth / Shaun:** Correctly separate fresh in-window device logs, after-window historical heartbeat, and local STOP evidence. **Dobby / Gertruda / Bone Smuggler:** Candidate reusable evidence pair 'in-window device-specific poll+heartbeat and fresh bounded local STOP postconditions'; dedupe/appraise under existing learning process only. No Bone/XP awarded.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: a short screen-off reliability test should match bounded window timestamps to authenticated device-specific cloud events and then require a **new** local worker-stop observation, rather than inferring shutdown from a STOP request or interpreting a stale last_seen as current liveness. Candidate captured for dedupe; no invented Bone or XP.
