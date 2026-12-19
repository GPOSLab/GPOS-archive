# REMINDER / SCHEDULER — CURRENT PROJECT CHECKPOINT — 2026-09-19

**Status:** 🟢 CURRENT PROJECT CHECKPOINT / RESUME PACKET / NO NEW CORE AUTHORITY  
**Project:** GPOS Reminder + Scheduler Android  
**Authority route:** Owner → GPOS CURRENT TRUTH / Game Manual / Marusya rule → this bounded project checkpoint → runtime evidence  
**Purpose:** Preserve the minimum verified state needed to continue the Reminder/Scheduler project without relying on conversational memory.

## 1. CURRENT FUNCTIONAL BASELINE
- Functional Android source remains under `Reminder-v0.3-MASTER`; stale v0.1 copies must not take control.
- Current release-candidate metadata is **versionCode 4 / versionName 0.4.0-rc1**.
- Reminder local create, Android notifications, exact-alarm route, authenticated Supabase sync, cloud import, cloud delete reconciliation, update/reschedule, notes, DONE sync, retry queues, and GPOS cloud command CRUD are qualified within the evidence below.
- Scheduler v1 is implemented and emulator-qualified: week/day UI, create/edit/delete event, title/note/start/end/all-day, optional linked Reminder, cloud sync, background sync, and linked delete cascade.
- Scheduler owns event existence; Reminder owns alarm/reminder timing.

## 2. SIX-YELLOW PUSH — CURRENT STATE
Owner authorized autonomous work on the first six YELLOW stages using Grandpa + emulator, with real Samsung qualification deferred only where OEM/device behavior materially matters.

1. 🟢 **Marusya / durable project checkpoint** — complete. This file is the current bounded Reminder/Scheduler resume packet.
2. 🟢 **Android auth + deep-link cleanup** — real-Samsung qualified. App registers `com.gpos.reminder://auth-callback`; the production HTTPS auth front door handed off to `MainActivity` on SM-G781W; a real normal Supabase Auth refresh token recovered a deliberately blanked access token and authenticated Reminder/Scheduler pulls succeeded. Incomplete or expired/invalid deep-link sessions are rejected.
3. 🟢 **Grandpa-independent command path** — complete for normal GPOS operation while the connected Supabase control plane is available. Private `gpos_bridge` schema exposes narrow Reminder/Event CRUD/list functions to the control plane; `anon` and ordinary `authenticated` roles have EXECUTE=false on all 8 functions. Reminder and Scheduler CREATE/UPDATE/DELETE were qualified through emulator without Grandpa bridge-key invocation.
4. 🟢 **Sync reliability hardening** — real-Samsung qualified for the v1 smoke scope. Persisted 15-minute JobScheduler background sync, foreground/resume sync, retry queues, pending-DONE replay, stable per-install device identity, cloud-wins-after-local-replay conflict rule, unique device-local idempotency indexes, linked event-delete cascade, normal mobile refresh-token recovery, and Samsung background execution are active.
5. 🟢 **Scheduler v1 polish** — emulator-qualified. Week/day navigation includes TODAY and previous/next-day controls; event rows are clickable; editor wording is accurate; linked Reminder deletion behavior is explained honestly. Current v1 limitation: editing an event does **not** automatically move an already-linked Reminder.
6. 🟢 **Version bookkeeping / release checkpoint** — release candidate frozen as `0.4.0-rc1` / versionCode 4.

## 3. AUTH / DEEP-LINK CURRENT STATE
- Android manifest has a BROWSABLE/DEFAULT VIEW intent filter for `com.gpos.reminder://auth-callback` and MainActivity uses `singleTop`.
- Package-manager resolution on emulator proved the deep link routes to `com.gpos.reminder.MainActivity`.
- `SupabaseAuth` checks JWT expiry and can use a stored refresh token to obtain a fresh access token through the normal Supabase Auth refresh endpoint.
- Signup now requests `redirect_to=com.gpos.reminder://auth-callback`.
- Deep-link acceptance requires both access + refresh tokens and rejects expired/invalid access tokens.
- Emulator clean-room deep-link proof previously demonstrated signed-out → deep-link → signed-in immediate Reminder/Scheduler pulls.
- Earlier emulator qualification used an OAuth-bridge refresh token class, which correctly did not prove Android mobile refresh. This has now been superseded by a real Samsung test using the phone's normal Supabase Auth refresh token: the access token was deliberately blanked, the app refreshed it, and authenticated Reminder/Scheduler pulls succeeded.
- All temporary session-bundle/session-token qualification endpoints were removed and redeployed away after use.

## 4. GRANDPA-INDEPENDENT GPOS COMMAND SURFACE
Private schema: `gpos_bridge`.

Functions:
- `create_reminder`
- `update_reminder`
- `delete_reminder`
- `list_reminders`
- `create_event`
- `update_event`
- `delete_event`
- `list_events`

Security:
- schema is not ordinary app authority.
- `anon` EXECUTE = false for all 8 functions.
- `authenticated` EXECUTE = false for all 8 functions.
- fixed Reminder-user ownership is enforced inside the bounded command functions.
- no service-role/admin secret is embedded in Android.

Qualification evidence:
- Direct Reminder CREATE produced a cloud row, emulator import, SQLite UUID match, and live exact AlarmManager entry (`window=0`, exact permission).
- Direct Reminder UPDATE moved the exact alarm; DELETE reconciled locally and removed the pending alarm.
- Direct Scheduler CREATE imported to `events.db` with exact UUID/data; UPDATE reconciled; DELETE left zero cloud/local matches.
- Controlled test rows were removed after qualification.

Operational routing:
**Owner command → GPOS → connected Supabase control plane → private `gpos_bridge` function → user-owned Reminder/Scheduler data → Android sync.**
If that connected control plane is unavailable, HOLD or use an explicitly selected fallback; do not silently divert ordinary project reminders into ChatGPT native scheduled tasks.

## 5. SYNC RELIABILITY CURRENT STATE
- `CloudSyncScheduler` schedules persisted JobScheduler job ID `7304` every 15 minutes with network required.
- `CloudSyncJobService` runs Reminder + Event reconciliation through `CloudSyncCoordinator`.
- JobScheduler history on emulator showed successful background executions while the app was not foregrounded.
- On the real Samsung SM-G781W, the launcher remained the resumed activity before and after forced job `7304`; the background service replayed pending queues and completed authenticated Reminder + Scheduler pulls without foregrounding the app.
- Coordinator order: pending DONE replay → unsynced Reminder replay → unsynced Event replay → Reminder pull → Event pull.
- MainActivity triggers sync on resume with a short duplicate-start throttle and refreshes visible UI after completion.
- Reminder/Event uploads retry up to 3 attempts with bounded backoff.
- Local unsynced rows remain queued in SQLite for later replay.
- Reminder/Event idempotency uses stable per-install `device_id` plus `device_local_id`.
- Unique backend indexes exist on `(user_id, device_id, device_local_id)` for both reminders and events.
- Device identity persisted unchanged across emulator process restart.
- Conflict policy is explicit: replay pending local writes first, then cloud state is authoritative for already-linked rows.
- `reminders.event_id` foreign key is `ON DELETE CASCADE`.
- `markDone` queues pending cloud DONE work and background sync retries it.

## 6. SCHEDULER V1 POLISH / HONEST LIMITS
Qualified emulator UI includes:
- Schedule entry point.
- Week view with week navigation and TODAY.
- Day view with previous day / TODAY / next day.
- Event detail + edit + delete.
- Add Event editor with start/end, all-day, title, note, linked Reminder option, SAVE/CANCEL.
- Linked Reminder timing choices: event start / 10 min / 30 min / 1 hour before.
- Honest help text: linked Reminder is removed if event is deleted; editing event does not move the Reminder yet.
- Event cloud delete occurs before local deletion in the UI path so a cloud failure does not silently lose the local event.

## 7. RELEASE CANDIDATE
Version:
- `versionCode = 4`
- `versionName = 0.4.0-rc1`

Frozen Grandpa artifact:
- `C:\GPOS\APK\RELEASED\Reminder\0.4.0-rc1\Reminder-Scheduler-0.4.0-rc1-debug.apk`
- Size: **4,531,712 bytes**
- SHA-256: **2D7E8A5064D679A957D126E139350CCB0D2C19C212C42511C8C922407BE161D3**

Build evidence:
- Genuine Windows Gradle 9.6.0 build.
- `assembleDebug` → BUILD SUCCESSFUL / exit 0 after final auth hardening.
- Emulator package previously verified as versionCode 4 / versionName 0.4.0-rc1.

This is a **device-qualified release candidate**. The previously-open Samsung auth/deep-link and background-sync smoke tests are now closed. Promotion from `0.4.0-rc1` to a final `0.4.0` label is a separate release-label decision, not a technical blocker.

## 8. SECURITY / PERFORMANCE ADVISORS
Latest Supabase advisor state after migrations:
- 🟡 Security warning only: leaked-password protection disabled. This is pre-existing/non-blocking for this RC and was not silently changed.
- 🟡 Performance info only: `reminders_event_idx` currently unused; expected while no live linked-event workload exists. Do not remove based on zero-use during this small qualification sample.
- No new RLS/security defect was reported from the Scheduler/command-surface migrations.

## 9. FROZEN / DO-NOT-REGRESS
- Do not rewrite the proven Reminder alarm/sync engine merely to add Scheduler features.
- SQLite remains authoritative for local Android alarm execution; Supabase remains shared sync/backend layer.
- Scheduler owns event existence; Reminder owns bother/alarm timing.
- Do not use ChatGPT native scheduled tasks for ordinary Reminder/Scheduler requests in this project context unless the Owner explicitly asks for a ChatGPT task.
- Do not expose or embed service-role/admin secrets.
- Do not touch Beerlicity Supabase/Netlify while working this project.
- Do not call a real-device-dependent item GREEN merely because emulator proof passed.

## 10. OPEN ITEMS / NEXT REAL GATES
The first-six functional scope is now fully GREEN.

No Samsung gate remains. The only optional hardening item carried forward is:
1. 🟡 **Optional security hardening decision:** Supabase leaked-password protection remains disabled.

A literal confirmation-email inbox click was not separately generated because the existing Reminder account is already confirmed; instead the production HTTPS→custom-scheme handoff was exercised on the Samsung and the real mobile refresh-token lifecycle was forced and passed. This closes the technical auth gate without inventing a new account.

## 11. NEXT PROJECT ROUTE
Stage 1–6 are now fully GREEN. The project may move to the Owner-selected PURPLE work (Scheduler v2 / family sharing / external calendar integrations / further natural-language scheduling expansion) without reopening proven v1 foundations.

## 12. MARUSYA / R&D RECEIPT
- Emulator is a valid qualification substitute for most Android wiring, but not for OEM battery policy or a real email-client confirmation flow.
- UIAutomator hangs are test-tool failures; independent DB/cloud/UI evidence must decide product pass/fail.
- Source/schema snapshots can become stale within an active build; current migration/schema evidence must be refreshed before declaring mismatch.
- Test credentials must match the production credential class: an OAuth Server refresh token is not evidence for the Android app's normal Supabase Auth refresh path.
- Private control-plane CRUD can remove Grandpa from the normal GPOS scheduling path without embedding an admin/service secret in Android.
- No new GPOS Core rule, gate family, department, character, memory system, or scheduler architecture is created by this checkpoint.

**Resume shorthand:** CURRENT TRUTH → Game Manual / Marusya rule → this project checkpoint → verify live runtime where changed → finish Samsung smoke gates or proceed only within already-GREEN scope.
## 13. SAMSUNG REAL-DEVICE CLOSURE — 2026-09-19
Device: **Samsung SM-G781W / RFCRC15CCPT**.

Upgrade / preservation:
- Phone was still on versionCode 1 / versionName 0.1 before closure.
- A reversible pre-upgrade backup of Reminder DB/auth/device-identity state was created on Grandpa.
- Frozen `0.4.0-rc1` was installed in place with `adb install -r`; no uninstall/data wipe.
- Post-upgrade package reports versionCode 4 / versionName `0.4.0-rc1`.
- `reminders.db` integrity = `ok` with 14 local rows at the closure checkpoint.
- `events.db` integrity = `ok`; the one stale local event was reconciled away because cloud events were empty.
- Nine old local rows without cloud IDs were replayed once through the hardened queue. Exact `(trigger_at,title)` duplicate audit in Supabase returned zero duplicate groups.

Auth / deep link:
- Cold launch after upgrade authenticated successfully (`signedIn=true`) and Reminder/Scheduler pulls completed.
- Normal mobile-refresh proof: access token was deliberately blanked while preserving the Samsung's real Supabase Auth refresh token; restart recovered authentication and completed Reminder + Scheduler pulls with no refresh failure.
- HTTPS handoff proof: opening `https://gpos-reminder-auth.netlify.app/#error=SamsungSmoke` routed through the deployed auth-front-door JavaScript to `com.gpos.reminder://auth-callback`, leaving `com.gpos.reminder/.MainActivity` as the resumed activity. The harmless error payload did not mutate the live session.
- Temporary refresh-test backup inside app storage was removed after success.

Background sync:
- Reminder was put in background; Samsung launcher was confirmed as `topResumedActivity`.
- JobScheduler job `7304` was forced while Reminder remained backgrounded.
- Background service executed pending-DONE replay, unsynced Reminder replay, unsynced Event replay, Reminder pull (14 rows), and Scheduler pull (0 rows).
- Samsung launcher remained resumed after the job, proving the sync did not foreground Reminder.

Result:
- 🟢 Stage 2 real-device gate closed.
- 🟢 Stage 4 real-device gate closed.
- 🟢 First-six scope fully GREEN.

