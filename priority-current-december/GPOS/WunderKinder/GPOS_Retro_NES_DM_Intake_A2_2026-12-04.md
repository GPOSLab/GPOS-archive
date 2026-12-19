# Retro Games Engineering Expedition — A2 DM NES intake
2026-12-04 Toronto | Companion to Molecular Roadmap v0.1, Owner A1 and experience addendum. Independent evidence-led collection: 14 candidate titles, including seven previously proposed in the roadmap. Not a sealed merged roster, game audit, implementation, award or new department. Preserve all 28 Owner entries, the photograph, cartridge recollections and uncertain variants. NES/Famicom cartridge scope; PAL/NTSC and mapper differences matter. Music and PlayStation PARKED.

## Evidence labels
D = creator testimony or official documentation; A = independent technical analysis; O = reported/observable game feature; H = hypothesis requiring inspection. Claims are limited to the evidence described, not the whole game. All GPOS gifts and trials are proposed, not implemented. No ROMs, game assets or source copied or executed.

## Evidence-led candidate pool
| ID | NES/Famicom title | Evidence and distinct molecular questions | Proposed GPOS fit |
|---|---|---|---|
| A2-01 | Elite (1991 PAL NES) | A: Moxon's source-level analysis describes dynamically constructed tile patterns, sparse allocation, reused patterns for straight lines, split dashboard/view, two buffer sets, incremental upload to hidden bitplane and atomic visibility switch. PAL timing dependency; do not assume NTSC hardware equivalence. [1] | Stable scene updates, compact geometry, bounded work, no partial-frame exposure; compare Weather Works and UI Forge. |
| A2-02 | Gimmick! (1992 Famicom; Scandinavian Mr. Gimmick separately) | D/O: Sakai interview and article identify unusual physical interactions and detailed tile-based artwork; exact tile algorithm remains open. Japanese cartridge audio expansion differs from Scandinavian release; audio parked. [2] | Small mechanical reactions, independent trajectories, tactile feedback, rich compact art. |
| A2-03 | Summer Carnival '92 Recca (1992 Famicom) | A: Yacht Club Games describes alternating-frame sprite display to exceed apparent sprite capacity. H: study scheduling, particle reuse, scrolling and prioritization separately. Flicker is a known trade-off, not a modern design goal. [3] | Budget optional work without disturbing critical objects; contrast with Contra and actual anti-flicker baseline. |
| A2-04 | Batman: Return of the Joker (1991 NES) | O: reviews describe parallax-like scenery, large characters and layered visual effects. Cartridge database lists Sunsoft mapper 69; exact effect algorithms not established. [4] | Giant animated backgrounds, selective foreground motion, industrial visual depth. |
| A2-05 | Kirby's Adventure (1993 NES) | D: creators describe simple recognizable form, copying abilities to accommodate different skill levels, and designer-first map illustrations adapted by mapper. A lead: HAL compression analysis; exact title-specific routines require further inspection. [5] | Preserve identity during state change; visual-first authoring and compact map representation; Human Nature Intelligence. |
| A2-06 | Little Samson (1992 NES) | O: distinct switchable characters with different movement and abilities. H: inspect shared state/animation machinery, transitions, memory and asset reuse. [6] | Interchangeable UI components with distinct behavior; clear state and context switching. |
| A2-07 | Metal Storm (1991 NES) | O: gravity reversal supports floor and ceiling movement. Reports of parallax-like backgrounds are research leads, not verified algorithms. [7] | One coherent coordinate/state transformation; stable identity and background motion. |
| A2-08 | Zanac (NES/Famicom version) | D: Hirono's retrospective discusses dynamic rank and hardware-driven constraints; distinguishes variants. H: recover actual rank inputs and update logic for NES. [8] | Transparent bounded workload adaptation based on measured conditions, not manipulative engagement or modern ML claims. |
| A2-09 | Cobra Triangle (1989 NES) | D: Rare artist describes isometric viewing angle reducing horizontal sprite width, giant composite objects, independent sea-monster humps and water ripple sprites suggesting submersion. [9] | Composition as resource optimization; modular motion and economical material/environment cues. |
| A2-10 | Super Mario Bros. (1985 NES/Famicom) | D: Nintendo developer interview search excerpt reports byte-by-byte level-data budgeting; full page inaccessible on this pass. A: Elite analysis contrasts fixed tile patterns in SMB. H: inspect object descriptions, repeated scenery and palette reuse. [1,10] | Compact scene instructions and reusable elements; compare against Owner's separate SMB3 entry. |
| A2-11 | Rad Racer (1987 NES; Highway Star in Japan) | O: pseudo-3D racing and anaglyph mode; A lead: NESdev community discusses scroll-based perspective, not primary verification. [11] | Moving depth without full 3D, perspective-correct miniature controls, compare Top Gun. |
| A2-12 | The 3-D Battles of WorldRunner (1987 NES) | O: forward-motion pseudo-3D and stereoscopic mode. H: examine ground patterns, depth and movement, avoid conflating Rad Racer or disk-system variants. [12] | Economical moving floor, approach cues and foreground stability. |
| A2-13 | Solstice (1990 NES) | O: isometric puzzle rooms; documentary with programmer Mike Webb located but not watched. H: inspect room descriptions, depth ordering, object stacking and collision. [13] | Compact room construction, spatial puzzle/technical diagrams. |
| A2-14 | Wrecking Crew (1985 NES) | D: Nintendo confirms level design mode. H: study compact editable scene descriptions, replay and distinction between editable state and persistence on original hardware. [14] | Lightweight authoring: one renderer, many editable user-built scenes; UI Forge and WünderKinder Tech. |

## First research cards (proposed, not new lesson numbers)
1. Elite — compare completed-frame commit against incremental visible updates; preserve fixed dashboard, measure static pixel equality, peak buffers, input latency and frame times. No assumed fix for parked Ralphie.
2. Cobra Triangle — construct one original modular fan/sea-themed mechanism; compare front/isometric projection and static/moving region costs, measure visual quality as well as resource budget.
3. Gimmick! — a single original bouncing object with predictable response; compare kinematics and inexpensive collision model, check repeated touch, pauses and boundaries.
4. Owner-selected Wild Gunman C, Chip 'n Dale 1/2, Top Gun landing remain high-interest parallel leads; final order after Stage B merge, no need to finish all research before practical work.

## Source register (retrieved 2026-12-04)
[1] Mark Moxon, annotated NES Elite analysis: https://elite.bbcelite.com/deep_dives/drawing_vector_graphics_using_nes_tiles.html ; https://elite.bbcelite.com/deep_dives/pattern_and_nametable_buffers.html . PAL restriction explicitly noted.
[2] Tomomi Sakai interview (2024): https://www.timeextension.com/features/gimmick-designer-tomomi-sakai-on-making-a-nintendo-masterpiece ; https://glitterberri.com/developer-interviews/making-mr-gimmick/ .
[3] Yacht Club Games, Breaking the NES: https://www.yachtclubgames.com/blog/breaking-the-nes/ .
[4] https://www.defunctgames.com/review/1128/batman-return-of-the-joker ; https://nescartdb.com/profile/view/1905/batman-return-of-the-joker .
[5] 1993 creator interview translation: https://shmuplations.com/kirbysadventure/ ; compression research lead https://romhack.github.io/doc/halCompression/ .
[6] https://www.destructoid.com/little-samson-on-nes-asks-how-much-youll-pay-for-a-gem/ .
[7] https://www.mobygames.com/game/18639/metal-storm/ ; secondary visual lead https://videogamesarerad.com/games/metal-storm/ .
[8] Takayuki Hirono 2015 interview translation: https://shmuplations.com/zanac/ .
[9] Rare developer interviews: https://www.gamesradar.com/nes-devs-discuss-the-process-of-creating-classic-retro-games-that-defined-a-generation/ .
[10] Nintendo Iwata Asks search excerpt: https://iwataasks.nintendo.com/interviews/wii/mario25th/4/2/ (full page open failed; recover exact transcript before deeper claims).
[11] https://en.wikipedia.org/wiki/Rad_Racer ; technical discussion https://forums.nesdev.org/viewtopic.php?p=254943 .
[12] https://openretro.org/nes/3-d-worldrunner .
[13] https://www.mobygames.com/game/7584/solstice-the-quest-for-the-staff-of-demnos/ ; documentary lead https://www.youtube.com/watch?v=BP7f6X8ks-4 (not watched).
[14] Nintendo official title page: https://www.nintendo.com/en-gb/Games/NES/Wrecking-Crew-754676.html .

## Marusya / Hermes return
A1 Owner intake and addendum preserved; A2 14 candidates prepared. A3 inheritance retained; seven roadmap seed candidates recur intentionally, seven additions. Stage B next: reconcile exact versions, group overlap without erasing provenance, retain prior GPOS donors (including Mega Man 2, Felix the Cat, DuckTales, Battletoads variants), and prioritize with Owner. No merged count yet because A1 includes multi-title and uncertain entries. Existing Retro Game Combo ingredient 31 unchanged at implementation level; 35 foundation preserved. GPOS/DM GREEN candidate collection; YELLOW verification and transfer; PURPLE protected source/product changes. No code or worker execution, no new Bone/XP, no live learning DB update. Save beside A1 in existing /GPOS/WunderKinder/. No new registry. Candidate learning: composition can itself optimize rendering cost; atomic presentation separates construction from visibility.
