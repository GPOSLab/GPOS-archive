# GPOS CDU Tools — v2.1 UI Polish / Marusya bounded checkpoint

Date: 2026-11-20, Toronto. Existing Library home: `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`.

## KEEP — Owner authority
- Existing Samsung S9 v2.0 app and proven v1.3 originals, signed APKs, no install / overwrite / uninstall.
- Approved satin-silver / pale-sage instrument look and tactile keypad; use stock Samsung Pop-up view, not separate floating overlay.
- Existing GPOS folders and native one-paste Termux/Lil Baker recipe when a *future* bake is authorized.
- Installed v2.0 had disposable signing key deleted, so no automatic in-place upgrade to `com.gpos.cdutools` is safe.

## Observed defects and Owner's UI correction scope
- S9 17:41 CALC real screenshot: leading significant digits clipped in long 443556 ÷ 6635.335 result; output must preserve beginning/sign and provide full-value access.
- S9 17:43 CONVERT real screenshot: oversized tab/header and 116dp output panel leave dead space; Samsung popup Convert result partially out of view.
- S9 18:51 CONVERT picker screenshot: one long flat 16-measurement list makes technical jobs hard to find. Owner approved concept of grouped categories (Electrical, Pressure/Vacuum, Pumps/Flow etc.) and requests keeping previous number/spacing repair.

## New isolated candidate, NOT on phone
- File: `GPOS_CDU_Tools_v2_1_UI_Polish_SOURCE_ONLY.zip`
- SHA-256: `348890b8cd2bd5c6298f6e1041b7d51401d289370c4c752dedd90fdd4926d24d`; ZIP 18,669 bytes / 14 members, internal per-member hash manifest verified.
- Exact v2.0 source parent ZIP SHA-256: `d8e066fbd49d5470003b5f37cc4d70b641ea237d426c025eb6db6ac5cc940186`.
- Calculator numeric readout now uses leading-preserving horizontal scrolling; long press copies full calculator string; number font scales by length. Converter output smaller/scrollable with long press full value; compact tabs, 72dp output, smaller margins/captions, ScrollView for popup.
- Group picker `Pressure & vacuum`, `Electrical`, `Flow & pumps`, `Mechanical`, `Dimensions & materials`, `Thermal & everyday`. Secondary measurement picker shown only for multi-measure groups. Original 16 dimension indices remain; new voltage/current/impedance SI prefix conversions in their own dimensions (not circuit/pump calculations). Contextual warnings only for pressure/actual CFM.
- Original `CalculatorMath.java`, `UnitConverter.java`, and launcher foreground/background resources unchanged byte-for-byte; previous approved palette retained.
- Original v2.0 one-time signing script is retained only in a *fail-closed* form (`GPOS_CDU_V2_HOLD=POLISH_SOURCE_ONLY_SIGNER_AND_OWNER_INSTALL_GATE`); no build/installation approved.

## Actual local tests
- `javac --release 8` core and converter QA: **122 passed**. Java source parser: **4/4 parsed**. XML parse: **5/5**. Protected source/asset equality: **4/4**. ZIP CRC and member SHA manifest pass. These are **local/source** tests, NOT native S9 UI or app tests.
- No actual UI Forge, Blue Dragon, Marge, or art worker execution claimed; Marge/Jenny geometry and resource analysis applied in chat only.

## Current workflow and Library incident
- Preserve existing `GPOS_CDU_Tools_v2_0_Marusya_Recipe_And_QA_2026-11-20.md` version 4. Multiple large Library replace attempts were associated with errors and not verified successful.
- Trial alternate **add-only** method in the SAME Library folder: upload this small dated checkpoint and the standalone source candidate as new files, **one operation at a time**. Verify exact filename/path/size using folder `list` and readback/materialization, rather than assuming `search` indexes ZIP files.
- Library write trial itself is not considered passed until separately verified; no new folder, service, account, or parallel CURRENT authority.

## NEXT / HOLD
- 🟢 Isolated source candidate + local proof; 🟡 new grouped/compact native UI untested on S9; 🟠 old signing key unavailable, native graphical Art Line execution unproven; 🟣 Android bake/sign/install/release require a separate Owner gate. Do not repeat previous oven qualification.
- Next safe stage: approve S9 package strategy and inspect actual native full-screen and popup results after a *separately authorized* single bake; no device mutations as part of this checkpoint.

## Bone watch
Possible reusable finding: Library add-only checkpoint + explicit browse/hash retrieval might avoid fragile large-version-replace path; **unproven until write and readback**. Category navigation may improve technical-vs-everyday finder ergonomics. Existing Dobby/Gertruda/Bone Smuggler dedupe/appraisal only, no Bones/XP awarded.
