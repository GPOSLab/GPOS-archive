# GPOS KeyGen — Lil Baker SDK35 hash repair receipt

Date: 2026-10-24 (America/Toronto)

> **CORRECTION — 2026-10-24 16:47 Toronto, S8 Termux physical evidence**: Earlier receipt and instruction printed SHA-256 `163e6616c5200092b806de94eef1239351f826b51b81fbf56a85377b50119b49`, which is the digest of the local **10,163-byte launcher ending in LF**, *not* the **10,162-byte active server launcher*. The published Supabase function v3 was read back again, verified ACTIVE, and the embedded `CLIENT` ends in `sys.exit(69)` without a trailing LF. Reconstructed deployed bytes SHA-256: **`d35eb6e19d3ac5873c8c5d7bdc6bdecd513bd79dc75779d67232e409b5c91dcf`**. Previous fingerprint superseded. Screenshot shows correct fail-closed checksum rejection, no Python execution/no APK. Correct next Termux operation checks the **already downloaded** file with the corrected digest and executes only if it matches. No server redeploy or crypto re-test needed.

## Scope
Existing GPOS Universal Key Maker LAB04 disposable Android build route, Galaxy S8 / Termux. No replacement of production KeyGen, no install or production signer operation, no GitHub Actions or repo writes, no telephone remote execution. Source delivery is in Owner's existing Grandma Relay Supabase project.

## Defect and repair
**Confirmed fatal static defect in deployed Lil Baker launcher v3**: `SDK_SHA1` contained the 64-hex-character SHA-256 digest `0988cacad01b38a18a47bac14a0695f246bc76c1b06c0eeb8eb0dc825ab0c8e0`, while the code compared it against `hashlib.sha1(content).hexdigest()` (40 chars). Correct official SDK35 platform archive would always be rejected.

Surgical patch:
- `SDK_SHA1` -> `SDK_SHA256` (name only);
- `hashlib.sha1(content).hexdigest()!=SDK_SHA1` -> `hashlib.sha256(content).hexdigest()!=SDK_SHA256`;
- `OFFICIAL_SDK35_SHA1_MISMATCH` -> `OFFICIAL_SDK35_SHA256_MISMATCH`.

Original `hashlib.sha1(b'blob '+...)` **unchanged**, because immutable Git source blob identity uses SHA-1. All original SOURCE_PINS remain locked, payload receipt and source-part functions unchanged. Original guarded authentication logic, existing Media Player service, phone and signer untouched.

## Actual work and verification
- Matched the live Supabase embedded launcher v3 to the preserved Owner Library version byte-for-byte at 10,154 characters.
- Performed three exact-once replacements, verified Python parsing, presence of the 64-char SDK pin, and preservation of Git blob SHA-1.
- Deployed *only* `gpos-s8-keygen-lilbaker-v1` Edge Function as version **3** in existing Supabase project; `ACTIVE`; all four original source-delivery functions remained `ACTIVE` version 1.
- Independent connector readback verified v3 contains SDK SHA-256 calculation and pin, no old SDK SHA-1 mismatch, and original Git blob SHA-1.
- Patched launcher byte SHA256: **`163e6616c5200092b806de94eef1239351f826b51b81fbf56a85377b50119b49`** (10,163 UTF-8 bytes).
- **No live S8 Termux command run**, no native LAB04 APK built, no phone installation, no production permanent key or release.

## One Owner physical action, in the existing S8 Termux

```sh
mkdir -p "$HOME/GPOS" && curl -fsSL --retry 2 --max-time 45 'https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-lilbaker-v1/client.py' -o "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py" && printf '%s  %s\n' '163e6616c5200092b806de94eef1239351f826b51b81fbf56a85377b50119b49' "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py" | sha256sum -c - && python3 "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py"
```

Expected evidence if all dependencies and tools work: `LIL_BAKER: SOURCE_ORIGINAL_FILES_VERIFIED=22`, `LIL_BAKER: APK_READY=...`, `LIL_BAKER: APK_SHA256=...`, perhaps `APK_IN_PHONE_DOWNLOADS=...`. On failure, collect exactly first `LIL_BAKER: HOLD=...` or PACEMAKER `BUILD_BLOCKER`; no repeated blind loops. Builds disposable `.permtrial` LAB04 debug APK only; never install/release without separate Owner gate.

## Current traffic lights
- 🟢 Live authenticated delivery functions and repaired launcher v3, connector readback.
- 🟡 Native Android9 build/runtime pending the actual Owner-invoked Termux action.
- 🟣 Production permanent signer, real keys, physical APK installation, release remain Owner-gated.

## Roles / mining
Jerry found terminology/digest mismatch; Donkey verified exact program invariants; Marusya preserved this scoped supersession of launcher v3 only; Dobby/Gertruda/Bone Smuggler flag as plausible reusable pattern: *digest label algorithm must match pinned digest length and official metadata before making phones fetch large toolchains*. Not a new Bone ID or XP without appraisal.

## 16:47 corrective command, supersedes one-command block above

```sh
printf '%s  %s\n' 'd35eb6e19d3ac5873c8c5d7bdc6bdecd513bd79dc75779d67232e409b5c91dcf' "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py" | sha256sum -c - && python3 "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py"
```

Checked in local container: pinned corrected launcher without trailing LF has length 10,162 and SHA-256 `d35eb6e19d3ac5873c8c5d7bdc6bdecd513bd79dc75779d67232e409b5c91dcf`. Server connector inspection confirmed active v3 embedded launcher 10,162 characters, last character `)`; source part routes unchanged. These are stronger static cross-checks than the earlier erroneously LF-terminated file hash, but **the phone-file hash must still pass before execution**. Donkey PASS refers to static byte comparison and fail-closed observed behavior, NOT native build proof.

**Bone candidate:** client checksum should always be calculated from *served HTTP bytes* (not a nearby local file with different line termination) with a test comparing live served bytes before publishing commands. Dedupe before promotion; no Bone ID or XP.
