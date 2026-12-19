# GPOS KeyGen → Lil Baker | One-shot Android 9 signature trial | 2026-10-28

**Existing GPOS Production Factory / Donkey Laboratory / Marusya. No GitHub or new builder.**

## In beer English
We have a fake KeyGen stamp and the original protected-stamp recovery method. The single tiny `GPOS_KeyGen_Android9_Bottling_ONE_GO_2026-10-28.py` is a disposable test carrier: it contains only four pinned Java source files plus yesterday's official Android test code, and it reuses already-present Lil Baker tools and BC jars on Grandma. It does **not** contain keys, real passwords, or an APK. It does not install anything.

## Admission and scope
- Owner explicitly said **"Let's do it"** after the previous handoff proposed one synthetic Android9 `apksigner` run on Grandma. This handoff is for the exactly described **non-production, local, no-install** test only, not permanent key creation, signing an Owner APK, release, deployment, mutation of installed KeyGen, or unrestricted device access.
- Original source inputs: FIX02 `KeyCreator.java` SHA256 `57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd`; original `DonkeyEncryptedBackup.java` SHA256 `349d877be738aa8a7796a38317ae5884682d3fc8b07fd5cad2f7894685eb7edc`; existing signer port SHA256 `a31d6b11282526ff7a95c685e83e7f0b61cdc9e95e2fffa68c0f2cc3673e0939`; disposable fixture SHA256 `4bc3f9b7a470f683d412823f87cde04fbc9e2d8f60474ecdab0da936cfd656a3`.
- The 3 pinned BouncyCastle 1.80 dependencies are found locally by name and SHA256 (never fetched). Local Java, AAPT2, zipalign, APKSigner, Android SDK platform `android.jar` required. No modification of existing Lil Baker or SDK.
- APK specimen package name is **`com.gpos.keymakerlab.signingbridgeprobe`**; not original, BETA, LAB06 or production. No APK persisted or installed.
- A recovered **synthetic** KeyGen GPOSKEY1 key signs the no-code APK with official `apksigner`, which must independently verify APK v2 for API28, the exact matching public certificate SHA256 and deliberate tamper rejection. All ephemeral files are isolated to private Termux temporary directory and removed afterwards. Do not claim secure disk erasure.

## Verified now
- Single `.py` carrier built: 22,666 bytes, SHA256 `3b047e6eab9c23e1656addbd2d859fa5f3fbcb0b481f5fb5c35956529939f49a`.
- Python syntax checked. Embedded source digests checked; standalone safety audit **17/17 contract checks PASS** (see accompanying JSON).
- Cloud fail-closed preflight actually run and returned `EXISTING_LIL_BAKER_TOOL_MISSING_aapt2,zipalign,apksigner` **before creating test keys or APK**.
- **REAL ANDROID SIGNATURE WITH GPOSKEY1 STILL NOT RUN.** User needs to run one file using existing Termux toolchain and share public result. No future passes assumed.

## Phone instructions (one paste after downloaded single 23KB `.py` to Downloads)
```sh
p="/sdcard/Download/GPOS_KeyGen_Android9_Bottling_ONE_GO_2026-10-28.py"
[ -f "$p" ] || p="/sdcard/GPOS/Downloads/GPOS_KeyGen_Android9_Bottling_ONE_GO_2026-10-28.py"
printf '%s  %s\n' '3b047e6eab9c23e1656addbd2d859fa5f3fbcb0b481f5fb5c35956529939f49a' "$p" | sha256sum -c - && python "$p"
```

**No extra downloads or `pkg install` commands.** If prerequisites unavailable, print one exact `HOLD` and stop. Do not ask Owner to repeat the diagnostic or install APK. The user should screenshot public output only. No private key or secret is in the test.

## Methods / review / gates
- **Recovery method (Gertruda/Dobby)**: pinned archived GPOS original/FIX02 and old fixture, no substitution.
- **Jenny / Lil Baker engineering**: nonsecret single-file carrier for original existing tools, no new factory/relay/department.
- **Donkey method**: actual Python compile and fail-closed preflight, 17/17 targeted source contract admission checks; official device runtime pending.
- **Independent Karren/Farnsworth-style method**: source contract audit, performed by same assistant, not external independent jurors or autonomous characters.
- **Marusya**: preserved input and output identities, no claims beyond tested scope.
- **Spike**: native signing YELLOW/NOT RUN; production permanent key, release and installation remain PURPLE OWNER HOLD.

**Next action:** Owner clicks the single script, runs ONE Termux paste and sends a screenshot; GPOS checks actual Android9 output, then decides next step without another redundant lab.

**BONE WATCH:** Candidate finding: reuse on-device verified Android SDK/cryptography caches through one byte-pinned, local, no-install test carrier; no Bone minted.
