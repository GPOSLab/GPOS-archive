# GPOS / existing TOOL006 — Stage 14B authenticated ingress + S9 wake contract (source-only)

**Date:** 2026-11-18 America/Toronto. **Durable existing home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`. **Related current work:** `/GPOS/Tool Room/Grandma Hands/Job003/` (Stage13E FULL FIELD PASS). Owner said `Go` for Stage14B engineering. **No new install, service, cloud write, job, phone operation, keys or permission change authorized or performed here.**

## My English — actual blocker and shortest useful road

- Core v16 already delivers S9 `PPF_DISK_STATUS` `{}` when S9 has a current supervised shift, and Stage13E proved boot-triggered signed READY/STOP. `Termux:Boot` starts **at boot**, **not** when ChatGPT speaks.
- ChatGPT's connected Supabase management tool can act on an explicit user-authorized request, but its tool action `execute_sql(project_id, query)` carries no signed, GPOS-consumable chat principal / owner attestation field. Do **not** call this native TOOL006 authentication. `gpos_tool006_owner_intent_guard.py` remains correctly `HOLD_UNAUTHENTICATED_ORIGIN`.
- Read-only direct inspection of active Core v16, Grandma Relay v72, Grandma Supervisor v3, Grandpa Lifeboat v5 and GPOS Cockpit v10 found **no verified S9 remote push-to-Termux wake route** in those functions. Cockpit has `/action/wake-worker2`, which is a distinct worker, not Samsung S9. This does **not** prove the S9 has no third-party push app installed; that was not inspected.
- Official Termux RUN_COMMAND integration permits a separate Android app with explicit `com.termux.permission.RUN_COMMAND` and `allow-external-apps=true` to request **fixed** Termux commands. Android 10 foreground-background restrictions apply. This is a candidate *doorbell* only, not a current phone capability.
- Firebase Cloud Messaging currently lists Cloud Messaging among no-cost products. Using it is an **unqualified option**, not authorization to create a Firebase account/project, enable bills, install an APK or share secrets. Current GPOS rule: **$0 additional spending**.

## Already in the CELLAR (do not claim rediscovery)

The **2026-10-31** `GPOS_Hands_ChatHandoff_v03_CURRENT_2026-10-31.md` already explains the official Termux `RUN_COMMAND` permission/property requirements and states that no native chat→Termux hook or helper APK had been installed. Its local read-only browser handoff passed 37 local tests, but was not a zero-touch Android capability. **This Stage14B finding is reuse and requalification of that pre-existing limitation**, informed by the newer Stage13E automatic boot and signed STOP field evidence; no new Bone for remembering old engineering. Do not build a replacement web panel.

## Work actually performed

- **Source new:** `gpos_tool006_stage14b_transport_gate_v01.py` — 28/28 isolated tests PASS (`test_stage14b_transport_gate_v01.py`). Checks exact S9, fixed `PPF_DISK_STATUS` and empty immutable payload, Core v16, queue, time-bound authenticated *device* lifecycle, signed STOP veto, stale heartbeat, wrong device/core/phase. `wake_path` acknowledges missing components but **never grants capability**: `may_enqueue=false`, `may_wake=false`, `chat_authenticated=false` even with all synthetic flags set.
- **Existing originals reused unchanged:** Stage14A pure-readiness preflight (57 tests at earlier source qualification), original TOOL006 guard, Stage13C supervisor, signed source client, Core v16 and protected boot hooks.
- **Cloud inspection:** existing Supabase project's exact Edge Function sources read-only. No new tables/functions/deployment/SQL job write. S9 Job003 most recent Stage13E matched READY/STOP and zero outstanding jobs; this is historical closed session, not a live receiver authorization.

## Selected minimal new capability (candidate, not installed)

**Push-to-fixed-launch adapter inside the existing GPOS Android production line**, not a parallel factory:

1. A specifically Owner-approved chat instruction is admitted only by a host-supported authenticated, user-scoped GPOS TOOL006 operation. No plain text / JSON `owner_go`, fake signature, arbitrary SQL, guessed UUID, or device-signed message can prove chat identity.
2. The existing Core issues a single-use `WAKE_SUPERVISED_S9` doorbell ticket only for the exact registered S9, fixed scope, nonce, expiry (target 60 seconds), and no outstanding worker or job. Atomic consume prevents replay. The phone must independently validate the ticket via authenticated HTTPS; FCM payload alone is **not** permission.
3. A minimal, qualified Android wake component receives a push without a resident Termux polling daemon. It asks the Android permission-controlled `RUN_COMMAND` service to execute **only** the already installed, pinned `~/GPOS/Hands/Auto/s9_stage13c_supervised_start_v01.sh`; it accepts zero shell arguments or general command payload. The Termux permission gate and Android 10 background-start restrictions require separate physical QA. Do not blindly enable `allow-external-apps` without privilege review.
4. The existing signed S9→Core READY, fixed job execution and matching STOP receipt provide field evidence. No automatic repeat. STOP remains the owner safety boundary; no persistent boot or watchdog bypass.
5. Require latency, idle battery, offline handling, phone locked/screen off, duplicate push, user-revoked permission, wrong device, spoofed/replayed ticket, expired authorization and Safe Mode negative tests before claiming real wake.

**No supported source currently proves steps 1–3 as an installed chain.** Do not submit jobs to the closed Stage13E shift or fake one-step ChatGPT-to-Termux access. One-tap/short-start fallback is already qualified in Stage13C but is not zero-touch and should not be repeated unnecessarily.

## Real next tasks / ownership

- **Now, no Owner phone action:** retain Stage14B source + tests under original TOOL006 home; hand the above minimal Android wake-adapter contract to existing Mario/Android Application Maker/Pocket Bakery only after current component/source recovery. Engineer a no-install prototype with fixed PIN and protected signer continuity, within $0 budget. Reuse any existing GPOS APK if actual CURRENT source and signing prove fit; do not assume the home-screen `GPOS` folder is an app.
- **Next security/Owner gate:** explicit approval before any new APK build/install, `RUN_COMMAND` grant, Termux property edit, mobile push provider setup/credential exchange, cloud wake-ticket route or real remote wake. Source engineering does not constitute this approval.
- **Acceptance:** in a *new* user turn explicitly requesting storage status, authenticated host ingress → one expiring S9 wake ticket → Android fixed protected start → same-shift signed READY → one scoped `PPF_DISK_STATUS` done → signed STOP. No per-command Termux paste/screenshot, no shell expansion, and owner can revoke activation.

## Stage / opinions / continuity

**GPOS:** 🟢 Core/Stage13E actual fields preserved; 🟡 candidate source 28/28; 🟠 S9 wake and native chat ingress OPEN; 🟣 all protected changes HOLD.  
**DM:** Agrees with architecture as smallest feasible category of genuine remote wake; its reliability/cost/permissions remain unproven on S9; prefer no false GO claim.  
**Jerry:** Don't ask for screenshots of known Termux:Boot again; do not send giant copy commands.  
**Tom + Gulchatay:** No forged owner-go; no open Termux command service or generic FCM command execution.  
**Marusya:** Stage14B source-only candidate in existing TOOL006 home; no supersession of Stage13E signed FIELD PASS or original guard.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate for dedupe/appraisal: Android boot invocation and a cloud queue are not a push wake. A host connector capable of SQL does not itself provide independently cryptographically provable chat-origin identity to a pre-existing local guard. Do not award Bones or XP without approval and natural-use validation.

## Public implementation references checked
- https://github.com/termux/termux-app/wiki/RUN_COMMAND-Intent
- https://github.com/termux/termux-boot
- https://firebase.google.com/pricing
- https://firebase.google.com/docs/cloud-messaging/android/get-started
