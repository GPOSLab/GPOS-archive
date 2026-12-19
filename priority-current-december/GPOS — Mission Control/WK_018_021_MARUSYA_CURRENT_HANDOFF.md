# GPOS WünderKinder — Lil Dalí lessons 018–021 / CURRENT LOCAL HANDOFF
Date: 2026-11-03 Toronto-local. Work order: `GPOS-WK018-021-CODE-ONLY-REVIEW`.

## Owner authority and current mission
Owner asked GPOS/DM to independently make several progressive geometry improvements to the orange foam glider using the original uploaded photo, rather than requesting every small aircraft curve. No external image-generation model or new app/engine permitted. Owner wants a small almost-invisible signature. No GPOS production installation, external app, network work or modified protected source authorized.

## Concrete changes done (all new, source-preserving)
- Lesson 018: original procedural broad-tipped main wing contour, opposite wing derived from shared geometry, wider root attachment. Existing defective fuselage/canopy and earlier tail retained for one-change teaching contrast.
- Lesson 019: original thicker tapered fuselage and broader, contoured black canopy following the fuselage with visible orange nose.
- Lesson 020: V-tail overlap and a rounded visible third/far-side horizontal stabilizer; joined orange hub.
- Lesson 021: retained 018–020 geometry, added green foam flecks and small restrained environmental touches. `WK` smile retained below 32 × 13px.
- The Owner's JPG is NOT reproduced inside the authored drawing. It appears ONLY in the separate comparison sheet, explicitly labeled a reference photograph.

## Real assets
Original new drawing source `/mnt/data/WunderKinder_Lessons_018_to_021_Original_Glider_Study.py`; baseline source modules and photograph read-only.
New bounded code-only runner `/mnt/data/GPOS_WK_Image_Routing_Incident_2026-11-03/Code_Only_Runner_v03/wk_code_only_runner_v03.py`; prior v0.1 and v0.2 preserved.
Pinned work order `authorized_wk018_021.json`, 15 exact source/data SHA-256 entries in `source_manifest.json` and 10 exact PNG/SVG SHA-256 values in `expected_outputs.json`.
Qualified images and SVGs `/mnt/data/GPOS_WK_Image_Routing_Incident_2026-11-03/Code_Only_Runner_v03/qualified_wk018_021/`.
Final PNG `WK_Lesson_021_Orange_Glider_Study.png`; four-up classroom chart `WK_018_021_Self_Review_Grid.png`; independent photo comparison `WK_Owner_Photo_vs_Lesson_021_Inspection.png`.

## Evidence and limitations
- Initial prototype visual review caught an erroneously positioned reference crop because the original JPG is EXIF rotated. Corrected by `ImageOps.exif_transpose()` before cropping comparison ONLY.
- Initial geometry test sampled the incorrect tail-junction coordinate; actual shared point (525,204) was verified by overlapping polygon inclusion and test corrected. No drawing was falsely promoted from that failing QA.
- Rebuilt local candidate: **22/22** lesson checks PASS; second complete rendering through executable pinned code-only v0.3 produced the **same 10 PNG/SVG output hashes** as the preceding self-review candidate.
- Isolated runner negative/refusal challenge: **31/31** PASS including wrong tool (`image_gen.text2im`, DALL-E), wrong engine, missing hash, wrong seed, unauthorized destination, false subprocess success with no artifacts. This is an ACTUAL bounded execution, not a ChatGPT-wide tool selector intercept or hardened network isolation.
- Original photo, baseline lessons 015–017 and original drawing modules unchanged; current runner stages checked copies. No external image generator called, no pretrained model, no native Grandma device execution, no installed application.
- Art is stylized 2D and should not be claimed as photo-identical perspective reconstruction or automatically visually accepted. Narrow nose/foam texture remain deliberately simplified.

## Status, next step, whose turn
**Stage:** Original code-only Art School lessons 018–021 completed; self-review done, original photo used as reference; Owner visual approval not demanded for intermediate revisions.
**GPOS engineering** 🟢 bounded source/route and output hashes qualified locally.
**Visual likeness** 🟡 noticeably better vs 017, but human approval pending.
**Global routing interception** 🟠 NOT installed/qualified; remain open. This runner does not disable `image_gen` elsewhere in ChatGPT.
**Owner** 🟣 Optional ONE final visual opinion when convenient, no micromanagement or repeated requests required.
**Who's turn now:** GPOS has completed this bounded 4-lesson set. Any next newly scoped art change requires a current task, not another automatic global production claim. Owner is not required to provide microfeedback. Do not silently alter or replace proven output.
**NEXT:** If Owner comments, adapt only those visual differences into follow-on Lesson 022, run through same bounded source/provenance gates after pinning new manifest. Preserve current 021 baseline and exact output hashes; never use external image generation as a substitute.

## Hermes/Jerry/WTFK + mining
Hermes: carry original-job identity and wrong-route recurrence to existing Learning Runtime/Bone-appraisal route when an actually available authorized connector is proved; no automatic cross-chat promotion claimed. Jerry: prevent repeated owner micromanagement, wrong-device engine substitution and mislabeled 017 artistic acceptance. WTFK: no contradictions between local runner qualification and unqualified global tool choice.
Bone candidates (not awarded): owner-photo EXIF-normalized inspection to avoid false comparisons; explicit separate engineering geometry checks and visual interpretation; four-stage independent feedback before Owner gate; original renderer-only run pipeline with negative wrong-tool checks. No Bone/XP invented.

## Two opinions
GPOS 🟢 local bounded execution 022? — NO: 018–021 only. 🟡 visual quality. 🟠 global routing unresolved.
DM: agrees; no further prompt to Owner for small fixes, no claim of photo-perfect artwork.
