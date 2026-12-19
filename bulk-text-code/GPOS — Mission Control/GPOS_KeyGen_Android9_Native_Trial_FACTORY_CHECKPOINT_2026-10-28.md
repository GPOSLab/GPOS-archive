# GPOS — KeyGen / Lil Baker | Android 9 native signing trial preparation

**2026-10-28 (Toronto) | Existing GPOS Production Factory | Donkey Laboratory checkpoint**

## 🍺 Beer English: what happened

We already proved KeyGen's protected fake stamp could sign a Java test file. Today we prepared the **actual Android bottling-machine trial**: make a harmless Android 9 APK, retrieve a new synthetic stamp from KeyGen's original encrypted format, sign with Android's official `apksigner`, independently check the certificate and v2 signature, then tamper with it and require Android's verifier to reject it.

**The cloud workshop doesn't have `aapt2`, `apksigner`, `zipalign`, or Android's platform `android.jar`.** Normal external downloads from this container are unavailable. The runner correctly STOPPED at `MISSING_NATIVE_OR_JDK_TOOL_AAPT2` *before any key/APK was generated*. **This is NOT a successful Android signing demonstration.** No replacement factory, GitHub, remote phone access, deployment, source overwrite, or unnecessary phone download.

## Actual scoped work (distinct methods, no imaginary departments)

- **GPOS source recovery / Gertruda-Dobby method:** Reused original `DonkeyEncryptedBackup.java`, narrowly corrected FIX02 `KeyCreator.java`, existing `GposKeygenEncryptedSignerPort.java`, prequalified test fixture and pinned Bouncy Castle 1.80 libraries. Every source input is checked by SHA-256 at runtime. Existing original/LAB06 protected.
- **Engineering + Jenny/Lil Baker:** Authored one lab-only Python runner `gpos_donkey_android9_gposkey1_apksigner_once.py`, using documented local Android `aapt2`, `zipalign`, `apksigner` commands for API28. It stages only public synthetic test keys, never creates a production signer or touches installed packages. Requires real toolchain and platform jar already available.
- **Donkey / TASTE THE BATCH:** Parsed Python source; verified all seven exact source/dependency hashes; actually executed the fail-closed preflight: exit 41, `MISSING_NATIVE_OR_JDK_TOOL_AAPT2`; no cloud APK created. **NO Android signature PASS recorded**.
- **Karren/Farnsworth independent-method review:** Separate test script analyzed the runner's permissions, source pins, cleanup, Android9 v2/v3 requirements, public certificate pin check and negative paths. **19/19 source-contract checks PASS**. It is a separate checking method written/run by the same assistant, **not independent human jurors or autonomous workers**.
- **Spike/Marusya:** YELLOW for source-ready, RED/blocked for actual native-test completion, PURPLE OWNER HOLD for real production key, custody, installation and release.

## Results / boundaries

| Item | Real status |
|---|---|
| Native test runner designed and Python checked | **PASS** |
| Correct original KeyGen+FIX02 source pins | **7/7 MATCH** |
| Independent safety/source-contract checks | **19/19 PASS** |
| Missing-tool refusal tested in cloud | **PASS, early safe HOLD** |
| Official Android APK signature made | **NOT RUN** |
| Android API28 v2/v3 independently verified | **NOT RUN** |
| Tested Keydrainer's production `sign-gposkey1` CLI/custody gate | **NOT RUN** (synthetic harness deliberately bypasses production enrollment) |
| Installed anything on Grandma / created permanent key | **NO** |

## Exact next factory/Owner interface

Only when the existing Lil Baker/Termux Android SDK toolchain and all pinned inputs can be securely staged **without introducing a new factory**: run the lab-only test once, locally with no installation and no production credentials. The runner uses the input tree described at its top and accepts `--source-root <existing isolated staged source tree> --android-jar <existing Android platform jar>`. The Owner must approve a command before executing on Grandma. Verify real `apksigner` v2 (API28), optionally v3, exact public SHA-256 pin, and tamper refusal; capture a nonsecret receipt. **Do not report PASS before the actual output.**

Input payload comprises the two pinned GPOS Java core files, the unchanged signer port and fixture, Bouncy Castle jars, and the single Python runner. **No transfer to Grandma occurred.** Existing Lil Baker has historically qualified phone-side AAPT2/SDK/zipalign/apksigner for bounded builds, but current presence/callability is not remotely checked.

### Marusya / BONE WATCH

Original LAB06 remains working and untouched. No new signer, installation, backup custody or release authorization. Root blocker: official Android SDK tools missing from current sandbox; old Java evidence remains valid and needn't be repeated. **Mining candidate:** separate *source preflight* from *actual official Android signing acceptance*. No Bone or XP minted.
