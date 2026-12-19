# GPOS — Original Private Media Player / actual Grandma APK Builder script recovery

**Mission:** 2026-10-22 America/Toronto, original PRIVATE `com.gpos.mediaplayer` 1.0/versionCode 16, Android 9 API28 Galaxy S8 target. Source and QA only; **NO APK**, no installation, release, production signing, Grandpa, CI, or canonical promotion.

## My English: what genuinely changed

**The original Grandma `Builder/APKBuilder/bin/gpos-apk-build.sh` is no longer source-missing.** Read-only historical Grandma Relay inspection found a successful `GPOS_WRITE` on 2026-10-05 15:46:45 UTC and matching successful `GPOS_READ` results on 2026-10-06 and 2026-10-07, all **4,891 bytes** and SHA-256 **`c509c7dbd7c221198d410073a3c075ed0c062b3cc45b8d786f477df280771ac9`**. Exact bytes were admitted into a **quarantined, non-executable** local file. Independently recomputed SHA, `bash -n` syntax passed. **The first manual transfer was not accepted:** it produced 4,906 bytes, wrong SHA (`c1c9b653...`) and Bash syntax failure; the intermediate was repaired against the independently retrieved historical line data until the complete SHA matched. No corrupted intermediate is included. This is a tested fail-closed recovery, not an assumption that copied text is authentic. The historical command records were never replayed. **Do not execute the script.** This October 5 source is NOT independently proved to be byte-identical to the builder that produced September 29 Media Player APKs.

The original player's **52 hash-pinned files (including 16 Java classes and genuine later 16-reference slim-control layout)** were independently copied byte-for-byte into `source_code16.zip` and 52/52 rehashed. The original builder script is an additional external historical file, not a new 53rd player source file.

The exact **existing** Universal APK Builder v1 family source-admission program was actually rerun in a disposable workspace: **exit 3**, `HOLD_ORIGINAL_V099_SOURCE`, 52/52 source pins checked. Its legacy status message is now **stale for the script-source layer** because it is hard-coded: it does not currently inspect recovered v0.99 engine evidence. It remains *correctly fail-closed for real execution*. Do not patch RC9's canonical system without its normal governance and independent QA.

### Why no APK yet

The recovered script is made for Termux's old `$HOME/GPOS`, compiler cache, signing-key directory and command-line `aapt2`, `javac`, `d8`, `zipalign`, and `apksigner`. The **genuine SDK platform 35 and Android packaging tools are not on this host**. The **exact original libVLC 3.7.6 AAR** (historically pinned SHA256 `6b438ab75eb3b307d9699f4594c043f46b0a9a697521bd03729c02c0a400eb8a`) is not locally present. The `UiForgeActivity` original WebP remains missing; prior historical apparent payloads failed real binary admission. Local Maven DNS resolution fails, not a fabricated success.

The script contains `rm -rf "$WORK"` and generates/reuses a debug keystore, so it must **never be replayed unmodified**, even on the original or on a machine with an SDK. No production key was accessed, and no real signer or build was run here.

## Independent actual proof

Run, from the extracted folder:

```
python3 qa_verify_engine.py
python3 -m unittest -v test_gate
python3 run_original_v1_intake_again.py
```

The first does only SHA checks, AndroidManifest XML parsing, ZIP member inspection, and `bash -n` (syntax **only**, not script execution). It must report engine/source/syntax `PASS`, 52/52 files and 16/16 Java, **`can_build: false`**. The 13 unit tests include real source mutation, truncated/mutated engine, symlinks, mismatched pins, missing files and false APK promotion. `run_original_v1_intake_again.py` actually invokes the **unchanged original v1 source intake** on a self-contained disposable copy and confirms its existing HOLD. Not an APK compiler.

Re-running the tests never creates a debug signer or accesses an Android phone, cloud CI or Grandma Relay. The historical original shell source is carried for provenance, explicitly **NOT executable**.

## Next gated engineering route inside existing APK Builder v1.0

1. Preserve recovered engine SHA in v1's existing CURRENT and add a separately QA-reviewed **source-recovered/runtimes-unqualified** layer. Do not mistake static engine recovery for a runnable build station.
2. Qualify an independent disposable host with official Android SDK platform35, build tools `aapt2/d8/zipalign/apksigner`, expected real VLC 3.7.6 AAR/ARM64 native payload and valid original artwork. Do not download into paid CI or use Grandpa without specific Owner approval.
3. Develop a non-destructive v1 compatibility adapter in an isolated copy that maps the original Termux paths to a sandbox, never reuses installed-app signing identity and disallows original `rm -rf` beyond a disposable workspace; test thoroughly before any compilation.
4. When real prerequisites exist, execute an explicitly bounded debug Android build; TOOL002 and Donkey independently inspect APK package/version/minSdk/targetSdk/ABI/signature and API28 runtime. Only then may `READY_FOR_SUPERVISED_INSTALL_TEST` be considered, with a **lab-only signer not accepted as an in-place update** to the installed code16 app.

**Status:** 🟢 original builder script source recovered/hash-verified, original player 52/52 source hashes, syntax & read-only tests. 🟡 compatibility-adapter implementation and official toolchain. 🟠 old v1 legacy-HOLD wording stale at engine-source layer. 🔴 no actual new APK. 🟣 phone/release/signing/CI Owner gate. KeyGen priority untouched.

**GPOS opinion:** Reuse v1; update its status vocabulary after independent admission and qualify the real execution route. **DM opinion:** Agrees; do not run a historically destructive script or infer Android build from syntax/source QA. **Jerry:** original *source recovered* versus original *builder runnable* are different. **Marusya:** historical engine provenance captured as supplemental disposable artifact, no canonical state overwritten.

**🦴 BONE WATCH / MINING FINDINGS:** candidate for appraisal: an existing intake may hard-code a recoverability HOLD even after external forensic recovery; status must be decomposed into source provenance and runtime qualification. No invented Bone or XP.
