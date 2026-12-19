# GPOS Universal APK Builder 1.0 — RC4 independent replay / RC5 disposable-build preflight

**Date:** 2026-10-21 (America/Toronto). **Home:** existing GPOS Production Department, APK Builder v1-intake; NOT another builder/factory. **State:** `RC4_VERIFIED_RC5_HOST_AND_OWNER_HOLD`. This report is preparation and source/static QA, **not an APK, compiler qualification or execution permit**.

## Readback and independent proof (Source Fairy, Dobby, Gertruda, Donkey, PPF, Farnsworth)

- GitHub repo `GPOSLab/GPOS-Reminder-Dispatch`, isolated branch `gpos-universal-apk-builder-v1-intake-lab`, prior RC4 HEAD `c375f48eb61ee5468c89f53a310cc3bcfe4e2445` inspected; already contains RC4 commits. No second RC4 code commit needed.
- GPOS Library source ZIP `GPOS_Universal_APK_Builder_1_0_RC4_Manual_Build_Ticket_SOURCE_ONLY.zip`, 47,726 bytes, SHA-256 `a7ed442213ad211cf144f4de9b5cc12bc6e1977f1ee88701054121f7eed1b588`; independent ZIP CRC OK, all **19/19 manifested files** exact; 20 ZIP members including manifest.
- Evidence ZIP `GPOS_Universal_APK_Builder_RC4_Real_RR_Manual_Ticket_EVIDENCE_ONLY.zip`, 14,507 bytes, SHA-256 `126fb5ea8917fd9aa029b576837b0eb7642b52675c67bf5c66ff7989c341645f`; ZIP CRC OK, **10/10 manifested evidence files** exact; 11 members including manifest. Source and evidence are separate custody artifacts.
- Pinned original Source Ferry `source_ferry.py` recovered from **existing** `/GPOS/Tool Room/GPOS Source Ferry/GPOS_Source_Ferry_v0.1_RC1.zip`; SHA-256 `9acf5ebcceb55c34ff5fc944fdaeca7d886e392b2a07d6b46f8a66baf989ecf8` exactly matched. Original `/GPOS/PPF/ppf.py` reused, not rewritten.
- Full RC4 source ZIP unpacked to a new local disposable directory. Original PPF `test` action executed with original Ferry + exact RC3 real R&R evidence ZIP (`731882c795fdf529d2ffc1bf207a0c445b56fe1004e96e546c58bbe05af94fa5`). **111/111 new replay PASS**, PPF exit 0. Local replay receipt SHA-256 `07dccd3e96930ae918eb65d737583ce214f7575437b1a312ebf1a581adab99ad`.
- Negative refusal: asking the **APK Builder candidate's** original PPF manifest for `build` returned `ACTION_NOT_CONFIGURED`, exit 2, no build receipt. That does not prohibit a future separately authorized build on the **R&R staged project's** different `.ppf.json`, which does contain a reviewed `build` action.
- Verified exact Git blob identity on 17/17 RC4 source-ZIP members that are tracked by the isolated GitHub tree. Three additional RC4 logs (`RC4_CHANGED_EVIDENCE_HOLD.log`, `RC4_FARNSWORTH_MUTATION_NEGATIVE.log`, `RC4_REAL_GITHUB_TREE_PARITY.json`) are custody evidence in the ZIP/Library **not individually tracked in GitHub**. Do not call it Git 20/20.
- Existing `GPOS_APK_BUILDER_EVOLUTION_CURRENT.md` had already been updated for RC4 in two byte-identical Library copies; confirmed current contents before preparing this addition. No evidence of an RC4-produced APK or CI run. Read-only GitHub Actions query for branch returned 0 runs.

## RC5 actual candidate — R&R File Rescuers, disposable **debug** build ONLY

**No action is authorized to execute yet.** The restored source is one project at pinned snapshot SHA-256 `d4a02616daec1365ed86bfe347e21f7a3d13a7158ecda3053c0a1dff630899ec`, six real project files, originally independently matched against a branch tree. The R&R source declares `com.android.application` plugin **8.7.3**, `compileSdk 34`, `minSdk 26`, `targetSdk 34`, Java **17**. No Gradle wrapper is included in the six-file snapshot, so the exact future Gradle distribution and SDK/build-tools must be qualified; do not silently download arbitrary versions or mistake AGP for Gradle itself.

**Host inventory here (read-only, not the future approved host):** `java` True, `javac` True, `gradle` False, `aapt2` False, `d8` False, `apksigner` False, `sdkmanager` False; Android SDK environment variables unset. **Current verification container cannot be qualified as the APK build host**; no build or dependency fetch attempted.

**Reviewed command only, never run:** `gradle :app:assembleDebug --no-daemon` via **existing PPF v0.1** on newly restaged, freshly rehashed R&R source; expected output `app/build/outputs/apk/debug/app-debug.apk`, ≤900 s by existing R&R `.ppf.json`. The prior RC4 receipt points at an ephemeral path from an older run: **never replay it as live approval**. RC5 must create a fresh disposable restage and fresh source-pinned ticket in the chosen host before any execution.

## Execution gates (Spike, Shaun, Ray/Jim, TOOL002, Marusya)

1. **🟢 Complete now:** protected original v0.99 untouched; Source Ferry pinned; RC4 source/evidence ZIP manifests and replay 111/111; GitHub source byte parity 17/17 tracked; this is only *source/static/test* proof.
2. **🟡 Required:** independently inventory candidate build host and existing build machinery; confirm Java 17, compatible Gradle distribution (wrapper or explicitly pinned external copy), Android SDK platform 34, build-tools/AAPT2/D8, AGP availability, required dependencies, approved source of downloads, disk/workspace and zero-unexpected-cost path. Do not let CI cache or billing settings become silent build authority.
3. **🟣 OWNER GATE:** Owner explicitly approves bounded **R&R debug-only disposable compile**, chosen local or CI host, CPU/time/download cost ceiling, any GitHub Actions minutes/quotas, and ephemeral **debug-only** signing policy. No production keys and no alteration of KeyGen signing authority. No grant currently recorded.
4. **🟣 After approval only:** clean outside-source temporary workspace; rerun original Ferry and RC3 stage, recheck *whole* source inventory/Git branch parity, issue new RC4-format approval ticket bound to current bytes; invoke only approved existing PPF R&R `build` action once; capture stdout/stderr, exit code, file SHA-256, tool versions and exact artifact path. No second compiler.
5. **🟠 Until APK proof:** no claim of successful compile. Once generated, independently inspect APK identity, manifest, min/target SDK, signing as debug-only and APK structure with qualified TOOL002 or equivalent; retain a rollback snapshot. Device install, functional behavior, release signing, publishing and phone updates each remain separately **🟣 Owner gated**. No Grandma relay or recovered v0.99 source is assumed.

**Jerry floorboard:** “build ticket exists” ≠ “build permission”; stage receipt path was ephemeral; local build host lacks toolchain; APK Builder candidate's PPF and R&R project's PPF are different manifests. Preserve all four distinctions in the UI and handoffs.

**Marusya continuity:** RC4 verified, no new compiler, no APK, no CI, v0.99 protected; RC5 **PREFLIGHT ONLY / OWNER BUILD APPROVAL REQUIRED**. Carry this record into the existing factory CURRENT, without superseding RC4 receipts.

## 🦴 BONE WATCH / MINING FINDINGS

- **Candidate bone:** A signed receipt tied to a disposable absolute stage path is *not portable authority*. Regenerate source-stage identity and approval ticket for the actual build host; test stale paths fail closed.
- **Candidate bone:** GitHub code custody and evidence archive custody are different; report tracked-source exact blob parity (17/17), evidence-only logs (3), and ZIP member integrity separately, not one misleading 20/20 number.
- **Candidate bone:** Build-readiness must test Gradle distribution, Android SDK/build-tools and signing mode independently of source/unit tests. This host demonstrably has Java but no detected Android toolchain.

No XP awarded or Bones promoted without appraisal. The Owner retains final approval.
