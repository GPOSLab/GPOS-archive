# GPOS REMINDER PROJECT — CURRENT

**Date:** 2026-09-14  
**Project:** Reminder + Scheduler family  
**Current active child:** Reminder v0.1 — Android phone only  
**Status:** 🟡 BUILT SOURCE PROTOTYPE / STATIC + LOGIC PROOF PASSED / ANDROID BUILD + DEVICE PROOF PENDING

## Owner problem
Ordinary reminders are easy to miss, bury, silence, dismiss, or forget while focused on something else. The app should be hard to accidentally forget but easy to deliberately acknowledge.

## Product identity
**Classic notebook inside. Quietly persistent mouse outside.**

The inside is intentionally conservative: current-month calendar, direct month/year selection, day page with notebook lines, typed time, handwritten-looking user note text. The outside behavior is unusual: an optional small mouse attention cue that peeks, later relocates, and only after prolonged ignoring briefly runs and may say “Oi mate, stop ignoring me.”

## Locked v0.1 boundaries
- Android phone only.
- One-time reminders only; recurring Scheduler is deferred.
- Current month is the opening view.
- Direct month dropdown/select + typeable year + previous/next arrows; gestures are optional, not required.
- No wheel-style time picker; user types time.
- Cursive is for user-written reminder text only, not navigation/controls.
- Normal Android notification remains mandatory baseline/fail-safe.
- Mouse overlay is additive and permission-gated.
- Dirty-laundry basket represents overdue unfinished reminders.
- Oi Mate behavior is optional/toggleable and rare, not continuous harassment.
- No accounts, cloud, ads, analytics, AI, habit tracker, or Internet permission.
- No fake per-app volume control in v0.1.

## Attention escalation v0.1
1. Reminder fires: notification + configured Android sound/vibration.
2. Mouse peeks from an edge if overlay access exists.
3. ~2 min ignored: relocate + gentle pulse.
4. ~5 min ignored: one short run; optional “Oi mate, stop ignoring me.”
5. Mouse remains a quiet cue until explicit acknowledgement.
6. Tap = open reminder; X / DONE = acknowledge and remove.

Preview mode uses 2 sec / 5 sec timing for testing.

## Technical choices
- Local SQLite storage.
- AlarmManager with exact scheduling when special access is granted; inexact fallback otherwise.
- POST_NOTIFICATIONS on Android 13+.
- SYSTEM_ALERT_WINDOW for overlay.
- specialUse foreground service for visible persistent overlay cue.
- Boot receiver reschedules future reminders.
- Android notification remains fallback if overlay service start is blocked.

## Evidence
- Dirty 13 static project verification: 13/13 PASS.
- Pure-Java calendar/escalation tests: PASS.
- Android SDK/Gradle compile: HOLD — toolchain absent in current workspace; no installation authorized.
- Real Android phone test: HOLD until successful build/install is explicitly authorized.

## Deferred
- Scheduler / recurring reminders.
- B/W theme.
- Custom sound library and volume-percentage investigation.
- Multiple simultaneous mouse overlays.
- Store/public distribution and mascot naming/IP review.

## Current next action
Build/compile with an Android 16-compatible Android Studio toolchain, then install on the Owner's Android phone and run bounded real-device tests. Installation/toolchain changes remain behind explicit Owner approval.
