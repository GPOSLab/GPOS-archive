# GPOS — CDU Android Resource JAR / TOOL002 Precompile Repair RC08

**Date:** 2026-11-04 America/Toronto. **Original job:** protected original-code16-derived CDU Media Player Android9 parallel TEST bake. **Home:** existing Production Department / APK Builder, not a new factory. **Authority:** continuing Owner GO to conduct the protected TEST bake and repair/verify the same explicitly authorized authenticated CDU shelf; original app, signing keys, installed packages, release and other services remain HOLD.

## Direct evidence and distinction

Owner reported the latest Grandma Termux diagnostic: `Termux Android resource jar absent` after the RC07/v3 SDK35 path repair. This turn contains no new screenshot showing the code path or exact preceding output; treat the error string as Owner-reported field evidence. Previous verified screenshot at 12:01 recorded `CDU_BAKE_HOLD=official Android35 compilation jar absent` on v2, and earlier 11:45 reported `existing compiler missing zipalign` on v1. Nothing here establishes a compiled APK or successful Android install.

The actual RC07 recipe was read: it unconditionally required `$PREFIX/share/aapt/android.jar` near the start, even though API35 `android.jar` was already being located and/or downloaded for Java/D8. That redundant requirement was the specific preventable defect. Android Developers AAPT2 CLI documentation explicitly uses `-I <SDK>/platforms/<version>/android.jar` for resource linking. Historical real Grandma Hands TOOLS receipt from Oct23 identifies AAPT2 2.20-android-16.0.0_r4, D8 9.2.4-dev, Java21 and APKSigner 0.9, but does not prove the present compiler compatibility with SDK35.

## Actual bounded engineering change (RC08)

1. **Jenny / Lil Baker / TOOL002 T2-A03/A05:** remove the required separate Termux resource jar; select the same qualified official Android 35 platform `android.jar` for resource linking and Java/D8. Validate `android/app/Activity.class` and `resources.arsc` are in the chosen jar, fail closed otherwise.
2. Existing official Android35 jar discovery from known Media/KeyGen paths and verified Google platform-35_r02 archive (SHA1 pinned) is preserved. No broad device search or uncontrolled SDK upgrade.
3. Original `libvlc-all-3.7.6.aar` is still READ-ONLY and required to match historical SHA256 `6b438ab75eb3b307d9699f4594c043f46b0a9a697521bd03729c02c0a400eb8a`. If missing, the test recipe may fetch only **that version** from Maven Central into new private Lil Baker scratch, under strict 105 MB network cap, original SHA, ZIP/member checks, 360 MiB free-space gate, exclusive no-overwrite staging. No old source/deps overwrite; no Owner manual ZIP. The *live phone execution of this optional recovery branch remains untested*.
4. Compiler tool preflight now lists missing `aapt2 javac d8 apksigner keytool` together. After source, native payload, SDK and helper validation, recipe prints `CDU_TOOL002_PRECOMPILE=PASS` before attempting AAPT2 compilation. That string does **not** mean APK PASS.
5. The original 74-member source carrier is unchanged SHA256 `f03beeb0ae1b5b66bcfbd71753bf5ca66df12e27f54e3e9c1eebe64af9e91505`. Original protected player, TEST package identity `com.gpos.mediaplayer.cdu`, signed-only test key, and INSTALL HOLD unchanged.

## Checks and receipts

- RC08 `bake_cdu_one_bun_termux.sh` SHA256 `a6fa702ab91e2ebd90ce5544d8413befda8abb0c3ea561742c01e4d3693ca347`, 21,134 bytes.
- RC08 pinned client SHA256 `e8cf9ca39c3f79aa2d1052e78cd37c79a09389667d2020299583d727bb93fa77`.
- RC08 new Edge `index.ts` source SHA256 `f4b9923ca3237ad2e239c442838559cf5594f54f3ed2ad5afb6dc8761402ceb8`.
- Bash syntax of bake and client PASS, Python AST SDK/AAR branch PASS. Synthetic JAR negative/positive: resource+class PASS, missing resource REJECTED, missing class REJECTED. Source carrier ZIP CRC PASS, sha unchanged. Authenticated fake DB/device shelf fixture 10/10 PASS. None are genuine Android builds.
- The **same** previously authorized cloud function `gpos-s8-cdu-test-bake-v1` was advanced v3 → **v4 ACTIVE** in project `jovkiokgorpwfblcmyce` with exact deployed-source readback; backend SHA256 `900e89d34f6c490766fdaad997020856841c24d2b8bd601c3b172b8c3844a072`.
- Other functions remained ACTIVE at prior versions: Media Source v4, Hands v5, KeyGen Lil Baker v16, Micrathene Lil Baker v3. No phone command dispatched, package installed, source original edited, signing/release or Android playback tested.

## Original GPOS preflight and responsibility route

**TOOL002 Android Readiness Inspector (T2-A03 Toolchain Gauge / A04 Project Anatomy / A05 Dependency Preflight)** is the existing prebuild tool that should have prevented three successive missing-ingredient Owner phone attempts. **CELLAR BEFORE BUILD + TOOL005** recover earlier KeyGen/Media fixes. **Jenny** owns practical integration in Lil Baker, **Mario** the delivery path, **Jerry** catches friction/terminology, **Shaun** retains recurring R-014F/repair-not-proven status, and **Hermes** carries learning to original GPOS Learning Runtime candidate route; **Marusya** keeps this exact current home and supersession. Naming roles does not prove autonomous independent workers fired. In this iteration the assistant performed actual source edits, suite runs and deployment with those methods.

**GPOS verdict:** 🟢 RC08 source/limited test and cloud deployment verified, 🟡 native Android compile unknown, 🟠 repeated ingredient preflight routing defect, 🟣 install and original production signer HOLD. **DM opinion:** AGREE: a single complete build-readiness matrix must be applied to new product build recipes before Owner field retries. It cannot promise unknown future compiler/runtime errors away.

**Owner next action:** On Wi-Fi and with storage available, one new RC08 SHA-pinned `/client.sh` Termux command when provided. Earlier RC07 SHA command is superseded and must not be reused. If no verified AAR is installed, the script can retrieve up to approximately 93 MB from official Maven; if SDK35 is also missing, official archive up to 70 MB. This operation remains protected TEST only, with no install; share last result or screenshot. **Assistant next:** analyze one result, fix within known Owner permissions or state precise gate, then avoid endless retries. **Until owner acts:** no real Android compilation occurred.

### 🦴 BONE WATCH / MINING FINDINGS

Owner-found repeat: the source/Bakery had all the known gear but omitted TOOL002's complete precompile inventory, causing sequential Owner field failures; exact recurring cases October25 ZIPALIGN, November4 Termux resource jar and SDK35 paths. Dedupe to existing Hermes learning/R-014F/TOOL002 repair, no new Bone or XP. Mr. Burns not summoned.
