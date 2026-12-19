# GPOS — Grandma S9 Hands / Job003 / Stage 9 source shelf: Core v5

**Local date:** November 16, 2026, America/Toronto (November 17 UTC). **Existing home:** `/GPOS/Tool Room/Grandma Hands/Job003/`. **Classification:** LIVE AUTHENTICATED SOURCE-SHELF DEPLOYMENT + CONNECTOR READBACK, not S9 file staging, installed APK, worker activation, PPF field execution, completed Stage 9 or released bakery.

## MY ENGLISH / what actually changed
Existing `gpos-core` Edge Function advanced from **ACTIVE v4** to **ACTIVE v5**, adding S9-device-bound, authenticated GET source endpoints for exactly three original files needed by the existing PPF / S9 Hands integration. Existing Core v4 source was retained byte-for-byte within the new function; the new source-readback check confirmed the deployed code equals the additive candidate. No new controller, UI, worker process, cloud job admission, background polling or other application deployed. The Froggy v0.2 recipe was **not** published here.

## Exact live evidence
- Existing Supabase project: `jovkiokgorpwfblcmyce`, function `gpos-core`, original v4 Edge bundle SHA256 `9a61b1555f487a8ef33cb18f36718e208baab7b7348c437bcc81a938b771d2a9`.
- **Deployed v5** Edge bundle SHA256 `09e831910c05f41596d05e1c72eb8566d2a4492a4a6f518ee6217e48f829b7b8`; `ACTIVE`, `verify_jwt=false` unchanged because the existing function uses its own `verifySigned` RSA identity guard. The new routes run only **after** that guard; GET only and pinned to `core-d881358430718cbea4afcb19`. Generic unsigned access is not qualified with a new live negative HTTP request in this turn.
- Verified `deployed_source === candidate_source`, and removing the exact two additions reconstructs the original v4 source. Existing `/poll`, `/receipt`, `/register`, signed old source shelves, existing authentication, original three action families and S9 PING remain unchanged in source.
- New routes (source bytes only):
  - `/hands-s9/ppf/v01/ppf.py` — 3780 bytes, SHA256 `e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b`.
  - `/hands-s9/ppf/v01/gpos_s9_hands_ppf_binding_v01.py` — 8441 bytes, SHA256 `2a8edb6f2bf693b730c3f41ad9576893c8c1309ffe246a94f7b7fecbf887e2f8`.
  - `/hands-s9/ppf/v01/gpos_s9_hands_ppf_session_v01.py` — 5197 bytes, SHA256 `6aa5e5578ef9743c73ec6d65be2d5ee9779b4d99ee056e79eee6601a70ef5213`.
- Cloud read-only check after deploy: S9 registered enabled, `last_seen=2026-11-17 01:41:47.305+00`; **two historical done jobs, zero queued or claimed**; no job enqueued for Stage 9.
- DB CHECK constraint readback unchanged: original three device action families remain, and only S9 PING is additionally admitted. `LIL_BAKER_PREFLIGHT` is **not** yet admitted.

## Local preflight / held boundary
- Exact original three source files recovered from their existing Library locations; materialized copies verified with standard `sha256sum` and byte counts.
- One-time S9 signed-only `stage_s9_ppf_v01.sh` prepared as a **source-only candidate**: exact hardcoded routes, S9 RSA signing, pinned hashes and byte sizes, no overwrite, private staging under `$HOME/GPOS/Hands/PPF_v0_1`, no PPF execution or APK work. 11/11 disposable Linux tests PASS; Stage 9 shell script SHA256 `4dd80ddb64354d15c5c7e02466d02eea5f85504109a0d629bbd9148100aa22cd`. **Not field-run, not served as an endpoint, not manually couriered.**
- Original Stage 7 integration: local 81/81 tests PASS; Stage 8: real authorized S9 session PING matched cloud receipt PASS. These are separate qualification layers; no false promotion to full autonomous bakery.
- Source staging still needs a permitted practical S9 handoff; the old 10-minute session expired and existing PING/TOOLS client cannot install the source by itself. A fresh signed S9 GET and S9-local readback must be verified before permitting a new job action. No more giant owner copy/paste requests or bypass of blocked Froggy v0.2 recipe deployment.

## Current judgment and handoff
**🟢 GREEN:** Existing S9 Core source shelf expanded and verified v5; original Core logic preserved; three exact source files available behind existing S9 signed authentication.
**🟡 YELLOW:** Signed GET, identity denial and no-overwrite staging are candidate-tested, not physically qualified on S9 for these new routes.
**🟠 ORANGE:** No PPF on-device installation/execution evidence, no hands-free activation, no real PPF receipt.
**🟣 PURPLE:** Phone-side staging, new job action/schema, native baking/signing/release remain separate Owner approvals and compatibility/permission checks. Froggy recipe delivery remains subject to its existing previous deployment safety restriction.
**NEXT:** Reuse permitted existing S9 signed-get delivery and stage exact pinned source on S9 without Owner acting as a manual file courier; field-check hash and real signed HTTP response; then qualify a restricted `LIL_BAKER_PREFLIGHT` cloud action only after the receiver is actually installed/eligible and separately authorized. Never queue unreceivable jobs.

## Roles / mining
Mario/Luigi: real existing Core source shelf reused, no new infrastructure. Jerry: differentiate subsystem source files from APK, cloud-delivery readiness from on-phone staging and no manual courier; caught a text-reader end-of-line hazard and faulty temporary checksum implementation before deployment. Marusya: retain this additive checkpoint in Job003 and preserve Stage 8 GREEN. Dobby/Gertruda/Bone Smuggler: candidate `Library text read view truncates terminal LF; preserve bytes and hash before deployment` and `deploy guards can catch their own defects; stop before mutating production`. Dedupe/appraise, no fabricated Bone ID/XP.

### 🦴 BONE WATCH / MINING FINDINGS
Candidate: source-delivery progress must be proven independently from actual phone staging and actual execution; the old source/receipt path proves useful only when joined to verified source bytes, the exact device identity and permission gate. No Bones or XP awarded.
