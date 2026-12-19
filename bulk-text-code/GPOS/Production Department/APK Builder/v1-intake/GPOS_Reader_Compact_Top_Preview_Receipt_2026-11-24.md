# Pocket Reader — compact top correction / whole-composition return
2026-11-24 Toronto, continuation of FIX06 polished preview. Owner explicitly pointed out excessive spacing of search, minus, zoom percent, plus and print and asked for actual correction; earlier top bar request missed. Preview only, no native source, APK, signing, launcher, artwork or font changes. No bake until full visual approval.

## Actual effect
Recovered prior HTML and modified only four optical offsets (search +15px, minus +3px, plus -3px, print -15px). Existing artwork and 48px modeled touch bounds unchanged; no extra filename width claimed. Real Chromium rerender; previous/new icon-center gaps at 360 width 53/40/40/53 -> 36/42/42/36; outer span 186 -> 156. 320 width 53/38/38/53 -> 36/40/40/36. Four profiles checked: 360x740, 320x640, 412x915, 800x360. All 11 named menu rows preserved, row fit and 48px heights, no touch overlap, menu clearance, bottom geometry unchanged and 9999 / 9999 proxy text fits. Actual closed/open screenshot pixel delta confined to top toolbar x295..715 y81..118; all other pixels identical to previous preview. Source ZIP SHA256 unchanged 5def7cefc8ef01c5ebd5502e3a9a90f862b9a6aec9a4da2b87a84387458c2758. Lato proxy retained, actual Alegreya Sans native proof pending. Search disabled; no new functions. Prior Ad Forge audit not rerun; no UI Forge engine or separate worker claims. Browser geometry, not Android proof.

## Barrymore / Hermes / return
GPOS and DM GREEN bounded preview correction, YELLOW final native visual and functional proof, PURPLE source integration/bake until Owner complete preview approval. Incident ORANGE: earlier correction requests not closed in one requirements-to-evidence pass. Jerry and Hermes: recheck all existing requirements together after any delta; actual result rather than new promises. Ralph common sense: visually inspect group before presenting. Proposed offsets assistant-selected, not yet Owner-accepted. Marusya additive receipt; prior artifacts preserved. Next: Owner visual decision on full corrected preview, then narrow native integration and file-based recipe with new identity and checks. No Bone/XP award.

## Evidence SHA256
- preview.html: `ceccb74bec8d5dd4c4cd0d5b8c1d974c357253f09a77d612e722651ea34de5fb`
- render.py: `6ab6bb3ac5f4f4dda8416be5455b6a5ceee82150c804d6b87dea3c85f607dc79`
- report.json: `dbb73cb400cb1fb69c3284b7c6077da4c2cba42baad716861716cce4ce6bcb56`
- Reader_Compact_Top_Closed.png: `76f9ba1a600a81154b6e56bdcf44657e82800a36704097f4d4838ea11efc2b62`
- Reader_Compact_Top_Menu.png: `a5ecd5dc52e3954dd727f3ad657d65f4ff6d182102397129ee119cad7cf066b6`
- Top_Before_After.png: `2ce12f2a9287f05402572b962bb072075cb07803e52005f3aa5fdec877e79f26`
- GPOS_Reader_Compact_Top_Preview_Evidence_2026-11-24.zip: `aefa61585d0361c34e14b01794c33026f02c2eda68de54635127080432126902`
