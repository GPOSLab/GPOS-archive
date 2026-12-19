# MARUSYA — GPOS CDU Tools v2.0 Direct Termux Recipe — CURRENT CANDIDATE

**Date:** 2026-11-20 (America/Toronto)
**Existing home:** `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`
**Owner instruction:** `Go Termux recipient to me` interpreted with recent prior corrections as **one self-contained script pasted directly into Termux**, no manual download, no ZIP courier, no cloud, no new permanent phone folders. Owner asked next version including converter, launcher icon, native UI repairs and Art Line handoff, keeping the approved satin-silver/pale-sage CDU aesthetic.

## Candidate / SHA provenance
- `GPOS_CDU_Tools_v2_0_Source_Candidate.zip` SHA256 `d8e066fbd49d5470003b5f37cc4d70b641ea237d426c025eb6db6ac5cc940186`, 13 entries including README and SHA256SUMS.
- `GPOS_CDU_Tools_v2_0_DIRECT_TERMUX_PASTE.txt`: the full self-contained one-paste `python3 - <<'PY'` block embedding the exact archive. This is a **delivery recipe**, NOT proof of on-phone execution.
- Pinned Android 35 `android.jar` SHA256 `4566663c3876e022b4fa4ced8c8697c4ab1688267f090114fd92d027b32e619b` is the already proven S9 oven input; recipe reuses it rather than installing an SDK.
- New distinct package `com.gpos.cdutools` version 1 (`2.0`): deliberately **side-by-side** because installed v1.3 `com.gpos.calculator` was signed with a discarded one-time signing key; no uninstall/upgrade claim. All previous v1/v1.1/v1.2/v1.3 artifacts unchanged and preserved.

## Actual candidate contents and implemented functions
- Native app with **CALC + CONVERT** tabs; original `CalculatorMath.java` retained byte-identical; five functional calculator key rows. Full-height proportional native layout with responsive key deck, LCD numeric autosizing and ellipsized expression line. Existing approved light palette maintained, restrained native tactile gradient on buttons. Real S9 visual and touch outcomes NOT YET FIELD OBSERVED.
- Native VectorDrawable/adaptive icon manually authored as Android resource XML and referenced directly by `android:icon` and `android:roundIcon` in manifest. This is **real native source integration**, NOT a Blue Dragon or UI Forge engine receipt or final Owner icon approval.
- Offline `UnitCatalog.java` + `UnitConverter.java`: 16 curated categories (Pressure, Torque, Force, Length, Airflow, Temperature, Mass, Volume, Area, Speed, Power, Energy, Density, Resistance, Capacitance, Fuel economy). Useful metric/imperial units and tested conversions. Pressure includes Pa/kPa/MPa/bar/mbar/psi, water and mercury mm/cm/in columns, kgf/cm2. Pressure is core. Gauge/absolute/differential semantics not silently changed; CFM not SCFM; US/Imperial fuel economy distinguished; inverse and affine conversions handled explicitly.
- Phone build output if PASS: **existing** `Internal storage/GPOS/APKs/GPOS_CDU_Tools_v2_TEST_SIGNED.apk`, flat in existing folder. One-time disposable TEST key removed and output hash compared; no auto installation, release or installed-v1.3 change. Scratch only under existing private LilBaker and cleaned on exit.

## Actual checks in assistant local environment
- **51 local JVM conversion/arithmetic tests PASS.** Specific measured conversions include water/mercury centimetre columns, kgf/cm2, psi, inHg/mmHg, inch-pound torque, CFM, fuel, absolute zero invalid input and round-trip.
- MainActivity + all pure Java compiled against **artificial Android API stubs** using `javac --release 8` — *syntax/type-pattern local evidence only*, NOT a native Android SDK compile, link, on-target Android run or native visual proof.
- `bash -n` Baker PASS; source/resource XML parsed PASS; direct-paste Python syntax PASS; entire archive SHA and each source entry SHA PASS; archive CRC PASS; original `CalculatorMath.java` byte equality to v1.3 source PASS.
- Local wrong-device simulation: outer wrapper authenticated package SHA then inner S9 baker returned `GPOS_CDU_V2_HOLD=WRONG_DEVICE_NOT_S9`, no APK and no leftover temporary folder; this is **simulated**, not a real S9 test.
- **NOT EXECUTED:** actual S9 v2 native aapt2/d8/zipalign run, real TEST signing, copy to visible phone shelf, installation, icon render, user interaction, converter on handset, Blue Dragon engine, actual UI Forge producer. Actual on-phone success marker `GPOS_CDU_V2_SIGNED_TEST_APK_PASS` is an expected future marker, not a current PASS.

## Owner/crew/authority constraints
- Existing single Production Department; no additional folder or parallel factory. One-paste Termux route as established. No Image Creator, cloud, CI, KeyGen app, new network permission, or updating original app.
- **R client ambiguity:** User previously said `proper R client integration`. Current documented interpretation is Art Line methods, but there is **no source-verified distinct R client executable/integration**. No claim that a separate client is integrated. Existing real Art Line R-014F first-pass routing gap remains OPEN. Only `METHOD_APPLIED_IN_CHAT` is supported for Marge/Jenny/UI Forge/Blue Dragon planning, plus authored native resource files; no independent producer receipts.
- 🟢 Candidate packaging/source integrity/local JVM QA; 🟡 native interface, icon and hardware field QA pending; 🟠 Art Line engine receipt absent and native layout still unproven; 🟣 install/release separately gated, v1.3 protected.
- NEXT: Owner copies entire direct-paste recipe into S9 Termux once. If successful, capture screen output including SHA and existing visible APK path. Owner separately decides installation and visual acceptance; if build fails, use exact HOLD code for surgical repair, no preliminary toolchain retesting.

**Jerry / FLYPAPER / PUMPKIN:** no fake full art crew, no repeat courier/bake loops, no new folder or upgrade promise, no silent tampering with v1.3. **Marusya:** this candidate status supersedes only earlier PLANNED v2 scope, not proven v1.3 field state or unresolved native visual defects. **Dobby/Gertruda/Bone Smuggler:** candidate reusable bundling pattern = verified source → verified native build → signed TEST → existing shelf with readback; no new Bone/XP.

## 🦴 BONE WATCH / MINING FINDINGS
Existing recurring finding about source-vs-field proof and missing native art handoff was applied to new candidate; stronger app-symbol-to-manifest source guard is a plausible improvement, pending appraisal. No Bone/XP awarded.

## 2026-11-20 17:11 — Owner S9 Termux receipt: paste failed before build; direct-paste representation repaired

- **Actual S9 evidence:** Owner screenshot `Screenshot_20261120-171103_Termux.jpg` shows `GPOS_CDU_V2_HOLD=PASTE_CORRUPTED` and returned normal `$` prompt. This is base64 decode integrity failure before source extraction, Android compilation, signing or installation. **No v2 APK was built or installed by this attempt**. Protected v1.3 remains unaffected by this script.
- **Cause supported by investigation:** prior assistant response assembled its displayed copy-button string separately from the authentic 22,914-byte stored v2 recipe, introducing invalid payload content. This is a **handoff/content-copy defect**, not evidence of a source or oven defect. Do not blame Owner's Termux clipboard without evidence.
- **Repair:** The exact unchanged v2.0 13-file source archive (source SHA `d8e066fbd49d5470003b5f37cc4d70b641ea237d426c025eb6db6ac5cc940186`) was recarried in an XZ-compressed TAR envelope, base64-encoded; all files' original SHA256SUMS entries remain present and are verified before native build. New compressed envelope SHA256 `6c6f9d2d478fab0a2d64fcbc7276fad739683887c902945ee274de23597a7222`.
- **Original existing Library one-paste file overwritten IN PLACE:** `GPOS_CDU_Tools_v2_0_DIRECT_TERMUX_PASTE.txt`; new bytes = 18,092; file SHA256 `617eb24f410d23bf37704dfb985dad58823d8310871ee83a12a2dfc761148df0`. No new folder/source variant/new factory, no phone changes.
- **Fresh local checks:** Python wrapper syntax passed; in isolated non-S9 shell with existing LilBaker fixture, compressed payload authenticated, original SHA256SUMS passed, then original S9 builder correctly stopped at `WRONG_DEVICE_NOT_S9`; wrapper reported `NATIVE_BAKE_EXIT_69`. Temporary source directory cleaned. This is **NOT** real S9 native build PASS.
- **User-facing contract:** deliver a single exact copyable in-chat script from the saved bytes, not a manually reconstructed/malformed duplicate or a tool output that fails to display. No downloads, no cloud, no new phone folders, no new build campaign.
- **NEXT:** Owner may paste complete corrected in-chat code once. On phone proof, inspect exact `GPOS_CDU_V2_SIGNED_TEST_APK_PASS` and shelf path. Installer remains separate, as does real native UI QA and Art Line qualification. Preserve other approved v1.3 properties and old signer boundary.
- **FLYPAPER/Jerry:** found a copy-interface seam: a server-side validated file is not equivalent to a model-retyped clipboard string. **Marusya:** in-place supersession with proof boundary. **Dobby/Gertruda/Bone Smuggler:** recurring handoff defect captured as candidate reusable lesson; no awards/XP.
