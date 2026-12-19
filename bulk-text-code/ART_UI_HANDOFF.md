# Micrathene Browser — GPOS Art / Product / Engineering handoff 0.1

**Status**: Working production brief, not qualified visual assets or a device-tested UI.
**Owner decision**: No Canva. Browser-first hybrid; compact expanding website-media panel; Back / Reload / Tabs / Media / Menu; meaningful ad+tracker blocking and screen-off website audio are mandatory. No local music library; radio-player work parked.

## Product and Marketing: why it exists
The initial consumer is a practical user on an older resource-limited Android phone, beginning with Samsung Galaxy S8 Android 9. Prioritize familiar browsing, useful privacy controls, actual compatible screen-off video/music listening, and measurable performance against Brave. Do not claim “fastest,” “all ads,” “any YouTube,” “safest Android 9,” or market demand without measured evidence. Working name Micrathene is not trademark/store-cleared.

## Marge — creative direction (proposal for Art review)
A small original elf-owl identity with an unmistakable silhouette even at 16 and 24 px. Avoid copying photographs or third-party owl logos. Functional visual priority: webpage > current URL and shield > navigation > media controls. Adopt a restrained high-contrast palette, not a dark neon sci-fi cockpit. Favor readable text labels for five bottom navigation buttons at least during first use.

## Blue Dragon / Icon Maker handoff
Existing v0.5 95% qualified export proves the pipeline on two unrelated app-concept adapters, *shared-basket@1* and *reminder-attention@1*; it does not establish a Micrathene adapter or an original owl asset. Proposed six semantic roles: launcher owl, Back arrow, Reload circular arrow, Tabs stack, Media (browser-source playing, not local music-library glyph), Menu. Supplementary address glyphs: shield active/inactive and bookmark off/on. This is a spec; the actual exported app icon family, hashes, 16/24/32/48 and adaptive launcher checks are **NOT RUN**.

When an actual GPOS producer runs, use existing `gpos.ufa/0.1` provenance plugs; if there is no qualified generic owl-concept adapter, perform bounded original-artwork-to-vector handoff or obtain Owner signoff for a new adapter within existing producer, rather than pretending the two existing adapters support arbitrary concepts. Record source and output SHA256, project file and raster contact sheet.

## UI Forge vM7.1 input checks
Test at 360, 390, 412 logical widths and at actual Galaxy S8 dp metrics when available. Address row: 48dp shield target, flexible URL/search region, 48dp bookmark target; 48dp minimum interaction rectangles and correct focus/keyboard handling. Lower toolbar: five equal slots, minimum 48dp height/target, bottom inset handling. Show small contextual media strip only when supported site media is detected; expanded in-page panel should overlay no more of the viewport than needed, dismiss easily, and never take the source tab out of memory just to save RAM. No permanent second Media destination. Disabled/paused/unsupported indications must be truthful and accessible to colour-blind users.

UI Forge M7.1 has prior bench-qualifications on other GPOS products; no Micrathene geometry receipt yet. On qualified integration produce exact 360/390/412 report and visual screenshot including 2x font scale, keyboard raised, portrait, shield panel, tabs dialog, expandable media and resumed-page state.

## Jenny / Mario technical integration
Do not bake premature Android UI source into art approval. Pull **actual** Blue Dragon and UI Forge assets only after provenance/QA. First GeckoView LAB shell is a technical skeleton, not final art. Keep `targetSdk 36`, `minSdk 28`, `compileSdk 37` until explicit technical migration with CI and target-device proof. Do not use a second native media player. Real full ad removal needs its own filter strategy beyond ETP tracking prevention; shield exceptional sites must not silently kill playing webpage audio.

## Production evidence inventory
| Asset/claim | State |
|---|---|
| Owner-approved nav and screen architecture | DECISION recorded |
| Creative direction | PROPOSAL, awaiting actual Art output |
| Original icon exported by Blue Dragon | NOT RUN |
| UI Forge checked Micrathene design | NOT RUN |
| Micrathene APK compilation (API36 target) | CI PASS at earlier commit; verify final build |
| Android9 emulator app launch | RUNNING / pending evidence |
| Real ads removed, real background web audio | NOT RUN |
| Galaxy S8 physical acceptance, Owner install | HOLD |
| Production signer/KeyGen/public release | OWNER HOLD |
