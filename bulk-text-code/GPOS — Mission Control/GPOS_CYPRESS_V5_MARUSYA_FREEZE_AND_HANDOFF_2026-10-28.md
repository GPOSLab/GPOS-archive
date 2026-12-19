# GPOS Cypress — V4 visual FREEZE; V5 relieved metal Sign in — additive Marusya checkpoint

**Local date:** 2026-10-28, America/Toronto. **Authority:** Owner requested "Freeze that and make sign in button also relief. Volume, same type of metal, 4 countersink rivets in the corners." **Boundary:** UI preview only; no APK, native Android, login backend, device installation, source-branch write, or release.

## Human meaning / Owner intent
- **V4 visually frozen as baseline by the Owner's instruction**, within this design workstream only. This is *not* proof the earlier unrecovered approved Deep-Metal master was found, and not an Owner signoff to deploy.
- Preserve four original metal panels: two diagonal upper panels, one Welcome rectangle, one login rectangle; **six panel rivets unchanged**.
- V5 edits **only Sign in CTA**: raised machined teal-alloy finish with directional metallic sheen, dimensional bevel, top lip, deepened cast/contact shadows, inset screw-seat detail and **four real rendered countersunk corner rivets**. Total visible decorative rivets: six panel + four button = ten. Preserve button size, position, wording and click semantics.

## Exact protected source and surgically bounded output
- **Frozen V4 HTML:** `/mnt/data/cypress_four_plates_v4/cypress_four_plates_v4_candidate.html`, SHA256 `3c771a912b40c8d6977419830b403d5ef60f527b3ded22ef2c06fbe485ab9935`.
- V5 HTML: `/mnt/data/cypress_relieved_cta_v5/cypress_v5_relief_button_candidate.html`, SHA256 `ad05bb12ecaf3c300a4a2ae39ad1f27be733da71afd9a2f25d314c3172a3c471`.
- V5 actual browser screenshot: `v5_relief_button_preview.png`, SHA256 `bf3f2fee9fe9690991b53d5418da527c6a9948511ad7b3cad6a9ccfc8ae0094b`.
- Close detail: `v5_relief_button_detail.png`, SHA256 `36325eeed9765d213e382cc0e7ee48f03583979247374131cfa81b27d615c0c1`.
- Source construction assertion: deleting V5 additive CSS and restoring the original Sign in button markup reproduces frozen V4 byte-for-byte. Frozen V4 SHA verified before and after.

## Actual tests / evidence — disposable independent local tooling
1. **GPOS Chameleon v0.2 original engine** executed through Node with restricted `finish:off` compatibility fixture; v0.1 historical coatings absent. `300552` RGBA channel values changed, output `cta_chameleon_teal_metal.png`. Treated as colour/sheen maths on a Pillow/NumPy-generated texture, *not full brushed steel physics or production Gecko render*. Actual original Gecko renderer NOT run.
2. **Chromium/Playwright actual screenshot and interaction test**, 360×800, 390×844 and 412×915: 0-px delta on seven original control and panel rectangles, no horizontal overflow, network requests, or page errors; accessible Sign in button found; 4 decorative rivets in button corners, panel rivets still 6 total; show/hide password and demo submission PASS.
3. **Chromium visual pixel-diff** at 390×844: 35,452 changed pixels within a bounding region around Sign in **including its cast shadow**; 0 changed pixels outside that region. Initial checker erroneously restricted the shadow area (2,526 pixels counted outside) and failed; measured actual changed bounding region and corrected the *test allowance*, not the design. Preserve this QA seam as evidence, not a design failure.
4. **Original UI Forge M7.1** (SHA256 `19a225f999d2fd3d42bc99ee24dcd06d7a8e4c3f6b735d9d09b350bccc9c4986`) executed from fresh Chromium rectangles, GREEN x3; deliberate overlap and frozen-source-change both RED.
5. **Original Ad Forge v0.7 HTML** (SHA256 `d76dd908b82cca9b0c6e1653ecca8bcbf4aff1ce623897f4690bb057fb0656f8`) executed in Chromium against a manually mapped representative composition: GREEN 88/100, two `NEAR_RIGHT_ALIGN` warnings; deliberate collision RED. Advisory composition only, not native app/UI signoff; v0.8 Android APK not executed.
6. QA records: `V5_BROWSER_QA.json`, `V5_PIXEL_DELTA.json`, `V5_FACTORY_QA.json`, `V5_SOURCE_AND_MATERIAL_RECEIPT.json`, builder and QA scripts in same directory.

## Truth statuses / opinions
- **GPOS OPINION:** 🟢 V4 freeze and protected-source checks, genuine original Chameleon v0.2 limited treatment, UI Forge/advisory Ad Forge/browser QA; 🟡 V5 artistic approval pending; 🟣 native/production route HOLD.
- **Independent DM OPINION:** Agrees on successful isolated modification. The raised button is now visually metallic and volumetric; user judgment is required to decide whether the extra rivets feel too mechanical, and whether contrast matches approved Cypress styling. More shading is not automatically better.
- **Jerry:** distinguish six panel rivets from four *additional button* rivets; dark/metallic button is still a working CTA and must retain text contrast/accessibility; do not call an exact-pixel untouched plate proof an approval of the unrecovered historical master.
- **Marusya:** this file is an **additive local handoff**, not a write to the GPOS CURRENT authoritative external home. No older approved master overwritten. Keep V4 frozen until explicitly unfrozen by Owner. V5 is a separate candidate.

## Next action and BONE WATCH / MINING FINDINGS
**Next:** Show V5 light inline screenshot and detail close-up to Owner. Owner may APPROVE/REVISE/HOLD the raised button. If approved, reconcile approved source lineage before any native integration; keep V4 as rollback.
**Candidate only:** A small interactive control can be a standalone material part while the rest of a four-plate UI remains pixel-identical. Visual-effect pixel masks must include intended shadow spread; premature narrow masks create false QA failures. Dedupe under existing Plastic Surgeon / UI Forge / Glass Memory / Jerry seam controls. **No Bone ID or XP claimed.**
