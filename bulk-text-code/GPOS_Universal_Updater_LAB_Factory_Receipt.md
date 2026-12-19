# GPOS Universal Updater v0.1 -> v0.2 LAB — Factory Flight-Test Receipt

Date: 2026-10-15 (UTC)
Scope: Isolated GPOS Universal Updater in-place Android self-update demonstration. Does not change other applications.

## Evidence
- Build branch: `GPOSLab/GPOS-Reminder-Dispatch` / `gpos-universal-updater-lab` (private).
- Paired build GitHub Actions: `38805958801` — PASS.
- Live HTTPS release endpoint test GitHub Actions: `38806759455` — PASS.
- APK application ID: `com.gpos.updaterlab`; `versionCode` 1 -> 2.
- Shared ephemeral QA signer SHA-256: `5c00b7294779ef0194acb301748e14fa6d74e62b4fbfec53c83b2614f4c0f8f5`.
- v0.1 bootstrap APK: 16504 bytes; SHA-256 `bbd0d7e1c9bc896714d150622e14b391d1921d71731df3fb9fd94bca0045f868`.
- v0.2 upgrade APK: 16504 bytes; SHA-256 `2d4a09df4be7359f608cb2448cb09eb5a175de12355226224cba9f063996217a`.
- Both APK signatures verified: Android APK Signature Scheme v2.
- Both launch labels verified: `GPOS Updater LAB`.
- Remote manifest: schema, channel, app ID, code, SHA-256, APK size checked over HTTPS.
- Remote probe: server-side integrity PASS.
- Remote update APK downloaded by GitHub runner: byte count and SHA-256 PASS.
- Client code gates: HTTPS allowlist, no redirects, maximum bytes, SHA-256, package identity, version increment, signer equality, private cache, explicit Android installer approval.

## Remaining gate
- Real-device installation of v0.1, update request and v0.2 native install outcome NOT YET PROVEN.
- Offline/untrusted-network/permission-denied cases require additional phone QA.
- The signing key is ephemeral, not backed up as a long-lived production release identity. Subsequent updates require new planned signing infrastructure.
- Release endpoint is temporary, token-protected for LAB rather than production-grade user authentication, and stops serving after 2026-10-22 23:59 UTC.
- No silently installed apps and no Materials Factory app modification.

## GPOS ratings
- 🟢 Source/Java build: PASS
- 🟢 Android package/signature and same-signer update eligibility: PASS
- 🟢 Manifest and APK live HTTPS delivery: PASS
- 🟡 Owner device install and upgrade: PENDING
- 🔴 Commercial/universal production release: HOLD
