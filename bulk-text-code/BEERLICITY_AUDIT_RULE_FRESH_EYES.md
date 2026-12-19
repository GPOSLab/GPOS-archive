# Beerlicity Fresh-Eyes Audit Rule

Standing rule requested by Ilya on 2026-09-05.

## Core principle
Every new Beerlicity audit must search for NEW defects first. Do not merely repeat previously known findings, and do not redesign or redo areas that already passed unless a regression or new evidence shows a real problem.

## Every audit must hunt for
- new bugs and broken interactions
- new visual inconsistencies
- new misalignment, clipping, overlap, border collisions, spacing defects and sizing problems
- duplicate banners, labels, controls, navigation, messages or decorative elements that create confusion
- spelling, grammar, capitalization, terminology and wording inconsistencies
- dynamic/reflow failures, zoom problems, long-text issues and orientation-change problems
- discoverability failures, especially registration, sign-in, My Corner/profile, support and primary actions
- accessibility/touch-target/focus/readability defects
- regressions introduced by the latest fix

## Device and browser matrix
Run a separate 13x13 plus Dirty Thirteen pass for each meaningful layout/device family, using representative viewport and browser-engine coverage rather than assuming one responsive check covers all devices.

Minimum families:
1. Desktop: 1025 breakpoint, laptop, 1280, 1440, 1920+, zoom/reflow.
2. Android phones: compact, standard, large, wide/foldable; Samsung Galaxy-class, Google Pixel-class, Xiaomi-class viewport patterns.
3. iPhone: SE/compact, standard, Pro/large, Pro Max; portrait and landscape; Safari/WebKit safe areas/notches.
4. Android landscape: short and tall landscape, Chrome/Chromium behavior.
5. Tablets: 600-1024 portrait and landscape; compact and large Android tablets.
6. iPad: Mini, Air, Pro-class portrait and landscape, including >1024 coarse-pointer layouts.
7. Browser engines where relevant: Chromium (Chrome/Edge/Samsung Internet and Chromium-based Xiaomi browsers), Safari/WebKit, Firefox.

## Audit depth
- 13x13 = 169 checks per audited device/layout family.
- Dirty Thirteen = separate adversarial patron-jury pass after the 13x13.
- Important/freeze/release checks should also include regression comparison against the immediately previous approved build.

## Angry Jury rule
The build does not pass merely because it functions. A normal patron should be able to understand and use it without instruction. The jury specifically rejects hidden registration/profile access, microscopic text or targets, accidental duplicates, overlapping borders, inconsistent room boundaries, device-specific clipping, and fixes that create a new problem elsewhere.

## No-redesign rule
Audit corrections are surgical. Preserve Beerlicity's locked old-British-pub identity and working functionality. Do not redesign passing areas just to make them different.

## Fresh finding rule
Maintain a mental/findings ledger during each audit:
- KNOWN/FIXED: do not count as a new discovery unless it regressed.
- NEW: discovered in the current audit.
- REGRESSION: previously passing behavior broken by a later change.
- UNVERIFIED: requires a real rendered/device/browser check before claiming PASS.

Every final audit report must clearly distinguish these categories.
