# Pocket Reader — FIX06 proposed visual direction / 2026-11-24
Owner GO follows explicit preview-before-bake proposal in FIX05 missed-requirement correction. Scope: visible design proposal and font shaping verification, NOT native source patch, bake, install, release or new features. FIX05 protected. No Image Creator.

## Requirement-to-evidence
- Numerals: FIX05 OfficeWidgets.compactReadout and pageIndicator have no numeric OpenType features. Local Alegreya Sans Medium OTF v2.007 actual Pillow RAQM shaping at 31/35px confirms lnum+tnum: ten equal advance widths; top and bottom ink-bound variation <=1px vs default top 2–3 and bottom 4. Six representative strings at each style/size fit modeled cells (12 fit assertions). Exact pinned Android TTF files unavailable locally; attempted upstream retrieval failed, no substitution or bundled font. Verify exact TTF GSUB and rendered output before native change; proposed Android setFontFeatureSettings("'lnum' 1, 'tnum' 1") for both readouts only if verified.
- Menu: procedural composition on unmodified Owner screenshot copy (Screenshot_20261124-205209.jpg). Original bounds x17 y427 width514 height901; proposed 100px header and eight 100px action regions within same bounds, roughly 48dp at screenshot scale. Group captions inside first row, no extra touch action, new header tracking/double keyline/close treatment, same label set, disabled Previous document retained. Emphasis of first action in each group and headings selected by assistant for Owner review. Native layout, font scaling, group accessibility, rotation, clipping, menu scrolling and focus NOT tested. No source code changed. No Forge/Art engine execution asserted for this Pillow preview. Visual acceptance still Owner gate.
- Preserve palette, approved font family, original artwork, rendering, print, anchor, gestures, menu placement, app identity. File-based bake delivery only if later approved. Search/swipe and commercial release remain separate HOLDs.

## Receipts / return
Technical report (Mario/Luigi lens): old-style vs lining metrics verified on local OTF; exact Android asset proof missing. Collaboration report (Ned/Smithers lens): both missed requirements now explicitly visible and tied to acceptance checks, no native proof or autonomous worker claim. Hermes candidate intake: test requested visual correction, not unrelated aggregate checks. Marusya: preview package saved additive beside existing Reader source. Next: Owner visual decision, then bounded native source correction after exact TTF evidence, actual UI/Ad checks and field acceptance. No earned Bone/XP.

- `GPOS_Pocket_Reader_TEST05_FIX05_SOURCE.zip` SHA256 `c4eabca98009f3364c37d0e87949988f2332d1bc8d04bcb0c7d7cb19c0f7e3dd`
- `Screenshot_20261124-205209.jpg` SHA256 `401bfae941e918acdee408642f28e35875cd890b12e470bcd7c6d1f9bf2b763d`
- `GPOS_Reader_FIX06_Visual_Comparison.png` SHA256 `2d7ccdf90fcd32e6e1b8fd54388241dafe619ec788c1d70d93430c79490376c6`
- `GPOS_Reader_FIX06_Proposed_Menu_Phone.png` SHA256 `dc93df302f7ac28a5495fe2a50c808d090dd9d724c23116f71d40e8b0f089ec9`
- `visual_metrics.json` SHA256 `1edca16f85def6f476b090a74ca42d95c459ddc91c663bebe9f27f20fcdae16c`
- `preview.py` SHA256 `6434ad0dee18c4b4f346cade255a663f4ea2162d1ba5663708efe36698ce1fb4`
