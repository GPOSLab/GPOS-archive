# GPOS Download Manager — Design RC1 / Transplant Spec

**Date:** 2026-10-04
**Production slice:** Mixed — design identity + UI specimen + integration-ready asset package
**App release status:** HOLD — real source/package/signing identity not yet reachable through a qualified current road.

## Marge Final Cut — DESIGN SLICE

**Direction:** Workbench Ticket

Keep:
- warm neutral canvas;
- deep navy structural hierarchy;
- signal orange only for transfer/progress/primary emphasis;
- one dominant action at each operating state;
- rounded work-card grouping instead of equal-weight button wall;
- explicit queue/status area;
- quiet readiness/footer state.

Functional sequence remains:
**PASTE → ANALYZE → SELECT → DOWNLOAD → MANAGE**

## Functional preservation map

Do not remove or reimplement behavior merely to fit the skin. Existing logic must remain authoritative.

- URL input → URL workstation strip
- Find / Analyze → orange ANALYZE CTA
- Browser session / Open Page → quiet secondary row
- All Useful / Photos / Video / Audio → filter chips
- detected-result area → dominant content card
- Preview / Stop Preview → contextual secondary controls/state
- Select Visible / Download Selected → selection + contextual primary download action
- Resume Queue → queue strip action
- Cancel Download → destructive secondary action
- Open File / Open Folder → contextual actions
- downloader / yt-dlp / adapter readiness → quiet system-ready footer

## Design tokens

- Canvas: `#F3EEE6`
- Surface: `#FCF9F4`
- Primary ink/navy: `#16243B`
- Secondary ink: `#2E3B51`
- Muted: `#7A8391`
- Border: `#D9D1C6`
- Signal orange: `#F46A2C`
- Signal dark: `#D95017`
- Good/ready: `#2FA66A`
- Soft surface: `#EAE2D7`
- Destructive: `#A93D2A`

## UI Forge proof

The actual Library-backed UI Forge M7.1 gate engine qualified the Prototype-03 manual interaction manifest:
- reference canvas: 360×800;
- regions: 17;
- enabled actions: 12;
- reference profile: GREEN / 0 problems;
- S20 FE logical 360×800: GREEN / 0 problems;
- compact 390×844: GREEN / 0 problems;
- large 412×915: GREEN / 0 problems.

This proves the manifest geometry/route/touch envelope under the M7.1 engine. It does **not** prove Android runtime rendering or source transplant.

## Icon RC

Candidate 01 was rejected as too stock/generic.
Candidate 02 is the current RC:
- orange transfer arrow;
- queue inlet rail;
- staggered queue tracks/dots;
- dedicated micro SVG for 32/24/16 behavior;
- Android adaptive foreground asset included.

Truth boundary: deterministic vector candidate under Blue-Dragon-style constraints; not claimed as live Blue Dragon v0.5 runtime export.

## Character QA

- **Kolobok:** geometry/touch-envelope interlock; forced dead-space and status-text repair before RC.
- **Jerry:** rejected generic Icon Candidate 01 and forced queue-specific semantics.
- **NDT Guy:** requires separate proof for design, source transplant, build, install, and runtime.
- **Michelin Guest / fresh-eye role:** RC reads as a transfer workstation rather than a generic Android button wall; no new visual family is requested before source integration.
- **Farnsworth:** design QA coverage is sufficient for transplant, but cannot cover code/function preservation until real source is reachable.
- **Spike:** `DESIGN_SLICE_PASS_FOR_TRANSPLANT`; `APP_RELEASE_HOLD_SOURCE_IDENTITY`.

## Team Karren reconciliation

Expected RC artifacts:
1. UI prototype HTML
2. UI preview PNG
3. UI Forge M7.1 report JSON
4. Icon candidate package ZIP
5. Icon contact sheet PNG
6. this transplant spec
7. SHA256SUMS

No APK is expected in this design RC. Absence of an APK is intentional and must not be misclassified as a missing artifact.

## Integration hard gates

Before editing/building the existing app, recover and verify:
- exact live source tree;
- application/package ID;
- versionCode/versionName lineage;
- build system/command;
- signing identity/certificate compatibility;
- current APK identity if available.

Do not guess any of those values. Do not build a differently signed replacement and call it an update.

## Next exact action

Reach the canonical GPOS Download Manager source through the current qualified non-RDC production road, then transplant this RC around the existing functional logic. After transplant: build → signature/hash proof → character QA → Team Karren → Farnsworth → Spike → Grandma Supervisor install/update handoff → Owner Android confirmation → runtime proof.
