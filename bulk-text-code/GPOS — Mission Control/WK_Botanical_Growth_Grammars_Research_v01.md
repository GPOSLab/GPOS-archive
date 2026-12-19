# WünderKinder — Botanical growth grammar study v0.1

**Status:** RESEARCH ONLY. No Lil Dalí executable was changed, no AI was trained, no engine picture was produced.
**Owner correction:** Some leaves grow in opposite pairs from one node; others attach directly to the stem, especially tulip-like leaves. Step07 “each leaf needs a petiole” was an overgeneralization.

## Key construction principle

Select **plant architecture → leaf arrangement → attachment type → blade/frond geometry → flowers / seeds / cones → material finish**, in that order.

A species can combine several independent traits. These 12 entries are DRAWING PRESETS, not 12 exclusive botanical taxa.

## Researched starter presets

| Preset | Natural growth clue | Engine must do |
|---|---|---|
| `alternate_herb` | herb with alternating leaves: upright herbaceous stem | Exactly one leaf per node |
| `opposite_pair` | opposite-leaved twig or herb: upright stem with paired nodes | Two leaves originate from the SAME node |
| `whorled` | whorled leafy stem: upright stem | Three or more leaves originate from ONE node |
| `tulip` | Tulipa: bulbous flower with erect stem | Wide straplike leaves emerge low and/or clasp the stem |
| `fern` | typical feathery fern: arched fronds from crown/rhizome | One curved central rachis |
| `grass` | meadow grass: clumping or creeping grass | Long narrow leaf blade with parallel veins |
| `rosette` | dandelion: basal leaf rosette | Multiple leaves radiate near ground |
| `succulent` | aloe/sempervivum: fleshy rosette or branching succulent | Leaf or stem thickness is a primary shape parameter |
| `woody_branch` | tree or shrub twig: woody hierarchical branch network | Branch hierarchy from trunk to twigs |
| `vine` | clematis: climbing or twining stem supported by environment | Give vine a surface or support to climb |
| `conifer` | pine/spruce type: woody trunk and branches | Use needle or scale foliage instead of broad oval leaves |
| `compound_leaf` | pinnately or palmately compound broadleaf: one compound leaf on a twig | Leaflets attach to a shared leaf rachis; not the same as multiple twig branches |

## Rule corrections

- **Opposite:** Two leaves at one stem node; distinct from two leaves close together at different heights.
- **Alternate:** One leaf at each node, offset along the stem.
- **Whorled:** Three or more leaves at one node.
- **Sessile/clasping:** Some plant leaves legitimately attach directly to the stem. Do **not** draw fake petioles.
- **Ferns:** Fronds, rachis and pinnae; no flowers. Young fronds may unroll as fiddleheads.
- **Grasses:** Blade + sheath + parallel veins; not big broad oval leaves.
- **Compound leaves:** Several leaflets on one leaf rachis; not several whole leaves on the twig.

## Next small engine proof (NOT YET RUN)

1. Implement three additive, independently selectable profiles using the preserved WK002/WK004 drawing core: `opposite_pair`, `tulip`, `fern`. Do not modify original lessons.
2. Render a genuine 3-column image sheet using only procedural code, not external ImageGen.
3. Show direct in-chat light preview (the Owner-confirmed display method); keep producer and preview SHA and a replay receipt.
4. Test wrong-growth errors: opposite leaves split across nodes FAIL; tulip with imposed petioles FAIL; fern with flower FAIL.

## Source links

- **leaf_arrangement:** https://woodyplantstutorial.nres.illinois.edu/arrangement/index.html
- **tulip:** https://www.rhs.org.uk/plants/tulip
- **tulip_clasp:** https://www.worldfloraonline.org/taxon/wfo-4000039559
- **fern:** https://www.rhs.org.uk/plants/types/ferns/growing-guide
- **grass:** https://extension.umn.edu/agriculture/crop-production/weed-management/annual-grass-weeds
- **rosette:** https://www.rhs.org.uk/weeds/dandelion
- **succulent:** https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/cacti-and-succulents
- **woody:** https://www.arborday.org/tree-guide/classification-glossary
- **vine:** https://plants.ces.ncsu.edu/plants/clematis-cirrhosa/
- **conifer:** https://extension.umn.edu/garden-and-home/yard-and-garden/lawns-and-landscapes-in-minnesota/trees-and-shrubs
- **compound:** https://www.arborday.org/tree-guide/classification-glossary
- **flower_forms:** https://www.rhs.org.uk/plants/lilies

## Marusya checkpoint

**KEEP:** Existing WK Step04 flower, Step05 leaf, Step06 living joints, Step07 full petioles and all protected originals.
**NEW:** this additive research note and companion machine-readable JSON file.
**SUPERSEDE:** only the proposed *universal* petiole rule. For petiolate examples Step07 remains valid.
**HOLD:** technical integration, actual preview, autonomous learning/TOOL006 triggering.
**NEXT:** smallest three-profile renderer proof when Owner wants to continue art-engine build.
**Bone mining:** Candidate reusable rule: use species-aware topology before lighting/material polish. No Bone/XP awarded.
