# GPOS Key Maker — Pocket Bakery v6: original UI / permanent-key test / UPDATE

**Date:** 2026-10-25 (Toronto).  
**Source authority:** Owner GO: build current Key Maker, follow original BETA v0.2 UI screenshot, icon changes parked; reuse existing Production Factory, Lil Baker, crew and Donkey Laboratory.

## Executed
- Existing GPOS Grandma Relay Supabase project `jovkiokgorpwfblcmyce`, EXISTING Edge function `gpos-s8-keygen-lilbaker-v1` changed from v5 to **v6**, management status `ACTIVE`, readback verified.
- Authenticated four-part original source delivery unchanged: frozen private git commit `d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3`, 22 protected files; unchanged `allowed()` S8 device-credential policy and original source pin checks. No new deployment factory or GitHub Actions.
- Updated recipe from 6 to 8 files. Replaced original LAB04 `build_keygen_lab04.py` and `lab04_patch.py` in a byte-pinned, allowlisted migration; added only two Java source files `Lab04OfflineUpdater.java` and `Lab04UpdatePolicy.java`. Original approved `gpos_gold_key_icon.xml` untouched. Existing builder remains isolated: package `com.gpos.keymakerlab.permtrial`, versionCode 4, minSdk 28, targetSdk 35, disposable debug signature.
- Original UI components and position preserved; previously present `CHECK FOR UPDATES` button reused; LAB04 selects an Owner-chosen APK via SAF, SHA-256 caches, checks same package + same signing cert + higher versionCode, requires a manual dialog then stages *the same private verified bytes* with Android PackageInstaller. Android still requires its own user confirmation. No automatic network update or silent install.
- The existing encrypted permanent key creation, save/readback, public signer pin and recovery flow remains available in LAB04 only. Real production signer generation, release and backups remain Owner HOLD.

## Specific SHA pins read back from active relay v6
- `build_keygen_lab04.py`: `5134029416d3de810d14882d48291633773e17a11c9c3c379ba8ae9539c01ab8`
- `lab04_patch.py`: `935802c2f8c945d14d8c012c61d2fdc6df80ed3dc66b184dfed8cf73f82906fc`
- `overlay/java/com/gpos/keymakerlab/Lab04OfflineUpdater.java`: `fc9ce01da8939eeab4fea273b36ad7caece29b5e26fd56966adab7a12dd67335`
- `overlay/java/com/gpos/keymakerlab/Lab04UpdatePolicy.java`: `867789c10353b455fc5ded1c386119e67dbae09779fd73b9553c0f9747c1ca32`
- Phone launcher public `client.py` v6: ASCII bytes **11,958**, SHA-256 **`12f1089799be13246bfd5e4cccf786a74a069cf4e4bc4864e81b8f7d9f0f5f46`**, derived by independently tested SHA-256 computation on deployed function's client contents after readback.

## QA actually executed
- Pocket Bakery source patch exact-once contract **4/4 PASS**; original protected source mutation, duplicate patch and wrong package refused.
- JDK update policy **10/10 PASS** with package ID, strict newer versionCode and exact signer check; mismatches refused.
- Real local JDK/JAR RSA-3072, encrypted permanent PKCS12 / GPOSKEY1 disk save-reopen and negative-recovery **17/17 PASS**; generated synthetic disposable key material removed after run.
- Build adapter Python AST parsing PASS; original icon exact XML byte identity PASS; updater private source and PackageInstaller session staging checked; no Internet/external-storage permission introduced. Original source package archive CRC and 36-file SHA manifest PASS.
- Independent readback of Edge v6 ACTIVE, four original source part functions unchanged, manifest recipe 8 files, 4 updated SHA pins PASS, client source migration present PASS.
- This host has no Android SDK35 android.jar, AAPT2, D8, zipalign, apksigner, or connection to the Owner's S8 native shell. Remote desktop Grandpa `DESKTOP-ERC405G` OFFLINE. **No native APK compiled or installed in this turn, no physical Galaxy S8 update button clicked, no production signer created.**

## One next on-phone step — existing Termux, no ZIP transfer
```sh
mkdir -p "$HOME/GPOS" && curl -fsSL --retry 2 --max-time 45 'https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-lilbaker-v1/client.py' -o "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py" && printf '%s  %s\n' '12f1089799be13246bfd5e4cccf786a74a069cf4e4bc4864e81b8f7d9f0f5f46' "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py" | sha256sum -c - && python3 "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py"
```
If Android SDK/toolchain and dependencies are available, expect `LIL_BAKER: APK_READY=...`, `APK_SHA256=...`, possibly `APK_IN_PHONE_DOWNLOADS=...`. Otherwise capture *one exact* `LIL_BAKER: HOLD=...` or `BUILD_BLOCKER=...` to fix; no repeated crypto QA. It does **not** automatically install or create a production key.

## Next after APK
Owner approves separate LAB04 APK installation -> Android9 SAF provider permanent-key test with disposable material -> real Key Maker signing lineage & independent recoverable encrypted backups -> Owner signs off on first permanent Key Maker signing key -> self-upgrade demo with **two APK versions signed by same key** and verified Android data retention. Never assume installing v4 signed with throwaway debug key can later be in-place upgraded using a different newly-created production signer.

## Crew applied
Chef chose existing shortest qualified route and stopped design loops; Jenny/Pocket Bakery made the source overlay and manifest patch; Mario/Luigi checked migration from existing v5 phone ingredients; Donkey executed 4/4, 10/10, 17/17 plus archive gates; Farnsworth compared exact pins and relay v6 readback; Tom/Spike kept original Owner signature/install/release HOLD; Marusya recorded this handoff; Bone Watch: bug class was a mutable SAF URI passed after inspecting cached bytes — corrected using PackageInstaller and pinned private cache. Role labels are real tool-backed methods, **not autonomous independent actor executions**. No automatic XP assigned from role attendance.
