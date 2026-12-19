# GPOS MISSION PULSE — CURRENT

**Date:** 2026-10-05
**Status:** 🟢 BACKEND LIVE / 🟡 ANDROID v0.2 QUALIFICATION IN PROGRESS

## PURPOSE
Give the Owner ambient, truthful visibility into long GPOS work without requiring chat-hopping or manual status checks.

Mission Pulse is the Cockpit-visible transport for the already-established long-job heartbeat rule.

## RUNTIME CONTRACT
For substantive work large enough that the Owner could reasonably wonder whether GPOS froze, publish a Mission Pulse at:
- job start;
- each material verified milestone;
- road/phase transition;
- blocker/HOLD/human gate;
- recovery/resume after a blocker;
- verified completion or verified stop/failure.

The compact semantic packet is:
`PROJECT | TASK | VERIFIED % | STATE | ROAD | JUST COMPLETED | CURRENT/NEXT | BLOCKER | HEARTBEAT`

Percent is based on completed planned milestones/work units. It is never elapsed-time theater.

Mission Pulse reports operational state only. It does not expose private chain-of-thought or hidden reasoning.

## TRUTHFUL STATES / COCKPIT COLORS
- 🟢 `active` / `done` — real work active with fresh heartbeat, or verified complete.
- 🟡 `waiting` — real external dependency currently pending.
- 🟠 `degraded` or stale active/waiting work — Cockpit displays `SLACKING` when heartbeat exceeds the mission stale threshold.
- 🟣 `hold` / `owner_needed` — intentional HOLD or genuine Owner/human gate, not a failure.
- 🔴 `failed` / `stopped` — failed or stopped execution.

Do not imply ACTIVE/RUNNING after the execution span ends unless a real persistent process/worker/automation exists and its heartbeat is evidenced.

## LIVE TRANSPORT
Supabase table: `public.gpos_mission_events`
- append-only event stream;
- RLS enabled;
- no public client write policy;
- Cockpit reads through authenticated `gpos-cockpit` service path;
- latest event per `mission_key` is the current mission state;
- history remains available for timeline/recovery.

Core fields:
`mission_key, project, task, road, verified_percent, state, just_completed, current_next, blocker, source, source_ref, stale_after_seconds, event_at`

## COCKPIT BEHAVIOR
Cockpit v0.2 backend returns:
- infrastructure health;
- latest Worker2 job/receipt;
- all latest Mission Pulse states;
- active mission count;
- heartbeat age;
- stale/slacking derivation.

Android v0.2 design:
- persistent notification surfaces up to three highest-urgency active missions;
- dashboard lists all mission states with % / road / done / next / blocker / heartbeat age;
- read-only in this maturity slice;
- arbitrary execution remains forbidden.

## CURRENT PROOF
- Mission event stream created with RLS enabled.
- Cockpit backend protocol advanced to `gpos-cockpit/0.2.0` and reads Mission Pulse.
- Two grounded specimen missions seeded:
  - GPOS Cockpit Mission Pulse integration;
  - Retro Grand Console P2 clean-copy preparation at 75% HOLD from Owner-provided cross-chat evidence.
- Android v0.2 source lives on GitHub branch `cockpit-v0.2-mission-pulse`.
- GitHub compile/hash proof is currently in progress at time of this checkpoint.

## SIGNING HOLD
The installed Cockpit v0.1 was built with an ephemeral GitHub debug signer. Do not blindly install a later GitHub debug APK over it.

Before v0.2 installation, move the canonical Cockpit build onto a persistent GPOS signing road so future updates preserve package identity and can update in place.

## NEXT PROOF
1. Complete v0.2 compile/hash proof.
2. Build/sign v0.2 through persistent GPOS phone signing road.
3. Install with deliberate v0.1 replacement strategy.
4. Approve new Cockpit RSA identity if uninstall/reinstall is required.
5. Verify real notification shows live mission milestones and stale/HOLD states.
6. Verify a materially different long job in another chat emits Mission Pulse without Owner prompting.

## BOUNDARY
Mission Pulse is visibility/transport for existing long-job heartbeat doctrine. It is not a new department, authority, scheduler, or execution engine.
