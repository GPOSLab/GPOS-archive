# GPOS — Gecko + Chameleon small material upgrades / Cypress V6 disposable laboratory

**Date:** 2026-10-28 America/Toronto. **Authority:** Owner: “Now let's upgrade gecko and chameleon a bit and continue learning.” Scope: isolated candidates and a Cypress preview. **No edit to installed Material Factory, approved source branch, V4 freeze or V5 candidate, no APK, signing, phone action, deploy or approval.**

## My English
Recovered the **real original Gecko v0.3.0 quality inspector from the existing GPOS private repo**, preserved the exact source, and ran its 14 original tests. Reused the exact original Chameleon v0.2.0 JS module and maintained the restricted `finish:'off'` compatibility fixture because the legacy Chameleon v0.1 coating runtime was not recovered locally. Created two small additive lab adapters—not wholesale engine replacements—to measure directional grain/glare and add restrained highlight variation. Applied the lab extensions only to image textures embedded in a copy of the V5 HTML, leaving the login text, geometry, events and rivet positions unchanged.

## Recovered actual sources and currentness
- Gecko quality original: repo `GPOSLab/GPOS-Reminder-Dispatch`, branch `gpos-mf-gecko-v03-lab`, path `mf-gecko03/gecko-v03-quality.js`, Git blob SHA `d07af65d535fa674e07f35fc18a87c561776a0f9`. Local `engines/gecko-v03-quality.js` verified byte-identical against Git blob SHA.
- Gecko original test: same repo branch, `mf-gecko03/test-gecko-v03.cjs`, Git blob SHA `e99f5d3901cda5ab78925e65c8e59cb75c5ab1cc`; local copy verified byte-identical. Existing original **14/14 PASS** under Node v22.16.0.
- Chameleon v0.2 source: Library original, SHA256 `8e55acc7ed00afd9fc2a89230f5fb74538a11e1f180e5fbbbbf19ab6c23b96e9`. Local module verified exact SHA256 and untouched. Real Chameleon v0.2 `.apply` called only with `finish:'off'`, which is compatible with the restricted fixture; full matte/satin/gloss was **not** run. New light/glint maths is in the separate v0.2.1-lab module, not retroactively claimed as original v0.2.
- **Gecko v0.2 original renderer NOT recovered/executed** in this laboratory. Gecko v0.3 is a seam inspector, not a material-generation renderer. Material Factory phone version/currentness is outside this scoped source upgrade.
- Frozen Cypress V5 `cypress_v5_relief_button_candidate.html` SHA256 `ad05bb12ecaf3c300a4a2ae39ad1f27be733da71afd9a2f25d314c3172a3c471` verified unchanged before/after. V4 was already Owner-frozen separately. V5 remains the visual LKG **candidate**, not an approved application master.

## New optional lab extensions (not production upgrades)
- `engines/gecko-v031-plate-audit.js`: v0.3.1-lab diagnostic, parent-pin Gecko v0.3.0, estimates grain anisotropy and excessive clipped highlights; only runs the original tile-auditor when texture is explicitly tileable. It is not normal mapping, a physical renderer, or an automatic taste validator.
- `engines/chameleon-v021-marine-light.js`: v0.2.1-lab surface light wrapper, parent-pin Chameleon v0.2.0, bounded directional glint on *existing image textures*. Zero-strength is identity, alpha unchanged, materials deterministic. The test stage restricted light output to max 16 channel steps, actual produced max 11/255.
- No deployed aliases, app versionCode, original module names, production recipes, source writes, installation or real autonomous crew execution.

## Measured disposable QA
1. **Original Gecko test suite:** 14/14 PASS; exact recovered source and test Git blob identity verified.
2. **New lab modules:** 18/18 PASS; intentional invalid buffer, unbounded light, transparent samples, no input mutation, missing legacy finish, glare saturation, and directional grain checks included. Original base modules not edited.
3. **Four real Cypress metal textures** (two diagonal header surfaces share existing image, separate Welcome and Login panels, raised CTA): processed by v0.2.1-lab; original Chameleon v0.2 entrypoint called in off-only mode. Changed RGB channel counts and signed grain directions captured in `MATERIAL_ENGINE_RECEIPT.json`. Each output max channel change 10–11. Alpha retained.
4. **IMPORTANT first failure:** initial speculative material recipe inverted/weakened the opposite anisotropy of Welcome/Login near zero (Welcome +0.484 → −0.043, Login −0.397 → +0.046). This recipe was REJECTED, not a successful image. Corrected grain angles on the disposable recipe only. Final Welcome +0.484 → **+0.533**; Login −0.397 → **−0.447**, opposite directions retained. No new gate weakened.
5. **Chromium+Playwright:** 360×800, 390×844, 412×915 all zero DOM geometry delta from original V5 for checked controls, no overflow, network requests or JS errors; 4 CTA + 2 lower-corner visible DOM rivets, and the 4 upper rivets remain image-rendered; Password Show and demo Sign in PASS. At 390×844 exactly 149,463 pixels changed **inside the login card**, ZERO changes outside the card. This is a material-only candidate, not a claim exact artwork approved.
6. **Original UI Forge M7.1:** GREEN across all 3 effective scroll-surface profiles, 0 problems; negative overlap RED, frozen-source modification RED.
7. **Original Ad Forge v0.7:** browser-executed representative mapped composition GREEN 88/100, 2 NEAR_RIGHT_ALIGN warnings, deliberate text overlap RED. **Not** v0.8 APK or native UI certification.

## Learning status; seven existing inspiration points, no approvals minted
1. Slime route: absent original Gecko v0.2 renderer handled by a small separately documented quality-inspector path; no claim full fallback renderer.
2. Self healing: rejected bad material recipe, repaired isolated recipe only; unchanged V5/V4 source. No crash recovery test.
3. Glass Memory: original Git blob and Library Chameleon hashes, frozen V5 hash checked; isolated outputs can be reconstructed. No formal archived restore exercise here.
4. Plant signal: measured clipping and anisotropy, caught a real material-direction regression; early-warning transfer to autonomous factory not proven.
5. Bacterial contracts: pinned parent interfaces and strict RGBA validation; 18/18 QA checks.
6. Pigeon currentness: historical V4 V5 not confused with new V6 laboratory image; original Gecko v0.3 seam auditor distinguished from v0.2 renderer; negative test clarified.
7. Energy gel: bounded 4 surface inputs and max per-channel change; CPU/phone battery/resource savings **NOT measured**.

All previously imported Seven Expeditions Learning Runtime v0.5 lessons remain **PENDING** unless independent live v0.5 readback proves otherwise. **No original Learning Runtime v0.5 DB was loaded or written in this mission.** The present notes are an additive laboratory packet to offer for its normal candidate intake later; not an approved new Bone, XP or guaranteed cross-chat integration.

## Role effects / handoff
- **Marge/Jenny:** bounded aim: safe material quality, preserve owner-frozen composition. Briefed as a documented reasoning lens, not autonomous characters.
- **Gecko** real original v0.3 code and new optional test module; **Chameleon** real original v0.2 entrypoint + new bounded lighting module. Both ran in disposable Node.
- **UI Forge and Ad Forge** original code reexecuted against V6; independent verification detailed above.
- **Gertruda/Dobby:** source hash pins and protected originals; no independent account workers claimed.
- **Jerry:** caught misleading “v0.2 Gecko renderer used,” wrong first orientation, and pixel-changed-within-card != source approved.
- **Marusya:** this dated additive handoff in sandbox; **not written into CURRENT authoritative external home**. V4 frozen; V5 previous candidate preserved. V6 = proposed optional material experiment only.
- **Donkey/Farnsworth:** 14 original +18 additive unit checks, browser/geometry negative controls, remaining physical device/approved image comparison HOLD.

## Verdict / next action
**GPOS OPINION:** GREEN isolated functionality of small lab quality and light extensions, YELLOW product taste, PURPLE adoption HOLD.
**DM OPINION:** Agrees. A real regression was caught and corrected. Subtle V6 result is appropriate for a bounded learning slice, not evidence of full physical material engine. Next separate action: Owner visual inspect V6; if accepted, find exact current Gecko v0.2 renderer/Chameleon v0.1 (and exact Material Factory integration contracts), then evaluate separate integration on copies and test native recipients only with separate permission.

## BONE WATCH / MINING FINDINGS
**Candidate only:** Anisotropy audit on *separate* material panels caught material-direction regression even while layout and general quality stayed green. Parent-version pin and optional tileability prevent misuse of seam checks on non-tileable gradients. For Dobby/Gertruda/Bone Smuggler dedupe against existing Plant Signals, Pigeon, Bacterial Contracts, Plastic Surgeon and Material Factory practices. **No Bone ID, XP or approval minted.**
