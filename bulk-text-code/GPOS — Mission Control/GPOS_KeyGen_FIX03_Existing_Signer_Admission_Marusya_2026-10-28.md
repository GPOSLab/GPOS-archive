# GPOS Mission Control → existing KeyGen Production Factory: FIX03 signer admission

**Date:** 2026-10-28 America/Toronto. **Class:** additive source-only engineering handoff in existing Donkey Laboratory. **No release authority, no new KeyGen builder, no phone action.**

## Beer English
The brewery already has a safer stamp-unlocking attachment, but the old stamp machine was still expecting the **earlier attachment's fingerprint**. It also retained the alignment command that previously jammed the Android 9 bottling run. We made a two-line repair plan for the existing machine, **without touching the original or installing anything**.

## Actual current product state
- `gpos-s8-keygen-lilbaker-v1` Supabase Edge Function: **ACTIVE v9**, provider SHA `a56a11bcdcb82ffc0e158fdb8641bb0e6d3aae3387649811c3e8a2275ddbaf9d` at read-only inspection. Its declared embedded `build_keygen_lab04.py` SHA is `2befd298c3edf3652354746806a69c126357cd6a082b39d8506f81afeb5a8cfe`.
- Source proves v9 uses `KEYGEN_LAB04_DISPOSABLE_DO_NOT_REUSE.jks`, `keytool -genkeypair` alias `lab04disposable`, and output `GPOS_KeyGen_LAB04_Permanent_DEBUG_NOT_FOR_INSTALL.apk`. It contains **no live `GposKeygenEncryptedSignerPort`, `enroll-gposkey1`, or `sign-gposkey1` hook**. This is an intentional lab/debug lane, not the first permanent signer. VersionCode 4 and package `com.gpos.keymakerlab.permtrial` belong to that existing legacy lineage. Do **not** treat debug signing as permanent-key proof or in-place update eligibility.
- Earlier FIX03 Java bridge separately proved refusal of group-readable passwords and traversable staging directories in the original Donkey/Bullies isolated test. Those prior native-JDK checks are not rerun here; they do not prove Android `apksigner` or protected flash erase.
- Previous Owner boundary: **NO more `.py` files/downloads to Grandma for this trial**; no GitHub, no RDC, no Grandpa fallback, no autonomous production secrets or release. Mission Control supports existing KeyGen factory, not parallel production.

## Smallest two-line source-only admission

**Protected source:** original derived `gpos_keydrainer_termux_GPOSKEY1_FIX02_2026-10-28.py`, SHA256 `decb96ff693eeefaf42774e694504af6991cbfab18b7a6158bc752ace4b892f7`, unchanged.

**Protected security source:** `GposKeygenEncryptedSignerPort_PrivatePaths_FIX03_2026-10-28.java`, SHA256 `b4552c2372d61b599ee95086da3bb9563c665222c90d1f0619e70e0c76e19b24`, unchanged. To compile through the existing adapter, a *separate admitted worktree* would stage the exact Java bytes under the expected name `GposKeygenEncryptedSignerPort.java` and preserve the original.

**Patch (2 hunks, no added tool):**
1. Pin `_GPOSKEY1_PORT_SHA256` to the actual FIX03 Java SHA above, replacing predecessor SHA `a31d6b11282526ff7a95c685e83e7f0b61cdc9e95e2fffa68c0f2cc3673e0939`. Do not weaken or bypass the source pin.
2. In **only the isolated `sign_gposkey1` adapter branch**, replace `zipalign -f 4` with `zipalign -f -p 4`, matching the exact previously proven on-Grandma compatibility helper and Lil Baker v9 corrected recipe. Original Keydrainer legacy `sign` branch deliberately unchanged pending its own qualification.

**Resulting protected-copy candidate SHA256 (not deployed):** `da4fb81610a4df684c460845fed39662c755d506db7c7c7ceebf089fe652ac30`.
**Patch SHA256:** `28e6aeaadd0e622bdec8aced79f0323f2a4735a596cb9de93a32e206779fe0c5`.

## Donkey/Team Karren qualified evidence — proportional, not a test marathon
- Source and old/new Java SHA256 matches exact Library originals: PASS.
- Exactly one old pin and one new-route alignment command targeted; reversible check proves precisely **two replacements**, originals unchanged: PASS.
- `ast.parse` and `compile(mode='exec')` on the isolated complete patched Python source (not run): PASS.
- One each `enroll_gposkey1` and `sign_gposkey1` entrypoints; existing old signing branch unchanged: PASS.
- FIX03 Java retains its owner-only password-file and staging-directory guards and expected Java class name: PASS.
- `patch --dry-run -p1` against preserved exact FIX02 source: **PASS**.
- Focused receipt contains **12/12** source-contract booleans; these are *not* independent reviewers, Android native tests, or cloud deployment checks.

## Exact gate and next action

**Marge → Jenny → Lil Baker:** Review the surgical patch and admit it only as a **candidate** in existing Keydrainer/F1 signing source selection, staging FIX03 Java under its required compilation filename and preserving existing originals. Do not change the current LAB04 debug signer or retroactively re-sign installed v4/LAB06. This handoff is not authorization for final release.

**Donkey/Spike:** One real Android9 GPOSKEY1 `apksigner` signature trial is still needed on an actually qualified non-RDC/non-GitHub runner, with a **synthetic** identity and separate Owner scope if a device is touched; then verify APK v2/v3 as applicable, matching public certificate, negative tamper and original script safeguards. If no qualified runner is available, HOLD rather than repeating source checks or asking Owner to download another Python file. Real permanent identity, independent backup custody, stable package ID, install and same-signer upgrade remain **OWNER HOLD**.

**Crew with concrete effects:** Gertruda/Dobby: exact Library source/pin recovery and preservation; Jenny/Lil Baker: bounded two-line adapter currentness alignment; Donkey: executing static syntax/identity/patch-dry-run admission; Jerry: clear separation of the debug signer and permanent identity, old installed package; Spike: scope and signer custody HOLD; Chef/PUMPKIN: no old 48-test rebuild; Marusya: this handoff. Roles are applied methods, **not independently running character agents**. Source/Art Fairies and GUI Forge not needed for this interface, marked N/A.

**GPOS OPINION — GREEN** for this tiny source-only candidate; **ORANGE** for actual native GPOSKEY1 Android integration. **Independent DM OPINION — YELLOW**: right small technical repair, but an untested patch cannot itself prove live signing or seamless existing-package upgrade.

**MARUSYA DELTA:** FIX03 Java's existing approved source-only **security evidence** is now matched by a new, exact pin + corrected alignment **adapter patch candidate**. Original Keydrainer, FIX03 source, live Supabase Lil Baker v9, phone installation, previous synthetic APK and active signing lineage unchanged. Next re-entry should use this patch *instead of redoing previous QA*, subject to the same Owner/HOLD gate.

**BONE WATCH / MINING FINDINGS:** A pinning mechanism can preserve a **vulnerable older version** until its owner updates the pin; exact-byte integrity is not proof of latest qualified source. The zipalign helper's real CLI contract must accompany signer-source updates. Reusable candidate only; no new Bone or XP.
