# GPOS Art Pipe / Art Fairy — Cypress lighting boundary lesson 001

**29 October 2026** · **Source-only learning specimen** · **No autonomous Art Fairy worker executed**

## Physical model to teach

A plank face and the cavity behind the plank are **different surfaces**. Their heights must not be used as a single continuous surface when estimating face normals. A dark gap can stay dark even when a bright edge artifact appears on the wood beside it.

## Actual previous failure

V04B Chameleon calculated central differences across the gap. It sampled the cavity's `heightMap` value of -3.5 as if the wood continued smoothly into the opening, bending the inferred surface normal toward a fake highlight.

Measured at default 768 × 240 wood source, Satin / 126° / strength 68 / depth 62:
- Gap-adjacent wood pixel samples: **3,072**.
- Before: **409** had red-channel brightening greater than 10 compared with unlit Gecko wood; worst was **+136**.
- After: **zero** samples brightened; worst increase **-9**.
- Cavity pixels: **unchanged**.
- Source geometry, nail positions, colours, source image masks and HTML structure: **unchanged**.

## Bounded repair method

1. Never use gap/cavity samples in the finite difference for a wood-face normal; substitute the current face height at the discontinuity.
2. In the three rows next to the cavity, cap illumination and suppress faux specular highlights. The air remains unlit.
3. Prove material away from that boundary retains its previous pixels.
4. Examine the **actual 390px Chromium output**. A numeric fix is not automatically visual acceptance.

## Remaining visual defect / open study

Tiny pale flecks persist in the *raw Gecko* 390px banner with **Chameleon set to RAW**. Therefore they are **not exclusively caused by Chameleon's lighting**. Distinguish source lip coloration, fine-grain variation, and browser `object-fit: cover` resampling in a subsequent *separate* investigation. Do not pretend this lighting-only repair removes all white flecks.

## Additional protected issue

Four-corner fastener geometry was approved in V03, but V04B changed it. That is a separate Owner-design regression. This Step01 **intentionally does not move or add any fasteners**. Reconcile with the protected V03 positions and rendered viewport in Step02.

## Qualification and authority

Art Fairy's existing historical Art School visual-master evidence and offline inspector trial do not prove an installed or trained autonomous art worker. This card is an inspected learning input for Art Pipe / Art School. No Art Fairy software deployment, factory CURRENT promotion, Bone ID, or XP.
