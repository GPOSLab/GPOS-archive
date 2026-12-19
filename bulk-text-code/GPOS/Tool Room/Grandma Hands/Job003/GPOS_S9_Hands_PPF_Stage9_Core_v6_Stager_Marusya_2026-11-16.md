# GPOS / Grandma Hands / Job003 — Stage 9 Core v6 signed stager checkpoint

**2026-11-16 America/Toronto (2026-11-17 UTC).** Existing durable home: `/GPOS/Tool Room/Grandma Hands/Job003/`.
**Evidence class:** LIVE CORE DELIVERY DEPLOYMENT + independent source readback + ISOLATED BOOTSTRAP QA. **NOT YET S9 PHYSICAL STAGING OR PPF RUNTIME QUALIFICATION.**

## Practical result
Owner GO: put existing Pocket Pockin' Finger subsystem source onto actual Grandma S9 using established S9 authenticated delivery, no new UI, no manually moved ZIP/PY, no Froggy source/release, no replacement factory. Existing `gpos-core` advanced from v5 to **ACTIVE v6** with one additional device-authenticated signed GET-only source route, `/hands-s9/ppf/v01/stage_s9_ppf_v01.sh`. The existing three PPF source routes, Core PING/receipt, S9 identity guard and cloud action constraints are preserved. No new allowed action, job insert, recipe or APK build.

## Cloud live receipt
- Supabase project `jovkiokgorpwfblcmyce`, Edge function `gpos-core` ACTIVE **v6**.
- Prior v5 Edge SHA256 `09e831910c05f41596d05e1c72eb8566d2a4492a4a6f518ee6217e48f829b7b8`.
- Deployed v6 Edge SHA256 `22484543ed7fbf794f5cdd051ac7a8f10cc167b3ed1b21d90aeecaeb3b2a6dcb`.
- Retrieved active function source exactly matches authored deployment; removing the inserted route entry and MIME refinement reconstructs v5 original source. Existing RSA signed-device authentication remains required before the new route, pinned to `core-d881358430718cbea4afcb19`.
- New route serves `stage_s9_ppf_v01.sh` 2268 bytes SHA256 `4dd80ddb64354d15c5c7e02466d02eea5f85504109a0d629bbd9148100aa22cd`.
- At live independent readback `2026-11-17 02:41:03 UTC`, S9 total jobs two, both earlier done, **zero queued/claimed**. No job queued or received under Stage 9 yet.

## Prepared one-time phone bootstrap
- Existing Job003 home now contains `stage9_phone_bootstrap_command.sh`, a ~763-byte one-time Android Termux command using the S9 private key locally to sign a GET for the trusted staging script, fetch into private temporary file, compare exact hash *before* executing it, then clean up the temp file.
- The staged script uses three hardcoded S9-only authenticated GET routes; each file SHA256 and byte size are checked before a private, no-overwrite staging into `$HOME/GPOS/Hands/PPF_v0_1`. It never runs PPF or bakery, touches signers, installs APK, changes cloud job permissions, or starts a daemon.
- Locally executed a disposable QA sequence with real generated RSA signer, stubbed curl, exact original source fixtures: shell syntax PASS, tampered bootstrap rejected before staging, first staging PASS with all three file SHA256 verified, second staging refused overwrite, and no leftover temporary bootstrap files. This is LOCAL QA, not phone field evidence.

## CURRENT stage and next handoff
- 🟢 Stage 8: authenticated same-job real S9 PING receipt PASS (`bb9c1468-cd72-47f5-a80e-01c68eb64c51`). Preserve.
- 🟢 Stage 9 cloud signed-source shelf ACTIVE v6 and readback verified.
- 🟡 Stage 9 physical S9 staging: **WAITING OWNER BOOTSTRAP SCREENSHOT**. Do not claim field PASS merely because endpoint is deployed.
- 🟠 Stage 9 PPF execution: not performed; Froggy v0.2 approved source itself still not on S9 and is under separate prior source-delivery restriction. PPF project manifest/recipe is not staged.
- 🟣 Core admission of `LIL_BAKER_PREFLIGHT`, install, signing, bakery build/release, periodic automated receiver remain HOLD until separately qualified and authorized.
- **Next:** Owner runs provided one-time signed bootstrap in existing Termux, returns only `S9_PPF_SOURCE_STAGED_ONLY_NO_EXECUTION` or HOLD screenshot. GPOS verifies authenticated `last_seen` and exact source-staging evidence, then advances to the next bounded gate. No extra manual file courier.

**Jerry:** preserve no-interface/no-routine-file-burden distinction; staging is not execution. **Mario/Luigi:** use existing authenticated S9 source route, not retired Grandma Relay or stale APK shelf. **Marusya:** same Job003 home; additive checkpoint does not supersede the Stage 8 field PASS or the v5 deployment history. **Dobby/Gertruda/Bone Smuggler:** candidate reproducible bounded bootstrap pattern; dedupe/appraise only, no new Bone/XP.

## BONE WATCH / MINING FINDINGS
Candidate learning: a verified signed source shelf plus a pinned one-time script can stage subsystem source without copying ZIP/PY through Owner, provided it refuses tampered/bootstrap bytes and overwrites. On-device field verification still needed. No new Bone/XP.
