# GPOS Office — First Pancake learning checkpoint
2026-11-24 | additive working record in existing APK Builder v1-intake, not a new department or final design standard.

Owner direction: improve Pocket Reader while capturing good and bad transferable findings for future Table Reader (Excel, next) and possible e-book reader. Keep evidence, product-specific state and reusable candidates separate. Design discussion for Table Reader may run alongside PDF field QA; native Table Reader development remains separately gated.

## Evidence so far
Source: GPOS_Pocket_Reader_TEST05_FIX01_Modular_Receipt_2026-11-24.md; GPOS_Pocket_Reader_TEST05_FIX01_Field_Review_2026-11-24.md; Owner screenshots 12:40/12:42 Toronto and Owner feedback. Target S9 Android 10. Candidate ZIP SHA256 6393a1773450a5ee114f65801bd2d6513fa8b4fdaf7a88f9a3b8868bc4903bd3. Running interface observed; exact APK signing identity not yet verified. No further code/phone changes in this checkpoint.

## Transferable findings and qualification
- GREEN provisional visual: adaptive compact counter, optically balanced toolbar icons, consistent typography/spacing and maximum content space. Preserve original document appearance; Table Reader may use different colours/typefaces and workbook-specific navigation. Do not transplant PDF page counter semantics to worksheets.
- RED visual: FIX01 grouped menu presentation. Owner prefers square geometry; large rounded dialog, wasted vertical space and too few actions visible. Keep distinct action meanings, consolidate only actual duplicates, preserve usable 48dp targets. Test density/hierarchy/scroll on real phone before reuse. Menu appearance must not be inherited as accepted.
- YELLOW engineering: seven actual Java Office module candidates (Theme, Widgets, Menu, FileAccess, Recents, PrintGateway, Metrics); local tests passed, native functional checks and second-consumer qualification pending. PDF rendering, bookmark/anchor semantics and PDF print producer stay product-specific. Shared print gateway is not proof of Excel printing.
- ORANGE gesture seam: recovered source has pan but no explicit pinch scaling; field observation above 100% needs verification via percentage readout. Do not invent implementation or transfer a presumed working gesture.
- YELLOW production: separate text viewer/clipboard recipe delivery was Owner-observed; short command/file delivery reduces transcript pollution, not necessarily model processing or clipboard limits. Keep source and recipes outside chat where practical.

## Next focused FIX01 field checks (results not yet received)
1. Open second PDF; Previous and Recents. 2. Jump counter to 555 (use 677-page handbook), arrows. 3. +/- and pinch below/above 100%, note numeric before/after. 4. Thumbnails, bookmarks, Anchor return/hold clear. 5. Fit page/width and fullscreen exit. 6. Close/reopen same installation, verify document and reading position. 7. Print preview, cancel. Verify About version 0.5-test05-fix01 if practical; rotation and physical output remain final regression checks. Search disabled by design. Record failures individually; no unexecuted test credited.

Next: collect Owner results; repair menu independently under existing approved scope, then native retest. Feed only qualified shared components into next product; maintain a short cumulative learning record with evidence and acceptance status. No Bone/XP award, no production release.
