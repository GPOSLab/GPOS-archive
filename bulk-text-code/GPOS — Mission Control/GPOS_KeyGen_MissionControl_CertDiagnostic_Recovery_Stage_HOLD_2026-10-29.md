# GPOS Mission Control — KeyGen FIX03 certificate diagnostic: current-state recovery and bounded source repair

**Owner mission:** 2026-10-29, `GPOS KEYGEN — LIL BAKER REPAIR MISSION`. **Scope:** existing GPOS Production Factory / Lil Baker / Donkey Laboratory. **Authority:** read-only inspection, offline source-only candidate hardening and evidence preservation. **No live deployment or phone retest authorized by this mission.**

## 🍺 What was wrong

The Owner's Samsung Galaxy S8 Android 9 manual Termux trial at approximately 14:08 on October 29 displayed verified v10 authenticated fixture delivery followed by `HOLD / ACTUAL_ANDROID_SIGNATURE_WRONG_KEY / EXIT=41`. This is not independently evidence of the wrong signing key: the original `apksigner` check used one condition for an *unreadable/missing public SHA256 report* and *a genuine different public certificate*. The actual verifier stdout was not retained outside the ephemeral private run. Do not invent it, infer the specific cause or claim Android signing/cert pin/tamper-rejection acceptance.

## Current and last-known-good evidence — no deployment this turn

- Read-only connected Supabase service `gpos-s8-keygen-lilbaker-v1`, project `jovkiokgorpwfblcmyce`: **ACTIVE v10**, provider SHA `ded53ac4a4e28dac9147e397fdb63b4aadb81de382cc659315ba1daec3187a81`. `verify_jwt=false` remains the prior custom S8 Hands authentication design, not anonymous fixture access. No new service version deployed.
- v10 authenticated optional `GET /gposkey1-synthetic-source` embeds original FIX03 disposable fixture SHA `e0396b6dbd632d1913a022c73b81b1c2cb5d43e1ff32fea3835c049127d01499` (23,024 bytes). Prior v10 readback and the Owner's real screenshot verify that authenticated delivery and local artifact SHA worked. Original LAB04 `/bundle`, `/client.py`, `/health`, hands authentication and installed LAB06 are last-known-good and protected.
- Existing October 29 `GPOS_KeyGen_Grandma_FIX03_Android_Cert_HOLD_Forensic_Checkpoint_2026-10-29.md` independent JDK synthetic fixture matched KeyCreator public cert pin with recovered PKCS12 after FIX03 private key staging. This is local JDK evidence, NOT the missing Android `apksigner` public signer result.
- Recovered the exact earlier 9-case diagnostic candidate SHA `8673b0c1f49ed304383ac6cbe62bf7e6928ee3474b789e0e278f57ef12af5a03`, harness SHA `30f16766a40682ed162feb34c857cbbfc467b40cb0cec6398aa2d55c9cf451d7`, plus original JSON receipt. Its intended class distinctions were correct, but additional adversarial check found it could ACCEPT a valid signer #1 certificate report followed by an invalid/unrecognized signer #2 line, or a malformed duplicate SHA256 line for signer #1. This is a source-only negative-case gap; it was not a new phone result.

## Source-only correction — recovered existing candidate, not a new factory

Added two narrow fail-closed guards **inside the existing `verify_reported_signing_certificate` function**: first recognize every printed `Signer #n` header independently of whether its digest can be parsed; then require one signer number (#1) and exactly one raw signer-#1 SHA-256 certificate digest header. Existing exact 64-hex certificate pin equality remains mandatory. No signer identity, encrypted-key code, protected Java source, network routing or production design was altered.

**Readily recoverable source-only candidate:**

- Filename: `GPOS_KeyGen_FIX03_CERT_DIAGNOSTIC_GUARD_ADDENDUM_SOURCE_ONLY_2026-10-29.py` under existing Donkey Laboratory Library `/GPOS/Donkeys_Laboratory/KeyGen_FIX03_Authenticated_Test_SourceOnly_2026-10-29/`.
- Candidate SHA-256 `36cfc789f56cbe10a496e671c42bb088520fee7b3bf61e61268c54b8de1253ef`; updated embedded `__native_runner.py` SHA `703579625941daf7532fd7d11913e706c368482a1f7e13b256afcc2304db94a7`.
- Four original Java members' actual decoded bytes and SHA256 preserved. All five embedded members re-decoded and matched pins. Python AST parse passed; original source recovered by exact string reversal.
- **14/14 isolated pure-parser cases PASS**, including compact/colon-delimited correct digest, real wrong key rejection, absent report, second signer well-formed, malformed second signer, second signer with only SHA1 header, duplicate valid and malformed digest lines, malformed length, wrong signer number and false-positive substring. Only the parser function was executed, never Android signing or key creation.
- Machine receipt: `GPOS_KeyGen_FIX03_CERT_DIAGNOSTIC_GUARD_ADDENDUM_Receipt_2026-10-29.json` in existing Donkey Laboratory Library.

## Live v10 compatibility — read-only exact reversible delta

Re-fetched current actual v10 `index.ts` from provider. With the newly stored candidate source, staged a **read-only in-memory** patch replacing *only* (1) current `GPOS_FIX03_SYNTHETIC_SOURCE` literal and (2) its single `x-gpos-source-sha256` header fingerprint. Exact string reversal reconstructed the entire live original source. Original `/bundle` return, custom Hands auth function, client/health code, Java recipe and optional route count unchanged; no authorization bypass or product changes.

The original handler uses `;async function allowed(req)` as a strict closing marker after the serialized fixture. Do **not** cut at the first `;` inside the source because Python strings contain semicolons; earlier naive parsing failed safely before any deployment.

This **qualifies source compatibility only**. No live HTTP/Android test of revised fixture; no remote deployment, secrets, real signing identity, GitHub, RDC or Google Drive.

## Authority and next action — exactly separated

**MY STAGE completed:** current source recovered; 9-case candidate reviewed; new adversarial gap identified; smallest fail-closed addendum prepared and 14/14 checked; exact reversible live-v10 delta read-only verified; source and machine receipt preserved in Donkey Lab. No rerun of already-qualified crypto, original FIX03 security, LAB06 acceptance or Android CI.

**OWNER STAGE — approval required before a live change.** Proposed future action is **one** limited update to the existing `gpos-s8-keygen-lilbaker-v1` ACTIVE v10 optional synthetic fixture source and its SHA256 header only, preserving every other route/auth/last-known-good. The request does not authorize a key, install, release, signing identity change or GitHub. Before any authorized deployment, re-fetch and check exact version/provider SHA; preserve current source/rollback; reject drift; deploy and independently read back. A later **one** manual Termux diagnostic needs its own explicit authorization/card after readback. No automatic re-test.

**Pass gate not yet reached:** Actual native Android 9 `apksigner verify --print-certs` on a GPOSKEY1-recovered synthetic signer must return a parseable single certificate whose public SHA256 exactly matches independently pinned KeyCreator certificate, v2 or v3 verification for API28, and tamper rejection. Distinguish report-unreadable, genuine fingerprint mismatch, and other failures. Full success requires actual tool output/receipt, not source-only parser cases.

## Opinions / character routing / closure

- **GPOS OPINION — GREEN** current v10 delivery, source-only diagnostic safety; **YELLOW** native Android signing outcome; **PURPLE** live-change and permanent-custody gates.
- **Independent DM OPINION — ORANGE** original failure classification; older 9-case parser not yet adequate due to malformed extra signer acceptance; **YELLOW** 14-case corrected candidate sufficient for a narrowly approved next field diagnostic, not proof that source mismatch was the actual phone cause.
- **Marge/Jenny & Lil Baker:** existing production route and source contract, no parallel bakery. **Donkey/Farnsworth:** 14 focused positive/negative parser specimens. **Jerry:** Owner should not be a `.py` courier or repeat the already completed phone test. **Marusya:** live v10 is current; corrected fixture only staged. **Spike:** no production signer, permanent-key custody, backup promotion, app install/update/release. **Fairies/remote plumbing:** not activated; no applicable verified extra ferry required for source-only assessment.
- **BONE WATCH / MINING FINDINGS:** Candidate improvement: count signer *headers*, not merely parseable digest matches, to avoid a false one-signer PASS on malformed extra signers. Prior old-parser conflation remains a separate evidence-quality lesson. No Bone ID / XP invented.

**LAST CALL:** `LIVE=ACTIVE v10 UNCHANGED`; `FIX03_CERT_DIAGNOSTIC=SOURCE_ONLY_READY`; `ANDROID_CERT_PIN=HOLD`; `NEXT=Owner must specifically approve any live v10 fixture update; afterward one separate Termux diagnostic card`. No work has been scheduled asynchronously.
