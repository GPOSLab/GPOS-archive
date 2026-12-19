# GPOS — Froggy LAB15B: stronger existing-engine material trial

Date: 2026-11-08 America/Toronto. Owner GO: try one stronger material recipe before considering Gecko/Chameleon upgrades. Existing Froggy LAB14 approved artwork is protected. No native build/install/signing/skin integration or engine upgrade authorized.

## Current status
- LAB14 remains approved shape / preferred visual reference. LAB15 is original mild 80/20 trial. LAB15B is a **stronger, unapproved candidate**, not a replacement.
- Recovered exact original Gecko v0.1 + v0.2 extension from `/mnt/data/gpos_eq_labsources/MaterialFactory_ANDROID_API36_SOURCE.zip`; used actual original Chameleon v0.1 and recovered v0.2 JS module. Original files untouched.
- Real material render: Gecko v0.2 `rubber`, seed `GPOS-FROGGY-LAB15-80M20S-20261108`, original green `#b4c99c`, scale 28, contrast **66** (was 15), variation **60** (was 18), 256px RGBA. Chameleon v0.2 matte 80%, satin 20%; satin lightStrength **22** (was 7). No new engine code or fictional frog-skin preset.
- To prevent colour washout, a **bounded procedural compositor** converts genuine factory output's green-channel luminance into a transparent dark-green microtexture; it is then clipped to the LAB14 hand silhouette with 0.90 overall opacity. This compositor is distinct from original engines and not engine-native PBR. Actual LAB15 texture remains intact as independent comparison mode.
- Early internal attempt using a nearly white multiply texture visibly washed out the hand. Rejected before delivery; replaced with transparent darker microtexture to preserve the palette. Do not call every intermediate candidate PASS.
- HTML candidate: `Froggy_LAB15B_Stronger_Material_Comparison.html`, SHA256 `dac0b326890f6b8c0b8e32e048fe44701cea2ce29bfa26fa7426191309554ea3`.

## Real evidence
- Source-level identical LAB14/LAB15B `c12` outline and all three web membrane paths; exact geometry preserved. No source modifications to installed Froggy v0.2.
- Headless Chromium `page.set_content` at **360, 390, 412 CSS px**, full screenshots available; all three comparison branches and 10-band EQ present, no horizontal overflow, 18px selector and +0.5 dB adjustment work, no JS page errors. Browser receipt `LAB15B_chromium_receipt.json` PASS 3/3 profiles. Actual Android/S8 touch, native app, build, GPU and browser download-to-device not tested.
- Browser screenshot at 390px: `LAB15B_390.png`; original, subtle and stronger three-way visible comparison. Stronger material visibly mottled in enlarged rendering, but at 18px still subtle and potentially over-textured. Human Owner judgment is next gate.
- `factory_mat80_satin20.png` is genuine engine-generated 80/20 texture; `factory_lab15b_organic_microtexture.png` is compositor-derived transparent dark-green finish layer. Engine recipe JSON and structural check JSON included.

## Routing / hold
- Marge/design: exact shape locked; material variation only. Jenny/UI: HTML candidate not a native APK. Jerry: visually inspect at 18px; avoid mistaking browser controls for phone proof. Mayya/Donkey: browser PASS at specified scope. Farnsworth: visible material difference is not evidence of aesthetic improvement. Spike: protected app deployment HOLD. Dobby/Gertruda/Bone Smuggler: candidate reusable pipeline finding only; no Bone/XP.
- Next: Owner visual verdict, ideally on side-by-side actual-size three-way. If no clear improvement, retain LAB14; **do not upgrade engines on this basis**. If visually preferred, separately authorize Android integration/physical touch qualification.
