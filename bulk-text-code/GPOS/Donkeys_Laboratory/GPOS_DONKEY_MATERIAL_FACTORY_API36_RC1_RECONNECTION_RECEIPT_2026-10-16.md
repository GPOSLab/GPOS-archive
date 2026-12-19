# GPOS DONKEY LAB — FIRST RECONNECTION NATURAL SPECIMEN

**Case:** `DONKEY-MF-API36-RC1-20261016`  
**Date:** 2026-10-16  
**Scope:** Owner-approved controlled reconnection; **read-only physical package inspection** of existing Material Factory Android API36 RC1 artifact. This is a new Donkey evidence receipt in the existing laboratory, not a new test department.  
**Target:** `/GPOS/Projects/Material Factory/MaterialFactory_API36_RC1_DEBUG.apk` — debug candidate, **not identified as the version presently installed on Owner phone**.

## My English
Donkey was selected in this natural work session *without the Owner naming Donkey in the current GO*. We opened the existing Material Factory build and compared the actual app package with its source and archived build receipt. The package is genuine and consistent with the documented Oct 14 build. We did **not** run the app on Android, so this is **not** a launch or updater PASS.

## Source and exact identity — TOOL005 / Gertruda
- Source home: `/GPOS/Projects/Material Factory/`; separate candidate files materialized to a disposable read-only working copy; no original modified.
- Artifact: `MaterialFactory_API36_RC1_DEBUG.apk`.
- APK bytes: `457,809`.
- APK SHA-256: `6f7636367a92c1c9588ea100c66c7671ad23d47ad80c30a7d830949652ecffe3`.
- Original source ZIP SHA-256: `fbe05ab28db50ff154bcf0422616d5bf4f6a5a0f45609dada5f63f6fb07d5172`.
- Preserved build-proof ZIP SHA-256: `91385f1a67061c41e511f620b092e4433578cea21283d9697630b48c1fc4b776`.
- Proof ZIP contains `app/build/outputs/apk/debug/app-debug.apk` identical, byte-for-byte, to this standalone APK.

## Actual Donkey / Dobby evidence — FIRED
- All three archive CRC checks: **PASS** (`zipfile.ZipFile.testzip()` inspected decompressed members).
- Source assets: **27**, APK packaged assets: **27**, source-to-APK exact byte matches **27/27 PASS**. These include Gecko and Chameleon assets. This proves packaging identity, **not** functional rendering.
- Source AndroidManifest has **0** declared `uses-permission` entries; no declared INTERNET or broad storage permission in this candidate source. This is a source-level check, not Android runtime permission acceptance.
- APK has `APK Sig Block 42` structure marker. Archived October 14 `APK_SIGNING_REPORT.txt` reports Android v2 signature verified and debug signer. **Cryptographic signature independently re-verifying with apksigner was NOT RUN** in this environment.
- Archived PPF build evidence reports inspect/test/build exit 0, 29/29 Android source static checks and 26/26 Java ExportPolicy checks; **these were inspected as historical receipts, not re-executed here**.

## Jerry / current-app anti-downgrade seam
The source file `upgrade-v02.js` explicitly disables Android update controls and labels APK updater unqualified. `component-updaters.js` explicitly says it supplies offline **update-status entries**, **not an installer or network checker**, and lists Material Factory 0.3.0, Gecko 0.2.0, Chameleon 0.1.0. This is the **API36 RC1 preserved candidate** only; the Owner subsequently reported successful operation of an **existing built-in updater** in the installed Material Factory. Do not infer this older candidate represents the installed version or deploy it over that version. To prove present-day updater behaviour, identify installed package/build/signature and inspect supervised in-app upgrade + rollback separately, after exact Owner authority.

## Evidence-layer disposition
| Layer / claim | Result |
|---|---|
| Library artifact present, checksum equals recorded checkpoint | 🟢 PASS |
| Standalone APK and embedded build-proof APK same bytes | 🟢 PASS |
| ZIP integrity; 27 source ↔ bundled assets match | 🟢 PASS |
| Source AndroidManifest and archived build QA reviewed | 🟢 PASS for stated read-only inspections |
| Native Android install, startup and Gecko/Chameleon rendering | 🟣 NOT RUN / HOLD |
| Real built-in updater install, recovery, in-app user experience | 🟣 NOT RUN / HOLD |
| Signature trust / commercial release / real-device verification | 🟣 HOLD |
| Cross-chat, unattended automated Donkey dispatch | 🟡 NOT PROVEN |

## Actual integration and limits
**Mission Control / TOOL006:** Work selected the existing Donkey Laboratory and this bounded offline target without a Donkey-specific reminder in this turn. **FIRED here: procedural routing and tool selection inside this chat**. A universal software hook for all GitHub builds, other chats, devices and future tasks is **not installed or proven**. Do not call this full automatic-dispatch repair.

**Donkey Test #1:** practical GPOS product build evidence checked. **Test #2:** N/A (this was not an idea evaluation). **Independent QA:** artifact/hash proof carefully scoped; no separate device/GUI independent run; Spike release HOLD. **Marusya:** the record itself preserves identity, result and next action; must be read back after upload. **Shaun/Reliability:** original automatic-dispatch gap remains **OPEN FOR NATURAL PROOF**, not closed by this one procedural event.

## Handoff
1. **KEEP** recorded file/package integrity PASS and APK/source equality; no rebuild to prove the same data.
2. **HOLD** all actual-device, updater, signing/release and native functionality claims until the current installed Material Factory identity and a qualified target environment are established.
3. **NEXT NATURAL BUILD:** test the new/changed artifact in Donkey without Owner reminder. Record actual selected tools/test receipt, then affected regression and Independent QA; repeat on a second different project before calling cross-project dispatch reliable.
4. Do not start or modify the disabled Overnight Sheep automation, and do not use RDC, install/uninstall, or update any Owner device under this scoped operation.

## Two opinions
- **GPOS — 🟡 YELLOW / evidence-qualified GREEN for package integrity:** Donkey procedural routing FIRED in this one bounded mission; cross-chat automatic dispatcher and runtime qualification stay open.
- **DM — 🟢 GREEN for reuse, 🟣 HOLD for release:** Good first practical proof; the most valuable finding is source/package identity plus the status-only update controls, not an argument to ship a newer APK.

## 🦴 BONE WATCH / MINING FINDINGS
- **Source-versus-embedded APK comparison** is a reusable Donkey file-integrity test recipe and belongs under existing Tool Room/Donkey QA; candidate lesson, no new Bone ID or XP.
- **Updater-status UI vs actual updater** is a provenance/usability trap. Existing Jerry, QA and version-currentness mechanisms already address it; merge, do not promote duplicate Bone.
- **No additional unproven claims**.
