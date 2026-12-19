# Reminder v0.1 — Android phone only

A deliberately small, old-school reminder app: **classic notebook inside, quietly persistent mouse outside**.

## What v0.1 contains

- Opens on the **current month**.
- Direct month selection + typeable year + previous/next month buttons. No mandatory swipe navigation.
- Tap a day to open a lined **1970s-school-notebook-style day page**.
- Reminder time is **typed** (`2:30` + AM/PM), not chosen by a spinning time wheel.
- User-entered reminder title/note is displayed with Android's cursive typeface; navigation stays readable serif/print.
- Reminders are stored locally in SQLite. No account, cloud, analytics, ads, or Internet permission.
- Android notification is always the baseline alert.
- Optional floating mouse overlay:
  - starts by peeking from an edge;
  - after 2 minutes, relocates and pulses;
  - after 5 minutes, makes one short run and can say **“Oi mate, stop ignoring me.”**
  - tap mouse = open reminder;
  - X = explicitly acknowledge/dismiss reminder.
- **Oi Mate mode** can be turned off.
- **Dirty laundry basket** shows overdue unfinished reminders.
- Reboots reschedule future reminders.
- Settings link to Android's real notification sound/vibration controls.
- Mouse preview mode compresses the sequence to 2 sec / 5 sec for testing.

## Android permissions

v0.1 intentionally uses explicit user-visible Android permissions:

- Notifications (`POST_NOTIFICATIONS`) on Android 13+.
- Alarms & reminders (`SCHEDULE_EXACT_ALARM`) for precise timing when Android grants it.
- Display over other apps (`SYSTEM_ALERT_WINDOW`) for the mouse.
- Foreground service permission for a visible active mouse cue.
- Boot completed permission to restore scheduled reminders after reboot.

If exact-alarm access is not granted, v0.1 falls back to an inexact alarm and tells the user timing may be delayed. If Android refuses the mouse overlay service, the ordinary notification remains the fail-safe.

## What is intentionally NOT in v0.1

- Recurring reminders / Scheduler project.
- Accounts or cloud sync.
- AI.
- Habit tracking or productivity scores.
- Black/white theme switch.
- Per-app volume percentage. Android's real channel sound/vibration settings are used instead of faking a control that may not have authority over system volume.
- Public-store packaging/polish.

## Build status

**Source slice:** complete for v0.1 prototype.

**Verified here:**
- 13/13 static project checks pass (`python tools/verify_project.py`).
- Pure-Java calendar/escalation logic tests pass, including leap year, September 2026 grid placement, Toronto date boundary, and mouse stages.

**Not yet verified:** Android compilation / APK / real-phone behavior. The current build workspace does not have Android SDK/Gradle installed. GPOS installation rules intentionally prevented installing a toolchain without separate Owner approval.

## Expected toolchain

The project is configured for:
- Android compile/target SDK 36 (Android 16)
- Android Gradle Plugin 9.4.0
- Java 17+
- minSdk 28 (Android 9)

There is no Gradle wrapper binary in this package because this workspace could not fetch/package it and did not have Gradle installed. The next authorized step is to open/build in an Android Studio environment with the Android 16 SDK and compatible Gradle version available.
