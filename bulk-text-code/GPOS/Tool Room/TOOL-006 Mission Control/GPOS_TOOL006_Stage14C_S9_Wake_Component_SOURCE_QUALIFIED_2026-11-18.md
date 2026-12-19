# GPOS Mission Control / TOOL006 — Stage 14C S9 wake component SOURCE QUALIFIED

**Date:** 2026-11-18 America/Toronto. **Primary CURRENT home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`. **Linked Job003 home:** `/GPOS/Tool Room/Grandma Hands/Job003/`.

## Owner meaning
Prepared a real but **disabled, source-only Android wake-component candidate**, not another cloud controller, phone installation, APK release or running push service. It could eventually receive an FCM data-only hint and, **only after a separate HTTPS authenticated one-use claim and a signed grant**, request one fixed local Termux start of the previously proven Stage13C bounded supervisor. FCM text or arbitrary JSON never authorizes a command. STOP remains a safety requirement of the fixed Termux guard and existing supervisor.

## Confirmed CURRENT and source admission
- Stage13E `AUTOBOOT FULL FIELD PASS` remains the known-good, bounded physical S9 baseline: device-signed READY and matching STOP for session `3b1db3c2-518f-4492-b69b-3d9a5b7c3a53`.
- Existing `gpos-core` v16 SHA `f4e997f67fe353b47f8fd53f1391ad20be88514fd944e0eec2167e81d9e5aaf9` was the latest verified server baseline. This project was not changed by Stage14C.
- Exact original Stage13C supervisor (same bytes as Stage13B): **4942 B**, SHA `9921d659e87d4b869e87e3a04560c0e0cd940a2f72880cf4789c28e3a1a91d51`, re-verified from existing materialized protected source. No original modification.
- Existing original TOOL006 Owner-intent guard continues `HOLD_UNAUTHENTICATED_ORIGIN`. Chat text and Supabase management connector alone do not create a cryptographically authenticated local TOOL006 principal.
- Existing GPOS Android production route (Mario/Android Application Maker/Pocket Bakery, Donkey/Mayya QA, signing/Spike release) retained. No new repo, cloud provider, Android factory or independent approval system. Private Reminder Dispatch GitHub OIDC method was inspected as an **existing example** of owner-scoped authorization, not copied into TOOL006 or enabled as a wake authority.

## Actual delivered candidate
1. `WakeGate.java` — pure Java strict S9-only grant inspector: fixed S9 ID, `WAKE_SUPERVISED_S9`, exact Stage13C launcher SHA, UUIDv4, 32-character nonce, signed RSA/SHA256 grant, deadline <=60 seconds, future skew restriction. Rejects shell/payload data and wrong authority; no network or device functions.
2. Android source integration candidates: `WakeFcmService.java` receives **only data-only hint** `{schema,ticket_id}` and schedules one unique bounded work item; `WakeClaimWorker.java` requires active Owner compile gate, provisioned signer and Termux identity, calls an independent HTTPS claim, validates signed grant, writes local replay guard before bridge request. `WakeClaimClient.java` uses an **already paired** Android Keystore app key, TLS and non-redirecting signed HTTPS POST to a proposed Core route; it does not enroll itself, generate/print keys or use a service role. `TermuxLaunchBridge.java` checks `RUN_COMMAND` permission and exact pinned installed Termux APK signing certificate, sends only fixed Bash path and fixed script argument. `WakePins.java` has **all enablement fields disabled/empty**.
3. `s9_stage14c_wake_launch_guard_SOURCE_ONLY.sh` — private Termux-side preflight source, not installed. Refuses arguments, STOP missing/unsafe, active LOCK/old boot activation, tampered Stage13C launcher. Only then chains to original Stage13C supervisor. The Android bridge points to this proposed gate, not directly to an unverified script. No auto boot enable.
4. `AndroidManifest.fragment.xml` — exact INTERNET + `com.termux.permission.RUN_COMMAND` only, disabled backup and cleartext, non-exported FCM service, restricted Termux package visibility. Not merged into a protected app.
5. `wake_ticket_core_SCHEMA_CANDIDATE_ONLY.sql` — **unapplied** private-schema companion registration and fixed-action ticket ledger; source-only atomic `UPDATE ... consumed_at IS NULL ... RETURNING` proposed for replay prevention. Requires independently authenticated Owner/host admission and existing Core app-key signature verification before use. No migration applied.
6. `SHA256_MANIFEST.md` plus test sources and `qualification.log` retain exact files, hashes and evidence in original TOOL006 workroom. No ZIP/download needed on Owner phone.

## Proportionate QA, not field tests
- **20/20** Java8/JVM cryptographic, forged-field, wrong-device, wrong-action, expired and wrong-signer checks PASS.
- **22/22** source / manifest / scope / permission / no-automatic-retry checks PASS.
- **9/9** Termux guard source, provenance and fail-closed negative fixture checks PASS.
- Android adapter Java8 compile against **18 local interface stubs** PASS: a *syntactic compatibility check*, **not** Android SDK, Gradle, APK or physical Android 10 runtime acceptance. Native Android package identity, permissions, FCM delivery and RUN_COMMAND effect remain untested.
- `bash -n` exact Termux guard syntax PASS. Total **51/51** bounded test cases; no no-touch end-to-end test has occurred.

## Material HOLDs / what is still missing
- 🟠 ChatGPT → existing TOOL006 **Owner ingress authentication** still needs a genuine trusted host principal. The Reminder OIDC route is a pattern, not an installed TOOL006 bridge.
- 🟠 Existing Core v16 has **NO** `/hands-s9/wake-claim` route, no private wake-ticket table, no production grant signer and no verified Android app public-key enrollment; the candidate fails closed. Server atomic consume, source signer, host scope must be implemented and qualified separately.
- 🟠 No pinned S9 Termux APK signing-certificate SHA has been collected. `RUN_COMMAND` permission gives the receiving Android app broad privilege **at the OS level**, even if GPOS code voluntarily permits one script. Need exact app signer, revocation and tamper threat review, and Owner permission to set Termux `allow-external-apps=true`.
- 🟡 FCM is reported no-charge for Cloud Messaging, but no Firebase project, `google-services.json`, tokens or push sender was configured. FCM Android delivery can be delayed during Doze; one-minute tickets will safely expire, not guarantee immediate service. No billing enabled.
- 🟣 No APK build/install, signer change, external-app permission, Android settings edit, cloud migration/Edge Function deployment, credentials, S9 reboot/worker, remote job or scheduled service is authorized by this **source-build GO**. `OWNER_WAKE_ENABLED=false` and blank pins enforce no launch by accident. Original Stage13C files, keys and STOP kept unchanged.

## Exact next production task (not Owner courier)
Under a separate GO for protected Core work, qualify an **additive, exact-S9-only** existing Core v16 wake-claim/issuer route and owner-scoped admission bridge, with a private atomic one-use ledger and app-key pairing contract. Keep the Android component disabled until the signer and app identity are proven. Only then use existing Android Application Maker/Pocket Bakery to compile an APK without changing protected production signing, run Donkey/Mayya and Spike safety gates, and request the Owner's explicit approval for a single controlled installation and permission grant. One real S9 field test must show: authenticated chat approval → expiring ticket → background push → verified claim → fixed launcher → signed READY → one approved `PPF_DISK_STATUS` `{}` → matched STOP. No per-command Termux paste/screenshot and no arbitrary shell.

## GPOS and DM / character gate
**GPOS OPINION:** 🟢 bounded source produced and QA passed; 🟠 end-to-end/authentication missing; 🟣 protected install/release HOLD. **DM OPINION:** agrees on the source direction but independently rates the broad Android `RUN_COMMAND` permission as a material security seam; do not move to phone installation until sender pinning, true backend consume and revocation are demonstrated.
**Tom + Gulchatay:** fixed ticket, signer, expiry, replay, STOP and code pin; not FCM trust. **Mario:** preserved original Core/client. **Jerry:** zero Owner downloads/pastes/screenshots; no false native claims. **Marusya:** this SOURCE-ONLY Stage14C is additive, does not supersede Stage13E FULL FIELD PASS or Stage14B 28/28 planning contract.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate: an FCM push hint is not command authorization; atomic server consume + signed app-bound grant + fixed Termux launch and native STOP is the reusable admission pattern. Candidate only, dedupe/appraisal by existing Dobby/Gertruda/Bone Smuggler; **no Bone or XP awarded**.

## References
- Termux official RUN_COMMAND wiki: https://github.com/termux/termux-app/wiki/RUN_COMMAND-Intent
- Firebase Android receive and background constraints: https://firebase.google.com/docs/cloud-messaging/android/receive-messages
- Firebase Cloud Messaging pricing: https://firebase.google.com/products/cloud-messaging
