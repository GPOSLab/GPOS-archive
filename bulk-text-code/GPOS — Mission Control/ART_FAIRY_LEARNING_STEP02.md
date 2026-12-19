# GPOS Art Pipe / Art Fairy — Reality-First Lesson 002

**29 October 2026 · Cypress wood LAB · Owner review pending.**

## The missing gear: output geometry versus the actual visible crop

What looked like a two-nail result was a *different underlying count* plus a cropping problem. The V04B source previously placed THREE nails on each of THREE planks (nine metal heads), at x stations 7.2%, 50%, 92.8% of the 768px source. `object-fit: cover` fits the source's 3.2:1 ratio into a much narrower banner and crops left and right source edges. Thus most of the underlying nails were invisible; the remaining ones were not in four approved corner stations.

**Lesson for existing Art Pipe:** design-approved *visible* positions are required—not just source-position parameters. Preserve four at top-left/top-right/bottom-left/bottom-right through the renderer, crop, export and final phone display.

## Reality-first source check on pale flecks

The RAW Gecko image beside a cavity is already dark: within 1, 2, and 3 raw-source pixels from gaps, maxima of red-channel values were 161, 169, and 173 respectively. There are **zero** pixels with red > 175 in that three-pixel band. This means the raw Gecko source does not literally paint a white halo in that band at the tested seed. The browser screenshot still shows some pale-looking flecks and its bright `SECURE WORKSPACE` text sits just above the lower gap. Resampling of irregular, high-contrast edges remains a plausible contributing factor, not a proven sole cause.

The two diagnostic browser images remove the caption, and the second switches the finish to RAW, without editing the shipping candidate. The source gap and corrected lighting are unchanged by the four-nail patch.

## Actual Step02 experiment

- Preserved STEP01 source as immutable baseline. Corrected Chameleon STEP01 code unchanged, sha256 pinned.
- Changed only Gecko's procedural nail *placement list* to two top and two bottom heads. No decorative CSS screw elements.
- Interior boards receive no automatic extra heads; the single-plank setting still gets four.
- The sample at 768×240 produced four connected nail-head regions. Browser viewport visibility measured at 360, 390, 412, 1100px, not merely inferred from screenshots.
- Distinguish restored four-corner **arrangement** from exact old CSS-pixel positions: the new source anchors were moved inward to survive cropping and therefore differ from old decorative offsets.

## Art Fairy practical quality questions

1. Are exactly four embedded nails visibly present at actual mobile width, without duplicate fasteners?
2. Do the nails read as hammered into timber rather than decorative shiny buttons?
3. Does the lower lettering visually compete with the gap or mislead us into thinking it is a light leak?
4. Are pale flecks still perceptible in the no-caption RAW diagnostic?
5. Did any unrelated texture, gap or lighting pixel change?

## Scope of training

This is a learning specimen and tested source recipe. The actual installed Art Fairy worker has **not** been trained or executed. No autonomous Fairy results, Art School v004 master changes, release permission or Bones/XP are claimed.
