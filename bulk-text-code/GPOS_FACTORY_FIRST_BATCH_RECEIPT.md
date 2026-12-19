# GPOS Production Factory — Material Workshop Gecko v0.1 — First-Batch Qualification
Date: 2026-10-10
Disposition: **🟢 Local Android-source/browser functionality qualification; 🟣 Native APK / phone installation / release HOLD**.

## Owner authority and scope
Owner authorized continuing development and explicitly required **HOMER TASTE THE FIRST BATCH BEFORE RELEASE**. Approved visual direction: dark olive hard-coated metal (not brushed), compact professional phone layout, smaller preview, rulers and optional grid, compact left-aligned rounded action buttons. No external AI image creator, no Chameleon build, no publishing, cloud payment, app installation or unrelated changes.

## Source provenance / least privilege / Gertruda & Ray
Recovered RC3 complete Android source as baseline; preserved every input under its own original folder. New isolated candidate: `Material_Workshop_v01_OLIVE_FUNCTIONAL_CANDIDATE`. Source is under `app/src/main`, package `com.gpos.materialworkshop`, version `0.1.0`. Fully protected engine, original functional workshop.js, MainActivity.java, ExportPolicy.java and manifest have exact SHA256 equality vs baseline (see `evidence/PROTECTED_SOURCE_MATCH.json`). No persistent shared state was changed; T20 optimistic lock not applicable for isolated local files. No new permission, network, paid API, remote device/PC, or signed APK.

## What was actually built
- Real Android WebView source HTML with additive CSS `visual-olive-functional.css` and additive `olive-controls.js`. Reuses working original Gecko renderer, original Export PNG, Save JSON Recipe, import recipe, presets, seed, material/style settings, contrast/variation/grain scale, 3x3 tiled preview.
- Compact visible material and render style selectors delegate to existing data-material and data-style buttons; no fork of rendering logic. Source controls remain present and functional.
- New optional Expand/Compact preview control, existing grid and 3x3 seam mode remain independent of the 512x512 live source canvas.
- Rulers retained from RC2/RC3. Olive hard-coat study asset is a documented derivative of existing Gecko brushed metal base with non-directional hard-coat treatment; **this is NOT evidence that Gecko core natively supports matte hard coat**.
- Native bridge remains same original restricted Android SAF export code, **not itself tested on an actual Android installation**.

## Actual qualification evidence
- Gecko original Node tests: `19/19 PASS` (fresh; see `evidence/GECKO_ENGINE_19_OF_19.txt`).
- Gecko full factory audit: `9/9 PASS` (fresh; see `evidence/GECKO_AUDIT_9_OF_9.txt`).
- Android static/security checks: `24/24 PASS`, JSON receipt and stdout.
- Java `ExportPolicy` actual JVM tests: `16/16 PASS`, no network or Android runtime implied.
- Gecko+CSS+JS embedded Chromium with simulated Android bridge: `54/54 PASS` at 360,390,412 CSS px. Actual real canvas renders, new selectors, controls, active buttons, independent view-grid semantics, valid PNG, JSON save then reload and precise setting recovery.
- Independent additional UI regression `27/27 PASS`: disabled Chameleon and unimplemented updates, expand/collapse, long label overflow, 48px touch, malformed recipe rejects, no unhandled JS exceptions.
- **Actual recovered UI Forge M7.1 engine** consumed real DOM bounding boxes for 24 interactive routes + generated canvas at three phone widths: all 3 profiles **GREEN**, zero reported collisions, short targets or route errors. First gate was YELLOW on input colour and sliders; input areas enlarged and gate repeated until GREEN. Reports in `evidence/UI_FORGE_M7_REAL_*.json`.
- Homer actual browser-exposed PNG: `evidence/HOMER_ACTUAL_EXPORT.png`, decoded and opened (256x256 RGBA). Exported JSON recipe in `evidence/HOMER_ACTUAL_RECIPE.json`. **Independently re-rendered that exact recipe with preserved Node Gecko**; browser output and Node RGBA hashes were **byte-identical** (`evidence/HOMER_INDEPENDENT_PIXEL_PARITY.json`). This is strong material correctness evidence; simulated native bridge is not a real device file save.
- Visual screenshot: `evidence/OLIVE_FUNCTIONAL_390_PHONE.png`, full scroll `evidence/OLIVE_FUNCTIONAL_390_FULL.png`; reviewed and corrected dark unreadable Base colour/Texture direction labels before final check (Lisa). Grid visible in earlier internal snapshot; final screenshots show Grid OFF to distinguish optional overlay from exported pixels.
- Natural HTTP browser navigation attempted with restrictive CSP/unchanged assets but current environment returned `net::ERR_BLOCKED_BY_ADMINISTRATOR` on local 127.0.0.1 navigation. The successful Chromium tests embed the actual HTML, real Gecko JS, real CSS and neutralize CSP for the injection fixture. **Therefore, CSP-enforced direct-host boot is unverified**, not PASS. `evidence/NATURAL_HTTP_BROWSER_BOOT.json` records the blocker. No security-policy bypass.

## Explicit deferred gates / HOLD
1. No Android SDK, Gradle CLI, Android build-tools or emulator available in this local execution environment. **No APK has been compiled, signed, installed or launched**; no Phone/Grandma files changed. The source is an APK build *candidate*, not a downloadable APK.
2. Actual Android WebView startup, restrictive CSP/file origin, JavaScript/native bridge, SAF choose folder + permission persistence, OS-recognized saved PNG and JSON, recipe document picker, process-kill/relaunch, phone orientation/safe-area and touch behavior require the existing qualified GPOS APK Builder route and genuine device testing.
3. Actual v0.1 updater and Chameleon unimplemented and marked disabled.
4. New hard-metal surface is a decorative composited study derivative, not separately qualified Gecko core material.

## Crew specific corrections
- Marge: preserve Owner-accepted dark olive visual language and smaller canvas presentation.
- Jenny: additive precise DOM/CSS wiring, unchanged protected Gecko / Java bridge.
- Lisa / UI Forge: surfaced low contrast text and four undersized active UI controls; corrected and measured in actual browser.
- Bart / Jerry: grid independent and buttons do not collide; disabled controls and long preset names tested.
- Kirill persona: first use material/style presets and export visible; not physical child testing.
- Mayya persona: actual readable exported PNG, JSON settings round trip, fresh Node parity; phone native proof explicitly missing.
- NDT: unchanged security source and malformed recipe reject; actual file/permissions boundary still on HOLD.
- Homer: **TASTE THE FIRST BATCH FIRED for local browser output**; real phone TASTE NOT FIRED, since APK not created.
- Karren / Farnsworth: reconciled source, tests and limits. No blanket PASS from source checks and no invented Android readiness.
- Spike: **🟡 RESTRICTED source-test candidate; 🔴 HOLD Android release until qualified phone evidence**.
- Marusya: isolated candidate record only, canonical shared CURRENT and Owner device folders unchanged.

## Next exact command scope (only after verified qualified phone build road)
Build the isolated Android source with existing GPOS phone APK Builder without changing keys/permissions/package identity. Preserve baseline, capture builder command, APK manifest/package/version/digest/signature, install to real phone, test real Gecko render, 512px rulers/grid, 3x3, 256/512/1024 export, saved image opens from GPOS scoped folder, JSON save/load restores, phone app restart, no Internet, no unnecessary permissions, failure paths and rollback. Re-run Homer on the actual APK; only then can Spike evaluate release.

## BONE WATCH
Candidate finding: deterministic Gecko recipe + real in-browser PNG + independent Node RGBA parity is strong cross-runtime proof of the material engine, while app integration/SAF remains an independent risk. UI Forge must check **all** compact controls including `input[type=color]` and range sliders; fixing only the two export buttons would be a false accessibility PASS. No Bone promoted.
