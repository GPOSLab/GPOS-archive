# GPOS KeyGen — Grandma FIX03 signing certificate HOLD and narrow forensic finding

**Date / local field:** 2026-10-29, approximately 14:08 America/Toronto. **Existing workstream:** GPOS KeyGen, Lil Baker v10, Donkey Laboratory, Marusya. **Authority:** Owner ran exactly one approved synthetic Termux signing trial; this investigation is offline/source-only. No deployment or user retest authorized by a screenshot alone.

## 🍺 Practical result

Grandma's real Galaxy S8 Android 9 Termux screenshot `Screenshot_20261029-140803_Termux.jpg` clearly shows:

```
KEYGEN_CARD=FIX03_AUTHENTICATED_SOURCE_VERIFIED
GPOS LIL BAKER / DONKEY: ONE DISPOSABLE ANDROID9 SIGNING TRIAL
LIL_BAKER: ALL EXISTING INGREDIENTS VERIFIED. RUNNING ONCE.
{"verdict":"HOLD","reason":"ACTUAL_ANDROID_SIGNATURE_WRONG_KEY","no_success_claimed":true}
GPOS_ANDROID9_NATIVE_TRIAL_EXIT=41
KEYGEN_CARD_NATIVE_EXIT=41
```

**GREEN**, evidenced by Owner screenshot: v10 authenticated synthetic fixture delivered to private temporary storage with expected SHA256, local tools/Android platform/BouncyCastle source admission passed. It reached real `apksigner verify` with no earlier `TOOL_FAILURE_ZIPALIGN` error.

**HOLD**, evidenced by source+Owner screenshot: test stopped at a certificate fingerprint validation guard; no native v2/v3 signature acceptance or tamper-rejection verdict can be claimed. The failure string is a **combined-oracle label**, not reliable proof that a different signing key was used. **No permanent identity or app installation.**

## Exact root-cause scope

Recovered the exact byte-pinned deployed FIX03 fixture from existing Library: SHA256 `e0396b6dbd632d1913a022c73b81b1c2cb5d43e1ff32fea3835c049127d01499`. Decoded its exact five embedded source members and rechecked all declared SHA256. The embedded native harness SHA256 was `c00fca1b5d46c51be7c8421abda17a5af01e3b68f694608626fb77e78347ed2f`.

The original source uses one conflated condition:

```python
cert=re.search(r'Signer #1 certificate SHA-256 digest:\s*([a-fA-F0-9]{64})',result)
demand(cert is not None and cert.group(1).lower()==pin, 'ACTUAL_ANDROID_SIGNATURE_WRONG_KEY')
```

Either a true differing certificate **OR** an `apksigner` output format unrecognized by this regexp triggers the same message. No raw `apksigner` public report was kept outside the deleted private test directory, so these cases cannot yet be differentiated. Do not assert actual wrong key, wrong cert, or parser as proven.

The exact harness path demonstrates that the source compiled its Java sources; created an encrypted *disposable* GPOSKEY1; staged a protected PKCS12 via FIX03; assembled an isolated no-code Android APK; zipaligned; ran `apksigner sign` returning success and an output file; and ran `apksigner verify` returning zero **before** reaching the combined oracle. These are **inferred from source control flow plus observed HOLD**, not independently captured tool logs or completed certificate-pin pass.

## New, independent narrow witness

Ran a **local isolated JDK synthetic fixture** using the same byte-pinned KeyCreator FIX02, original Donkey encrypted backup, FIX03 Java bridge and original three archived Bouncy Castle 1.80 JARs (archive CRC PASS). The Java compilation PASS; a disposable GPOSKEY1 envelope generated; FIX03 private stage PASS; Java `keytool -list -v` read the staged PKCS12 and its public SHA256 digest **exactly matched KeyCreator's pinned public SHA256**. Private files existed only under a private temporary directory that was destroyed after the comparison. This proves the precise JDK-side staging specimen continuity, **not** Android apksigner's actual certificate for the Owner's field run.

## Source-only diagnostic candidate — not deployed

One-function stricter diagnostic parser was prepared: instead of the ambiguous `WRONG_KEY`, it distinguishes an unreadable public certificate report, multiple signers, malformed digest and a genuine public fingerprint mismatch, while keeping **fail-closed one-signer/exact-64-hex pinned certificate equality**. The four original embedded Java source members remain byte-for-byte unchanged. Candidate fixture SHA256 `8673b0c1f49ed304383ac6cbe62bf7e6928ee3474b789e0e278f57ef12af5a03`, embedded native harness SHA256 `30f16766a40682ed162feb34c857cbbfc467b40cb0cec6398aa2d55c9cf451d7`. Python source AST/compile PASS. Nine focused pure parser adversarial/source-format examples PASS (matching normal and colon-delimited public certificate output; rejecting missing/malformed, mismatched and extra signer cases). **No new Android signing performed, no v10 endpoint modified, no phone command sent.**

## Decision ownership and next action

- **MY STAGE:** Completed exact failure classification and JDK independent evidence; built a source-only, narrowly scoped fail-closed diagnostic candidate. Before any later approved deployment, carry out production diff/hash checks against current live Bakery (currently v10) and prepare rollback as was done for v10.
- **OWNER STAGE:** Nothing now. Do not run the same card again. A separate explicit Owner approval is required if GPOS is to update the live synthetic fixture and request **one** targeted Termux diagnostic; no blanket release authorization can be inferred from the screenshot.
- **PURPLE HOLD:** real permanent signers, two independently restored off-phone encrypted backups, app identity, sign/install/update, release, new GitHub/RDC, or unsolicited phone file transfer.

**GPOS OPINION — 🟡 YELLOW:** Correct delivery stage now works. Original signing fixture was overconfident in failure naming; refine oracle before another test. **Independent DM OPINION — 🟠 ORANGE:** Do not prematurely change signer identity or declare permanent signing defective. Keep certificate pin mandatory, require a differentiated report.

**Crew/methods:** Jenny/Lil Baker for byte-pinned test fixture; Donkey Laboratory/Farnsworth for narrow forensic replay and negative cases; Jerry for no-repeat Owner handoff; Marusya records this observed field HOLD as additive evidence; Spike blocks release. Fairies not invoked as no independently qualified route was needed for this offline source analysis.

**🦴 BONE WATCH / MINING FINDINGS:** Candidate: never collapse `signature field absent from verifier output` and `observed signature differs from pinned identity` into one WRONG_KEY diagnosis. Preserve both as separate FAIL-CLOSED checks. No Bone or XP awarded.
