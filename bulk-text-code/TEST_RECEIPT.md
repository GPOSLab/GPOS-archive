# Reminder v0.1 — Test Receipt

Date: 2026-09-14

## Dirty 13 static verification

1. PASS — Android app module exists.
2. PASS — targetSdk 36.
3. PASS — POST_NOTIFICATIONS declared.
4. PASS — SCHEDULE_EXACT_ALARM declared.
5. PASS — SYSTEM_ALERT_WINDOW declared.
6. PASS — RECEIVE_BOOT_COMPLETED declared.
7. PASS — overlay foreground service declares specialUse + permission.
8. PASS — boot receiver is present for rescheduling.
9. PASS — reminders persist in SQLite.
10. PASS — no INTERNET permission and no external app dependencies.
11. PASS — reminder time is typed; no TimePicker wheel.
12. PASS — Oi Mate behavior is user-toggleable.
13. PASS — notification posts before overlay launch and remains fallback if background FGS launch is blocked.

**Result: 13/13 PASS.**

## Pure Java logic proof

PASS — leap February 2028 = 29 days.  
PASS — September 2026 = 30 days.  
PASS — September 1, 2026 maps to Tuesday / Monday-first column 1.  
PASS — Toronto start-of-day conversion preserves September 14, 2026.  
PASS — actual mouse stages: peek at start, relocate at 2 min, Oi Mate stage at 5 min.  
PASS — preview Oi Mate stage at 5 sec.

## HOLD

Android compilation, emulator testing, APK generation, and physical-device testing were not performed because the current workspace has no Android SDK/Gradle toolchain. No new toolchain installation was authorized under the GPOS Owner hard gate.
