# GPOS CYPRESS — V10 combined rivet placement + machining marks (Lesson 11)
**Date:** October 28, 2026 · **Disposition:** 🟢 disposable tool tests; 🟡 candidate visual acceptance; 🟣 Owner gate for production or master replacement.

## My English
The existing four metal plates are preserved. We placed six complete inset rivets in the opposing diagonal/trapezoid header pieces (three each), four in the separate Welcome rectangle, four in the Login/email rectangle (including its two original bottom rivets), and retained four countersinks on the raised Sign in button. **Total: 18.** Minor directional machining striations and restrained polishing halos were applied without adding rust or obscuring text.

## Exact source protection
- Frozen V5 HTML SHA256 `ad05bb12ecaf3c300a4a2ae39ad1f27be733da71afd9a2f25d314c3172a3c471` — protected and unchanged.
- V9 medium baseline HTML SHA256 `574ad4fae66f156f4957d586a3c7b863f8589f77c7a0e801a472ec7b69a28c4c` — protected and unchanged.
- New V10 disposable HTML SHA256 `6c7cb7f5eb98335ee3cf1f7799dc19db000a30fe3d8f9067d28610ca7846584c`.
- Strict reverse transformation reproduces original V9 HTML exactly after removing **four replaced material image payloads** and **six new decorative DOM rivets** plus corner-position style override. Existing input labels, handlers, dimensions, password and demonstration CTA untouched.

## Executed instruments (not simulated departmental approvals)
- Original Chameleon v0.2.0 applies restricted colour/light (`finish:off`) to four RGBA material textures. v0.1 predecessor not recovered; satin/matte/gloss full engine remains HOLD.
- New experimental Chameleon v0.2.5-lab adds deterministically seeded and bounded anisotropic micro-machining and low-intensity edge/scuff response; four real pixel outputs produced.
- New experimental Gecko v0.3.5-lab audits alpha, rivet-core protection, channel limits and grain direction. **22/22 actual positive + negative tests PASS** (including inverted orientation, extreme/invalid inputs and deliberately corrupted rivet cores). Original separate Gecko v0.3.0 test runner **14/14 PASS**.
- Original UI Forge M7.1, on **actual Chromium DOM rectangles** at 360×800, 390×844, 412×915: **3/3 GREEN**; intentional control overlap and modified-frozen-source both **RED**.
- Chromium browser: 3/3 responsive geometry exactly equal to V9 for relevant original regions (max delta 0px), no horizontal overflow, no JS exceptions, password reveal and demo sign-in operate. Screenshot isolation: **0 changed pixels outside login card**. No backend and no credentials transmitted.
- Python/Pillow/OpenCV physically moved four inherited header rivets inward, added two around the diagonal edges and composed visible images; they are not 'automatic Gecko v0.2' actions.
- Ad Forge original previous v0.7 mapped composition result 88/100 is historical and **not rerun** for V10. Do not translate poster score into rivet/visual proof.

## Learning disposition and next action
**Proposed Lesson 11 / candidate only:** Surface imperfections need to be directional, extremely restrained, and audited separately from functional geometry. A material may have 18 correctly counted rivets yet still have bad clipping, unreadable labels or oversized defects; real screenshot inspection must challenge the metric. The first V10 visual check indeed caught clipped diagonal fasteners and a subtitle-adjacent screw. Bounded fix moved them inward and repeated the browser checks. The first repeat ran into a process timeout after creation of the new HTML; separate subsequent Chromium QA completed successfully. Neither failure is erased.

🐭 Jerry: Two triangular-looking header pieces are technically opposed trapezoidal plates; do not conflate 6 header rivets with the separate 4+4 rectangular +4 button. Keep demo/real sign-in distinct.

📝 Marusya: V5 frozen approved base, V9 prior disposable candidate, V10 Owner-review-only. Preserve exact filenames/hashes, bounded failures, no automatic current-source overwrite. **Next:** Owner inspect V10, specifically fastener fit, machining strength and Welcome subtitle clearance. Then choose whether to keep candidate or iterate; separate production authorization required.

🦴 BONE WATCH / MINING FINDINGS: Candidate “fastener-count correctness is not fastener-placement quality; natural grain and bounded wear require independent orientation + no-damage guards.” Dedupe with existing Lesson 3/5/6 and Lessons 8–10; **no Bone ID, XP, lesson approval, or runtime import**.
