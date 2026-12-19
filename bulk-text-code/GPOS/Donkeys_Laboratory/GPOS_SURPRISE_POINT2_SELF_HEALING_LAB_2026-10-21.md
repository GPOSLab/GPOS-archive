# GPOS Surprise Expedition — Point 2: Self-healing materials → bounded software recovery

**Date:** 2026-10-21 (Owner-local). **Status:** LAB TESTED / CANDIDATE LEARNING, not production-integrated, device-qualified, or a promoted Bone.
**Origin:** Owner-requested step-by-step learning from surprise expeditions. **Found by:** Owner (learning mission), GPOS/Donkey (specific defects).
**Existing sockets:** Donkey Laboratory, Micrathene downloads, Gertruda provenance, Shaun Reliability, Learning Runtime v0.5 for later prospective trials (NOT INGESTED).

## Scientific boundary
Microcapsule polymer systems can repair local damage but the repair agent can be exhausted; microvascular approaches were investigated for repeated healing (Toohey et al., *Nature Materials* 6, 581–585, 2007, https://doi.org/10.1038/nmat1934). Reviews of microbial self-healing concrete report crack filling by mineral precipitation, with environmental/scale limitations (Wong et al., 2024, https://doi.org/10.1016/j.scitotenv.2024.174553). This experiment transfers a **design analogy** (detect → isolate → recover → verify repeated faults), not material technology or a proven biological algorithm.

## Existing project examined, exact source identity
- Source: `GPOSLab/GPOS-Reminder-Dispatch`, branch `micrathene-browser-v01-isolated-lab`.
- **Real** `DownloadPolicy.java` fetched through connected GitHub; SHA-1 Git blob: `1dca2c9e5880dbda627a0bfd043c6a9b07c254db`; local source byte-for-byte verified using `git hash-object`, SHA-256 `65b867a05dcd931e907ed8d269acd95609a6fafca44580ee60d2aedfaeb5e608`.
- `AppDownloads.java` was inspected only; it cannot run as an Android Activity under this pure-Java JDK harness. Its staged-save sequencing was MIRRORED in disposable Java tests; its actual runtime was NOT executed.
- Java 21 JDK compiled the real download policy using `--release 17`, and a separate crash child was terminated with `Runtime.halt(71)` to simulate bypassing `finally`.

## Actual outcome
- **14/14 expected scenarios matched**, including **3 expected negative-gap demonstrations** (not fourteen feature successes).
- **Positive controls:** exact-byte healthy save and hash, advertised shorter/longer body mismatch rejection with `.part` cleanup, thrown read interruption, stream cap, no overwriting a good existing file, recovery after failure, 3 repeated failures then successful recovery, HTTPS/status guards.
- **Negative control:** direct-to-destination streaming damaged previously good data after an injected interruption. Staged-then-commit preserved it in our controlled setup.
- **Expected gaps reproduced:** (a) abrupt local process termination leaves a stale `.micrathene-*.part` file (the Java finally block cannot run); (b) if Content-Length is unavailable, a gracefully truncated stream can still pass the length guard; (c) same-length corruption cannot be detected by byte count alone.
- **Mutation check:** disabling `DownloadPolicy.verifyExpectedLength` in an isolated temporary copy caused the test suite to fail as intended at P2-02. The original source was unchanged and re-verified against its Git blob.

## Evidence limits / do not overclaim
- Local Java and disposable filesystem execution ONLY, **not physical S8**, not actual GeckoView `WebResponse`, not Android Storage Access Framework export, not a real network dropout or crash on Android.
- The app's `AppDownloads.showSaved()` filters `.micrathene-` partials from visible downloads, but the source has no known startup stale-part reconciliation. That was a **static source observation**, not an executed Android feature defect.
- `Files.move` no-overwrite worked on our local Linux filesystem; cross-platform/device behavior and abrupt power loss need separate proof.
- A successful length check does not imply a trusted SHA-256 or authenticity check; without authoritative metadata an early EOF may be undetectable.
- No Google Drive, no user data, no phone installation, no source commits, no production signing, no new GPOS department/gate, no claim of Learning Runtime ingestion or completed prospective learning.

## Tested next engineering hypothesis
**Candidate:** During normal app startup, identify stale partial downloads safely (age, ownership and in-flight checks), present a truthful interrupted status and offer recovery/discard without treating files as valid. A separate candidate must preserve user choice and avoid deleting active transfers; add content-integrity proof only when a trustworthy digest is available. **Do not modify Micrathene until the candidate has a safe unit + actual runtime proof.**

## NEXT / LEARNING ROUTE
1. Gertruda: preserve this exact report, package, source hash and fault receipts as a CANDIDATE, not a proven Bone.
2. When an authorized Learning Runtime v0.5 environment is available, ingest as evidence linked to Point 2; this has not yet happened.
3. In a **new** eligible mission (e.g. authorized Material Factory download/update preflight), prospectively predict which faults will be caught; collect independent outcome. Do not count this original lab as its own future proof.
4. Keep KeyGen signing and physical S8 installation on their separate existing authority gates.

**Donkey conclusion:** Repeated recoverable stream errors are handled by existing staged-save design; true abrupt crashes and unknown-content-integrity remain distinct unsolved cases. Resist calling the software 'self-healing' until real self-recovery is observed and verified.

**Bone Watch:** Small Loot / Failure-boundary candidate, Found by Owner+GPOS, not promoted.
