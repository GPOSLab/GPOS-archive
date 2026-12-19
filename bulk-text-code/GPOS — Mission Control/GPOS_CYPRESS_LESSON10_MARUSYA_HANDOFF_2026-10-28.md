# GPOS Cypress / Lesson 10 — Marusya additive checkpoint
**Date:** 2026-10-28 (Toronto). **Status:** 🟢 disposable material checks, 🟡 visual acceptance, 🟣 production/Owner HOLD. NOT a replacement governing CURRENT record.

## My English
We made thin and medium full Cypress test screens and one heavy **header-only** sample to compare apparent steel-plate depth. Medium has a controlled contact shadow under the diagonal upper plate and around the Welcome/Login boundaries. It is the review candidate, not a new approved master. The lower triangle is still metallic, and the existing four main plate layout, six outer rivets and four button rivets remain in place.

## Provenance (actual bytes; baseline unmodified)
- Frozen V5 original login HTML SHA256 `ad05bb12ecaf3c300a4a2ae39ad1f27be733da71afd9a2f25d314c3172a3c471`.
- V8 prior learning HTML SHA256 `d8cb8810089803835045b1cd6ce0fc0c49cdad5b5616b64cd460475e1283cf27`.
- V9 candidate medium HTML SHA256 `574ad4fae66f156f4957d586a3c7b863f8589f77c7a0e801a472ec7b69a28c4c`.
- V9 candidate thin HTML SHA256 `26202f5fd8414ee394c9cb835ee7e0a5155f026454c51161ba3a74cd5b12644b`.
- Baseline V8 HTML restored exactly after reverse-image-swap check; all nonmaterial HTML bytes matched.

## Execution and outcomes
- New Chameleon `0.2.4-lab` calls original Chameleon `0.2.0` via an explicit **finish:off only** dependency fixture, and adds bounded 2D contact-depth shading. It does **not** restore missing v0.1 coatings.
- New Gecko `0.3.4-lab` audits relative near/far luminance, upper/lower plate contact, alpha and shadow direction. Real original Gecko `0.3.0` 14/14 tests PASS; new combined negative/positive tests **18/18 PASS**.
- Chromium: 360×800, 390×844, 412×915 PASS without JS exceptions, network or horizontal overflow. All tracked controls show zero geometric drift from V8; four Sign in rivets and two bottom corner rivets preserved, with header rivets in original texture unchanged. Password reveal and demo submit PASS.
- V8→V9 medium screenshot pixel difference outside the login card: **0**. Within card: **37923** changed pixels.
- Original UI Forge M7.1 on actual measured DOM regions: 3/3 GREEN, overlap-negative RED, frozen-source-negative RED.
- Original Ad Forge v0.7 poster/composition `layoutAudit`: GREEN 88/100 with two `NEAR_RIGHT_ALIGN` warnings; deliberate text collision RED. The audit uses a representative mapped layout, **not** pixel/perceptual approval of the actual app.
- Heavy profile: the actual original-engine header output was produced and compared at the same crop under the same light. **Full heavy screen was not completed** after a bounded render-time overrun. Do not count it as a passed full-page test.

## Learning / limitations
- **Candidate Lesson 10:** Raised plate perception is a relationship between a lit lip and a contact shadow falling onto the neighboring material. A larger shadow need not produce a better UI.
- Not a physical metal/PBR model, real energy benchmark, Android APK, live Material Factory upgrade, autonomous crew/tool installation, or real device proof.
- Neither the original Learning Runtime database nor the canonical CURRENT project sources were changed. Seven earlier lessons and new Lessons 8/9/10 remain candidates pending the established appraisal/Owner gates.
- 🐭 Jerry seam: real current source, experimental version and prior approved design are distinct; moving zero controls ≠ visual approval; heavy sampled ≠ full heavy qualified.
- 📝 Marusya: V5 frozen, V8 preserved, V9 medium disposable candidate; missing Chameleon v0.1/Gecko v0.2 renderer integration and Owner review are OPEN.
- 🦴 Dobby/Gertruda/Bone Smuggler: candidate 'compare near/far shadow response with protected source and source-provenance check' for dedupe against old Lesson 3/5/6; no invented Bone ID, XP or approval.

**One next action:** Owner reviews V8 vs V9 medium before any further material edits or product integration.
