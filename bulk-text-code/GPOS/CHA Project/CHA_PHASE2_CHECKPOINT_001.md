# CROOKED HAND ARTIST — PHASE 2 CHECKPOINT 001

**Date:** 2026-09-19  
**Status:** 🟡 ACTIVE PHASE 2 / NO NEW AUTHORITY  
**Purpose:** Resume packet for the current verified Phase 2 state. Runtime evidence and the Phase 2 Field Manual remain controlling for this work.

## P2-01 — TEST PACK
**Status:** 🟢 COMPLETE / FROZEN

Frozen Create prompts:
- A FUN — A cheerful orange cat drummer in a tiny old pub, playful storybook illustration.
- B DESIGN — A clean retro-futuristic poster for a fictional moon cafe, strong layout, readable title area.
- C SCENE — A cozy fantasy workshop at night, warm lamps, tools, rain outside, cinematic but friendly.

Frozen Edit tests:
- A BASKET — canonical Basket source + mask; protected pixels must remain unchanged.
- B MUG — synthetic ordinary-object removal test; protected pixels must remain unchanged.

Machine test-pack path: `C:\CHA\PHASE2\TEST_PACK`

## P2-02 — NO-CREDIT ARTIST BENCHMARK
**Status:** 🟡 EXECUTION PROVEN / VISUAL QUALIFICATION OPEN

### Candidate 1 — OpenVINO Stable Diffusion 1.5 INT8, CPU
- 512×512, 20 steps.
- Model load: 30.63 s.
- Create A generation: 400.07 s.
- Result: 🟢 local no-credit generation works; 🔴 too slow for Phase 2 interactive core on current Grandpa hardware.
- Disposition: KEEP as proof/reference; do not use as current core artist.

### Candidate 2 — OpenVINO LCM DreamShaper v7 INT8, CPU
- 512×512, 4 steps.
- Model load: 30.40 s.
- Create A: 89.49 s.
- Create B: 82.86 s.
- Create C: 79.40 s.
- Result: 🟢 all three frozen prompts generated successfully; 🟡 visual quality still needs qualification.
- Current best local no-credit candidate.

### Candidate 2 — Intel UHD 620 GPU comparison
- OpenVINO reports GPU available: Intel UHD Graphics 620.
- Same model, prompt A, 4 steps.
- Load/compile: 125.35 s.
- Generation: 162.67 s.
- Result: 🔴 slower than CPU on this hardware.
- Disposition: CPU remains preferred device for this candidate.

## CURRENT OUTPUTS
- `C:\CHA\PHASE2\CREATE_OUTPUTS\OV_SD15_INT8_001\A_fun.png`
- `C:\CHA\PHASE2\CREATE_OUTPUTS\LCM_DREAMSHAPER_INT8_001\A_fun.png`
- `C:\CHA\PHASE2\CREATE_OUTPUTS\LCM_DREAMSHAPER_INT8_001\B_design.png`
- `C:\CHA\PHASE2\CREATE_OUTPUTS\LCM_DREAMSHAPER_INT8_001\C_scene.png`
- `C:\CHA\PHASE2\CREATE_OUTPUTS\P2_CREATE_CONTACT_SHEET_001.png`

## FROZEN / UNCHANGED
- No mandatory-credit backend may qualify as Phase 2 core.
- Existing LaMa masked-edit path and strict protected-region verification remain preserved.
- Foundation-model training remains out of scope.
- Do not polish UI before artist quality is good enough.

## NEXT EXACT STEP
1. Review Candidate 2 A/B/C visually against the frozen prompts.
2. If usable: qualify it as the first local no-credit Create artist and move to P2-03 CREATE lane.
3. If weak: record the failure mode and benchmark the next faster/better no-credit artist; do not bury the problem under UI work.

**Owner gate still open:** visual judgment of whether at least one Candidate 2 result is good enough to use.
