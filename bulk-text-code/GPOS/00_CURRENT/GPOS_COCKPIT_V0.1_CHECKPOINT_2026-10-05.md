# GPOS COCKPIT v0.1 — BUILD CHECKPOINT — 2026-10-05

**Status:** 🟢 SOURCE BUILT / CI GREEN / APK PROVEN / 🟡 DEVICE RUNTIME NOT YET PROVEN

## Purpose
First Android Cockpit slice: read-only phone control-tower visibility through a persistent notification plus one dashboard screen.

## Backend
- New bounded Edge Function: `gpos-cockpit` v1.
- Scope: signed read-only `/status` only; unauthenticated `/health` only.
- Uses existing GPOS Core RSA device identity/approval model; no Supabase service-role credential is embedded in the APK.
- Returns sanitized Phone Relay, Worker2, Windows-via-Worker2, latest job and latest receipt state.
- No arbitrary command execution or Windows control authority added.

## Android app
- Package: `com.gpos.cockpit`
- Version: `0.1.0` / versionCode 1.
- Min SDK 26; target/compile SDK 35.
- Android Keystore RSA identity generated on first run.
- First launch registers through existing `gpos-core/register` and remains PENDING until explicit device approval.
- Foreground service refreshes status every 60 seconds and maintains a persistent LOW-importance notification.
- One-screen dashboard refreshes while open.
- Boot receiver attempts to restore the status service after reboot; OS restrictions may require opening the app.
- v0.1 is deliberately read-only. Existing Wake Worker2 / exact CHA Organ-001 controls are not exposed yet.

## Build proof
- Repository: `GPOSLab/GPOS-Reminder-Dispatch`
- Lab branch: `cockpit-v0.1-lab`
- Draft PR: #5.
- GitHub Actions run: `37380968377`.
- Build result: `BUILD SUCCESSFUL`; 32 actionable tasks / 32 executed.
- Artifact: `GPOS-Cockpit-v0.1-debug`.
- APK size after extraction: 18,769 bytes.
- APK SHA-256: `1ebc040e9dc2702dde45260706f58cc66415f895533e53043a7f9bc14217946c`.
- Local structural identification: Android package with APK Signing Block.
- Uploaded GitHub artifact ZIP SHA-256: `0d3438351263b334735cac7e4b5b247a190b273210ea8c42de9017f0b0bc9f85`.

## Honest boundary
This checkpoint does NOT prove:
- installation on the S20 FE;
- notification permission acceptance;
- Android foreground/background survival;
- first-run RSA registration and approval;
- signed `/status` round-trip from the real phone;
- reboot survival;
- 24-hour Samsung background survival.

## Next exact gate
`INSTALL TEST APK → OPEN → ALLOW NOTIFICATIONS → REGISTER PHONE RSA DEVICE → APPROVE EXACT core-* DEVICE → REFRESH → REQUIRE REAL GREEN STATUS → VERIFY PERSISTENT NOTIFICATION → REBOOT/BACKGROUND TEST → 24-HOUR SURVIVAL`

## Security note
Existing Supabase advisory remains open: eight legacy Factory F1 tables have RLS disabled. Cockpit does not read those tables directly from the APK; the server-side status function uses the service role and emits only a sanitized snapshot. Do not enable RLS blindly without policies.
