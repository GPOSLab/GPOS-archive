# GPOS KeyGen — BUN01 live-source delivery and phone bake handoff

Date: 2026-10-29 America/Toronto. Owner instruction: “let's bake a bun”. Existing Mission Control factory only; nothing was installed on Grandma.

## Actual accomplished

- The original **Lil Baker v11** was inspected and protected. The existing function `gpos-s8-keygen-lilbaker-v1` was *surgically upgraded* and is now **ACTIVE v12**. Provider read-back source SHA256: `b46f0e274050f4c9db5a86794a7226b7d6dbd38311c5d00ca578c049f32e2913`.
- Authenticated GET `/bun01-source` added **behind the existing Hands `allowed(req)` guard**; original `/bundle`, `/client.py`, `/health`, `/gposkey1-synthetic-source` and original authorization source are byte-equivalent by inverse source delta. One prior JS string replacement test caught a JavaScript dollar-substitution issue before deployment; corrected callback replace was checked with exact inverse diff. No new factory, department or independent actor.
- The BUN01 single-file Python runner was assembled from **existing protected** LAB06 patch modules, original LAB04 source pins and icon, and the corrected FIX02 `KeyCreator.java`. Its own embedded files are independently SHA-pinned. Real source is obtained via **existing authenticated four-part bakery**, verifies exact 22 Git blobs and protected owner policy, and stages in a unique isolated run. A native build is attempted only under explicit `--bake-once`.
- The native test candidate uses an isolated `com.gpos.keymakerlab.buntrial` application ID and a throwaway debug signer; the permanent creation guard remains false. No overwrite of LAB06 / protected original source; no real signing identity, passwords, user production keys, APK installation, release or GitHub/RDC/Drive.
- Local runner `--selftest` **PASS**, and one-time `go` installer 14/14 offline positive/negative checks PASS. These **do not prove a native Android APK**.

## Runtime status / crucial caveat

- The cloud deployment and exact readback **are real**. Authenticated HTTP delivery has **not been proven with Grandma** yet (web-based unauthenticated probe unavailable), nor has BUN01 compiled on Android.
- Original `go` on Grandma still has the v11 synthetic-only content until the Owner **once** applies the checked installer. Installer refuses unknown original command SHA, preserves exactly the previous go as `go.v11-lkg`, and does not modify if hashes drift. Future command remains **just `go`** (no args), fetching/hash-verifying BUN01 into an ephemeral private temp file before executing native build.
- **Full v13 remains NOT deployed**. Remote receipts require separately qualified endpoint; BUN01 has only local sanitized nonsecret receipts. Do not relabel ACTIVE v12 as v13 merely because user requested it.
- SDK35 AAPT2, D8, zipalign, apksigner and an AndroidX AAR are required on the actual phone. They are not present in this sandbox. Native build is a **device acceptance step**, not a claimed green success. Any missing dependency fails closed with explicit HOLD rather than suggesting uncontrolled installs.

## Exact next step

**OWNER STAGE:** One-time paste `install_go_BUN01_ONCE.sh` into Grandma Termux (do not download or run a ZIP/.py). Then type **`go`**. If installer prints `HOLD`, preserve the existing `go`. If the real device prints signed BUN01 test APK SHA, share only the final public lines. No installer GUI action or permanent-key creation.

**GPOS STAGE after field result:** check source pin, official Android signing, package ID, integrity and guard; repair **only** any evidence-backed failure. Permanent signing-key custody, two independent restores, stable identity, self-upgrade and release remain separate Owner/Spike HOLD.

## Files and SHA-256

- `GPOS_KeyGen_BUN01_ANDROID9_OneShot.py`: a06ac1425fde45fa4eb36fc7804791f1899c1fd4ceceba69ec92277e78513ca2 (42555 bytes)
- `go.bun01.sh`: b12d4c97d0882612b6233816255e8957ba9df53b91432b6c3ede7f99faa8ad5b (1254 bytes)
- `install_go_BUN01_ONCE.sh`: 2d36ceff2140d0f50fbb66cdd0db78e64e8cc22a5bd5652f8b3586e86c4fa87a (2803 bytes)
- `test_go_install.py`: 396a5e09bd69ca2c64dd83f748c962cc1fb8736da27a609111b359708b82f03f (2510 bytes)

**GPOS opinion — YELLOW:** real cloud upgrade and repeatable one-time build admission, native APK unverified. **Independent DM — ORANGE:** this still needs the ONE physical-phone build; avoid another preparation loop, but don't misrepresent v12 as completed v13.

**MARUSYA:** exact current live state recorded here; previous v11 SHA retained for rollback and installed phone app unmodified. No automatic cross-chat synchronization claimed.

**BONE WATCH:** Candidate process finding: JavaScript `replace` replacement strings interpret dollar sequences even inside transported code. Callback replacement and exact reverse diff prevent an unbounded mutation. No earned Bone/XP claimed.
