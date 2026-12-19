# GPOS CENTRAL PACEMAKER — v0.8-L5 CANDIDATE

Date: 2026-10-04 America/Toronto
Status: 🟢 MANUAL CANDIDATE PROOF GREEN / 🟡 LIVE CRON PROMOTION DEFERRED DURING ACTIVE UNIVERSAL FINGER MAINTENANCE

## Current live baseline
- Live cron job `gpos_pacemaker_tick_v1` runs every minute and currently calls `private.gpos_pacemaker_tick_v07()`.
- Pacemaker v0.7-L5 is physically GREEN: recent cron runs succeeded.
- Medicine Cabinet v0.1 is ACTIVE.
- Legacy Grandpa heartbeat is explicitly DISABLED.
- Active phone Supervisor: v4.
- Active phone Relay: Relay55.
- Windows service plane: Grandma 5G :8787 READY, Remote Updater :8788 READY, Artifact Ingress :8790 READY.
- Universal Finger: concurrent maintenance lease active for 0.4.0 -> 0.4.1 work; do not interfere.
- F1 Worker2: OFFLINE, `last_heartbeat=null`, PING queue remains ready/unclaimed.
- F1 Auth Bridge: DEGRADED / HTTP 401 AUTH_REJECTED.
- Grandma PTT courier: DEGRADED; current symptom is window/receipt observation timeout, not Windows service death.

## v0.8-L5 candidate added
New parallel function: `private.gpos_pacemaker_tick_v08()`.
It extends v0.7 and adds pathology-aware triage without new recovery authority.

New triage function: `private.gpos_medicine_triage_v02()`.
Manual proof returned:
- service_plane = READY
- courier_plane = DEGRADED
- execution_plane = WORKER_OFFLINE
- Finger = MAINTENANCE
- do_not_treat = [UNIVERSAL_FINGER_CORE]
- primary_issue = FINGER_MAINTENANCE_IN_PROGRESS while lease is active
- safe_next_action = WAIT_FOR_FINGER_MAINTENANCE_PROOF
- secondary issues preserve PTT_WINDOW_TIMEOUT, F1 AUTH_REJECTED, Worker2 queue ready.
- new_recovery_authority = false.

## Medicine Cabinet v0.2 candidate
New parallel snapshot: `private.gpos_medicine_cabinet_snapshot_v02()`.
Manual proof:
- mode = OBSERVE_AND_BOUNDED_ONLY
- Universal Finger maintenance_protected = true
- Worker2 treatment remains OBSERVE / auto_allowed=false
- F1 Auth treatment remains HUMAN_GATE / auto_allowed=false
- PTT treatment remains OBSERVE / auto_allowed=false
- only pre-existing exact Relay55 recovery remains auto-qualified in the live policy layer.

## Important correction
A proposed Universal Finger v0.4.1 Unicode-receipt fix was correctly ABORTED after byte-level proof showed the v0.4.0 Java source uses a valid single `\\u2713` Unicode escape. No APK was produced from that false diagnosis. Separate concurrent Finger maintenance later created a real 0.4.1 candidate for a different bounded transient PTT/factory retry defect; this Pacemaker lane must not interfere with it.

## Promotion gate
Do NOT switch the 1-minute cron from v0.7 to v0.8 while the concurrent Universal Finger maintenance lease is active.
After maintenance ends:
1. Re-read current active relay, Finger version/runtime heartbeat, Worker2 heartbeat, F1 auth, and PTT state.
2. Manually run v0.8 once more.
3. Require maintenance immunity, no false treatment, no new recovery authority, and expected pathology classification.
4. Then switch cron to `private.gpos_pacemaker_tick_v08()` and prove multiple consecutive cron successes.
5. Promote Medicine Cabinet metadata to v0.2 only after the live Pacemaker v0.8 cron proof.

## Bone Watch
- Service health, courier health, authentication health, and Worker runtime health are separate planes and must never be collapsed into one red/green heartbeat.
- Maintenance is a first-class health state, not a failure. A central pacemaker must protect organs under active maintenance from automatic treatment.
- A UI receipt timeout is not proof that downstream artifact transfer failed; upstream and downstream receipts must be independently observable.
