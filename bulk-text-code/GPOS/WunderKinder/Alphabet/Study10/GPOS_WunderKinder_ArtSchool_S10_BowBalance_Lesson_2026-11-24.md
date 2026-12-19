# GPOS / WünderKinder Art School — Study 10: B+C combination and outer-bowl weight balance
Date: 2026-11-24 (America/Toronto)
Status: **ISOLATED DRAWING STUDY; OWNER REVIEW OPEN**. Not a new master and not a retroactive change of the Christmas freeze.

## CURRENT source and authority
- Owner froze D06 and S08 as a working pair until Christmas. No original replacement or freeze release.
- S09B is source-level **straighter-bow** candidate; S09C is source-level **fuller-leaf** candidate. Both were reviewed earlier, neither Owner-approved as a master.
- Owner directed a B+C combination, with upper curvature given a little more weight and the lower outer sweep balanced, leaving twin chisels and engraving intact.
- All inputs were inspected locally, S09B and S09C extracted from `GPOS_WunderKinder_ArtSchool_S09_Comparative_Study_Evidence.zip`; parent hashes preserved in `GPOS_WunderKinder_ArtSchool_S10_Receipt.json`.

## The one Art School lesson
Hypothesis: improving formal family balance requires **selective pressure through both outer bows**, not global thickening.

Method — executed as local Python procedural vector geometry, **not** independent agents:
1. Recover S09B path, including flipped orientation, stricter terminals and the existing outer-bow curvature correction. Keep D06, S08 and the S09 parents protected.
2. Build **B+C control** by transferring S09C's +7.8% full central-leaf pressure profile to S09B; the centreline is held fixed.
3. Build **S10 balanced** from that control with a feathered +10% local pressure on the *upper* outer arch and +7.5% on the *lower* arch, relative to baseline width. Both pressure windows fade before terminal ends. Do **not** thicken the scroll tips.
4. Keep all three engraved/relief path geometries identical to S09B; modify the single integrated body path only. Maintain SVG vector format and deterministic seed-free rendering.
5. Compare D06 + S08 frozen, D06 + B+C, D06 + S10 at equal *ink* cap height, then at document-header size.

Note: +10%/+7.5% are **local experimental geometry values**, not the GPOS 7%GR improvement doctrine.

## What was actually tested
- Vector XML parsing and rendered PNG decoding: success for both variants.
- Shapely polygon validation: positive/valid on parent and both variants.
- Tip regions unchanged; centreline unchanged; independently carved groove, cut-edge light and V-facet path data unchanged.
- Protected D06, S08, S09B/C original bytes were verified unchanged against SHA-256.
- Re-ran the script twice; generated SVG/PNG comparison outputs had **7/7 identical SHA-256 hashes**.
- Readable S glyph at simulated document header size: inspected visually in actual preview; physical print fidelity and device/production integration not tested.

## Actual visual result and unresolved concern
- The B+C combination changes the S's posture visibly more than the outer-arch pressure alone.
- S10 has a slightly firmer upper and lower arch, but the contrast against B+C is **subtle at document size**. Treat this as **YELLOW artistic result**—not proof of completed family matching.
- Do not continue thickening indiscriminately, and do not promote a trial to Christmas-frozen status until Owner judges it.

## File and continuity map
- Main derivative: `GPOS_S_ArtSchool_S10_BalancedOuterBows_CANDIDATE.svg`.
- Controlled parent combination: `GPOS_S_ArtSchool_S10_BC_Combined_CANDIDATE.svg`.
- Large and small preview PNG, macro PNG, source Python and truth receipt packaged alongside protected parents.
- Next: Owner selects frozen S08, B+C, or S10 as preferred *design direction*. This does **not** override the explicit Christmas freeze without separate Owner decision.

## Applied specialist methods (not autonomous execution)
- **Marge:** keep architectural D06, protect curl character and reject uniform stroke swelling.
- **Art Fairy/WünderKinder:** one source-based lesson: bow-pressure modulation with equal-size before/after.
- **Jenny/Donkey method:** parent hashes, polygon checks, repeat rendering, tip/engraving invariants.
- **Jerry:** avoid false claims of visible improvement at small size.
- **Marusya:** KEEP D06+S08 frozen; NEW S10 trial; HOLD artistic promotion; return to current DS work card.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: conditional, region-specific glyph stroke modulation using the same centerline, with protected tips and engraving. Qualify by a future unseen letter and actual-size print before claiming broad reuse. No Bone or XP awarded.
