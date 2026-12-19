# GPOS TOOL006 / Grandma's Hands Job003 — Stage14D S9 claim-verification source candidate

**Date:** November 21, 2026 (America/Toronto).  **Existing authoritative home:** `/GPOS/Tool Room/TOOL-006 Mission Control/` with Job003 pointer `/GPOS/Tool Room/Grandma Hands/Job003/`.  **Work class:** bounded ADDITIVE source-only engineering, not native Android build, production cloud deployment or remote execution. Owner's request: use proven Samsung S9 one-paste Termux/Lil Baker route to finish Grandma's Hands; no new factory and no repeated calculator/oven qualification.

## MY ENGLISH — what progressed
The real S9 CDT Tools v2.1 calculator and converter were accepted as running in full-screen and Samsung pop-up view on November 20. The delivery road is accepted: a copyable chat command, single paste into S9 Termux, existing Lil Baker on-phone bake, staging to existing TEST APK folder, separate Owner-controlled install. The old Android 35 jar error was a PATH lookup, not lack of installed SDK; don't retest it for another calculator.

But baking a doorbell won't make it secure or functional without the cloud landlord. This Stage14D advance addresses **one actual missing plumbing component**: cryptographically validate a registered S9 companion app's claim according to the unmodified Stage14C Android client contract. It does NOT provide authenticated owner ticket issuance or trigger a wake, so do not paste it in Termux or treat it as an APK.

## Actual artifacts created
- `Stage14D_S9_ClaimVerifier_SOURCE_ONLY.mjs`: importable WebCrypto-compatible server-side claim verifier. Validates exact fixed POST path and canonical Android request bytes, one S9 identity, UUIDv4, 32-hex anti-replay request nonce, 10-second timestamp skew, previously enrolled/active RSA SPKI certificate hash, SHA256withRSA signature over the exact Stage14C canonical request. Uses internal WeakSet to refuse externally fabricated verification-receipt objects. `claimOnce()` requires injected **actual atomic SQL consumer**, does not provide or fake one. `grantCanonicalBytes()` matches Stage14C WakeGate newline format, does not sign the grant. `issueWakeTicket()` ALWAYS rejects `HOLD_UNAUTHENTICATED_ORIGIN` because there is no trusted Owner ingress yet.
- `Stage14D_S9_ClaimVerifier_TEST.mjs`: 16 real Node v22 isolated WebCrypto + deliberately hostile mock cases; 16/16 PASS. Synthetic 2048-bit RSA ephemeral pairs, no real keystore or private production key. Tests include valid signature, absent issuer, wrong path/device, altered body, noncanonical JSON, stale time, disabled companion, public-key fingerprint mismatch, missing registry, forged receipt rejection, missing atomic consumer, simulated one-use/replay, exact grant canonicalization, expiry and wrong-launcher rejection.

SHA-256 (local outputs):
- Claim verifier: `ae143ce8e35b7add0877d4214a06b1bdf496ad3c90e6dee93d9d23bbdca330fb`.
- Test: `fe69fe920c1991930230f15ae6494b2b0e5287456e7b427f4f0f96635c6ced08`.

## Real original source and stage provenance
- Stage14C `WakeGate.java` SHA-256 `d4f992d7e6c3f3be5f9019263ad89b38c8366f9c7a9b69254d8a09b65777cfab` unchanged.
- Stage14C `WakeClaimClient.java` SHA-256 `e4b283c9d5c8cc265bd3fe095e2d139ecfb04f4346570479e0ff8c1259122f93` unchanged.
- Stage14C private schema candidate SQL SHA-256 `0bd172647795e26fbe97e3b471253f592fe8b81ede6c4ab1f636829f6318701f` unchanged and **NOT APPLIED**.
- Read-only actual `gpos-core` source remains ACTIVE **v16**, SHA-256 `f4e997f67fe353b47f8fd53f1391ad20be88514fd944e0eec2167e81d9e5aaf9`, inspected November 21; no `/hands-s9/wake-claim`, no implemented `WAKE_SUPERVISED_S9` issuer in deployed source. No Cloud/DB writes.
- Stage13E November 18 S9 one-boot signed READY/STOP full field PASS remains genuine LKG; this candidate does not touch the protected 4942-byte Stage13C supervisor.
- CDU v2.1 Owner-accepted UI/function field test is separately scoped; it proves phone-baking route availability, not wake security or handset FCM readiness.

## Required remaining real gates — neither inferred nor silently bypassed
1. Authenticated **owner-scoped host ingress**: no user text, request JSON or generic management connector is an authorised TOOL006 principal. Owner GO required for protected trust/Cloud changes.
2. Implement and independently verify companion enrollment and **real atomic Postgres claim** tied to enrolled key, target, expiry, STOP and existing Core queue. Current function is a pure adapter; test uses mock consumer only.
3. Provision protected server-side grant signing/certificate public pin, plus scoped revocation and safe expiration. No signer generated or exported now.
4. Qualify no-charge FCM push delivery and Android API29/Termux external-app bridge under actual Owner permission. Stage14C Android adapter still disabled; RUN_COMMAND/allow-external-apps are broad privileges.
5. THEN reuse **the exact accepted CDU one-paste S9 Termux/Lil Baker approach**, adapting only a newly qualified Android wake app recipe, original-source pins and a proper isolated app signing identity. No new oven or computer required by default, but dependency availability still needs a scoped check. Owner authorises signing, install, external-app permission and actual wake separately.
6. Target end-to-end field acceptance: genuine Owner admission → one ticket → S9 push → authenticated one-time claim → fixed Stage13C launch → same-session signed READY → approved `PPF_DISK_STATUS` `{}` → matching signed STOP. No repeated 13E boot or previous calculator tests.

## Crew/quality result
**GPOS opinion:** 🟢 source adapter actually built; 🟢 16/16 isolated tests; 🟠 full Core trust/remote wake remains unavailable; 🟣 Cloud/device/install gates protected.
**Independent DM opinion:** agrees on using proven phone baking, cautions that a runnable APK alone would expand exposure if RUN_COMMAND granted before host/app authorization and revocation.
**Mario/technical:** compatible canonical Stage14C request and grant bytes; existing Core route absent. **Tom security:** no fake chat-owner authentication and no public command endpoint. **Dobby:** original Stage14C bytes and original Core unchanged. **Jerry:** don't issue an unusable Termux paste; skip already-proven SDK setup, one physical action only when safe. **Marusya:** additive source and test receipt; Stage14D does not supersede Stage13E or Stage14C, no remote execution claimed.

## BONE WATCH / MINING FINDINGS
Candidate: validate companion claim on server with strong cryptographic proof and server-side enrollment before consuming a one-use wake ticket; a proven APK bakery cannot replace cloud authorization. Candidate only, dedupe/appraisal; no Bone/XP awarded.
