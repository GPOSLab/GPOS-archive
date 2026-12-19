# Marusya — GPOS CDU Tools v2.1 S9 real-device visual and functional acceptance

**Date:** 2026-11-20, around 20:19–20:20 America/Toronto. **Existing durable home:** `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`. **Class:** Additive field proof and Owner acceptance; no new factory, phone folder, auto-release, or protected-source modification.

## Outcome in My English
Owner showed GPOS CDU Tools v2.1 TEST actually running on Samsung S9/Android 10, in fullscreen and Samsung native Pop-up window. Owner explicitly: "everything looks perfect. I like it. The small version, the big version, the layout, the conversion tab, how we combine everything." This establishes *Owner acceptance of observed UI in these contexts*, not comprehensive technical certification or market release.

**Observed in screenshots:**
- `Screenshot_20261120-201922_GPOS CDU 21 TEST.jpg`: fullscreen CALC, 5-row full keypad, satin-silver / pale-sage theme, display `20.4 ÷ 2.03 = 10.0492610837`; leading `10` and minus/significance region visible (the originally observed left cutoff is absent in this example). One accurate observed arithmetic example, not all large-number stress cases.
- `Screenshot_20261120-201935_GPOS CDU 21 TEST.jpg`: fullscreen CONVERT, Category `Electrical`, Measurement `Voltage`, `1` `mV` to `V` showing `0.001`, correct visible conversion; category/measurement selectors and result displayed.
- `Screenshot_20261120-201929_GPOS CDU 21 TEST.jpg`: electrical Measurement dropdown with Voltage, Current, Resistance, Impedance, Capacitance, Power; categories now grouped instead of flat full-catalogue list.
- `Screenshot_20261120-202002_GPOS CDU 21 TEST.jpg`: Samsung stock pop-up window displays CALC with all five button rows and zero visible, no separate overlay service required.
- `Screenshot_20261120-201958_GPOS CDU 21 TEST.jpg`: Samsung stock pop-up window displays CONVERT with Pressure & Vacuum, `1 Pa → kPa = 0.001`, input/from/to/output entirely visible; contextual pressure-reference label present.

## Source and production-route provenance
- Existing Library source `GPOS_CDU_Tools_v2_1_UI_Polish_SOURCE_ONLY.zip` was previously locally tested (122 pure-Java tests) and saved with byte/sha readback.
- Existing one-paste S9 recipe: `GPOS_CDU_Tools_v2_1_S9_ONE_PASTE_TEST_BAKE.txt`. Its initial phone bake returned `GPOS_CDU_V21_HOLD=PINNED_ANDROID_JAR_MISSING` despite intact payload SHA and source-member SHA. The existing Android35 jar was subsequently found SHA-verified by an in-session `GPOS_ANDROID_JAR` export (`GPOS_EXISTING_ANDROID35_SHA_PASS`), without SDK reinstall, new folders or cloud; Owner pasted same recipe again.
- This turn's five screenshots show the real v2.1 TEST running and installed on device; there is **no newly supplied final terminal compile/signing receipt or APK file SHA** in this turn. Do not invent one, and do not confuse this with release, exhaustive category/factor checks, stress-number coverage, or third-party independent QA.
- Existing native route accepted by Owner: **ChatGPT self-contained in-chat copyable box → Owner single paste in S9 Termux → Lil Baker on-phone native bake → existing `Internal storage/GPOS/APKs/` TEST shelf → Owner real S9 visual checks**. No ZIP downloads or cloud/alternate production routes by default.

## KEEP / NEW / HOLD / NEXT
- **KEEP:** The installed v2.1 TEST visual treatment, layout, grouped converter navigation, full-screen and Samsung Pop-up behavior, protected earlier v1.3 and v2.0 installations, existing factory and phone folders. Owner explicitly considers the calculator+converter chapter successfully achieved on real hardware.
- **NEW:** Real-device Owner acceptance with specific witnessed examples replaces earlier v2.1 *S9 field-unverified* state. SDK issue was lookup routing, not missing component installation.
- **HOLD:** No claim of released APK, permanent signer/key continuity, full 122-case S9 execution, all converter units, extreme-number/round-trip and copying behavior, or new launcher icon. No automatic app reinstallation/uninstallation or signing changes.
- **NEXT:** Distinctive launcher icon `÷` primary with subtle `PSI ⇄ bar` second layer and existing premium silver/sage family remains an Owner-desired **future Art Line/native asset integration**, not present in this installed v2.1. Key generator installation was mentioned as **tomorrow's separate Owner-planned job**, not executed or authorized by this calculator receipt.

## Specialist / reliability handoff
- **Marge / Jenny:** retain Owner-approved light CDU aesthetic and successful responsive geometry as the accepted design reference; no unprompted rebuild.
- **Jerry:** do not regress to enormous menus, uncopyable code handoffs, clipped leading digits, large empty result panels or new APK/folder roads; show direct copyable block rather than file link.
- **Shaun FLYPAPER:** lesson candidate that later recipe revisions must inherit proven on-phone *SDK jar discovery*; source SHA PASS is not native oven PASS. Avoid repeating already closed oven qualifications.
- **Marusya:** this small additive receipt belongs beside existing source, no overwrite of large CURRENT; validate Library upload + list/readback. The Owner's acceptance is of observed UI/working examples, not an unissued production release.
- **Dobby / Gertruda / Bone Smuggler:** candidate reusable simple local recipe-to-device evidence path with one SDK routing regression caught and resolved; no Bone or XP granted.

## Evidence screenshot SHA-256 (exact uploaded screenshot bytes)
- `Screenshot_20261120-201935_GPOS CDU 21 TEST.jpg`: `28497beb376b4e35ba50f3a56551886d4789b0b487fc7e708b348227aedd874e`
- `Screenshot_20261120-201922_GPOS CDU 21 TEST.jpg`: `8c42742f2fab753776ab6ae3dca20d4345f33f4dae2d9a7a9957d0cdb2750bd7`
- `Screenshot_20261120-201929_GPOS CDU 21 TEST.jpg`: `c1e6c15bc4bbbf90a465960415f9f76946b8c83e7dbbd8a5764f356af6b6ac5b`
- `Screenshot_20261120-202002_GPOS CDU 21 TEST.jpg`: `1f8aa46d2373fc06ef699685881ce210983750c88f9a0d44076af42c17399564`
- `Screenshot_20261120-201958_GPOS CDU 21 TEST.jpg`: `2e27c0fbb11e619490b6245ea6776b9edaea8ad3001e437ec267eb2d77fe4e16`
