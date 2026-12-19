# Pocket Reader — future touch interaction backlog
Date: 2026-11-24 (Toronto). Additive Owner request following TEST05 field HOLD. Planned features, not implemented or released. Existing TEST05 and earlier source/installation remain protected; no build authorized by this note.

## Owner-requested touch improvements
- Horizontal single-finger swipe to flip PDF pages: left for next, right for previous (proposed default for left-to-right documents).
- Two-finger pinch/spread to zoom out/in directly on the PDF, alongside existing zoom buttons.

## Proposed acceptance criteria (not yet tested)
- At fit-page/fit-width, an intentional horizontal swipe changes one page; ordinary vertical reading scroll does not trigger page changes.
- When zoomed beyond viewport width, horizontal dragging pans the page; avoid accidental page flips. Pinch takes precedence over swipe; zoom preserves page proportions and focuses near the fingers, within existing safe zoom limits.
- Existing arrows, page jump, Anchor, bookmarks, fit modes and reset remain available; validate portrait, landscape, large technical PDFs and Samsung pop-up view.
- Route to UI Forge/Jenny and Mayya for interaction design and field qualification; Jerry checks gesture ambiguity and discoverability.

## Handoff
Future release backlog only; candidate for TEST06 or a subsequent bounded touch-navigation slice after TEST05 print test and FIX01 polishing. Exact batch assignment remains Owner decision. No release-note claim that touch features already work. Owner HOLD unchanged.
