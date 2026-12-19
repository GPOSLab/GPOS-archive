# GPOS Production Factory — Gecko v0.1 Candidate Receipt

**Product:** Material Workshop shell / Gecko renderer v0.1.0
**Build scope:** Owner-authorized v0.1 development and continuation only. Chameleon not built. CHA prohibited. Other products unchanged.
**Disposition:** 🟡 RESTRICTED FIELD-TEST CANDIDATE / 🟣 OFFICIAL RELEASE ON HOLD.

## P0 / Provenance / Least Privilege
- Current GPOS Production Cycle, Crew Runtime Lock, UI Forge M7.1 checkpoint, Blue Dragon/Icon Maker v0.5, UFA v0.1 and current Mission Control were recovered for this mission in the discussion and source-read stages.
- This candidate was isolated in a fresh Material Workshop folder; did not overwrite any GPOS producer, consumer application, source or LKG.
- No CHA, external AI, cloud, payments, installation, credential, privileged operation or remote device access.
- T20 optimistic locking **N/A** for isolated local candidate; mandatory if later uploading/editing shared current records.

## Production / Integration
- Jenny: DOM-independent JavaScript `gecko-engine.js`; separate browser shell and optional Node CLI; JSON recipe schema pinned to engine version.
- Marge: clean, intentionally modest dark utility UI. Gecko-generated brushed-graphite PNG decorates header/nav without becoming functional dependency.
- Mario: shell loads Gecko directly; UFA port and APK Builder integration **NOT authorized or claimed**. No real UI Forge runtime invoked. UI Forge-inspired compact-device layout, clipping and touch-area checks applied locally.
- Dobby: preserved source, recipe, outputs, screenshots and SHA-256 manifest; no-overwrite CLI.

## QA / Evidence
- Node base engine: **19/19 PASS** in `tests/gecko.test.js`.
- Extended factory security/resource/integration audit: **9/9 PASS** in `tests/factory_audit.js`.
- Chromium/Playwright REAL DOM/CSS/JS/Canvas embedded test: **30/30 PASS** in `tests/browser_embedded_test.py`.
- Independent browser-export vs Node raw pixel comparison: exact 256² RGBA hash match in `evidence/browser_cli_pixel_parity.json`.
- Visual sample contact sheet and actual desktop/mobile screenshots reviewed. Material output is recognisable as synthetic wood/brushed metal, not certified photographic realism. Real aesthetic acceptance is still needed.
- Actual Gecko-generated graphite skin is byte-identical when regenerated from its pinned recipe.
- NDT Guy/Jerry: invalid recipe, seed, output cap, no-overwrite, blank preview, false READY status and mobile hidden controls addressed/tested.
- Kolobok/UI policy: 360, 390, 412, 768 and 1440 wide embedded screens; no horizontal overflow; compact target controls >=48px; no JS page errors.
- Local container 1024² full image and PNG encoding benchmark: see `evidence/factory_audit.json`. This is not Grandpa/Windows performance proof.
- Homer TASTE THE BATCH: actual PNG and JSON exported and read from a browser context; actual pixel content tested across browser and CLI.

## Known release blockers / limits
1. THIS EXECUTION ENVIRONMENT blocks file://, data:// and loopback HTTP navigations in Chromium with `ERR_BLOCKED_BY_ADMINISTRATOR`. An about:blank document with the actual HTML, injected CSS and JS allowed interactive testing, but **does not prove direct disk launch on the Owner's Windows/Brave machine**.
2. Durable `localStorage` persistence for the real file-origin browser is not tested.
3. Native packaged Android/Windows application does not exist; browser workbench only.
4. No actual UI Forge M7.1 runtime integration (policies tested, not a shared runtime).
5. No actual Retro Grand Console or Watchtower application integration, or protected design change.
6. Natural wood and polished-metal realism remain preliminary visual approximations. Reference-product aesthetic approval remains outstanding.

## Independent release challenge
- Team Karren: anticipated source, outputs and evidence have manifest/paths; no hidden consumer modification.
- Farnsworth: 19+9+30 PASS do NOT prove actual Windows launch, real file-origin persistence or final visual quality; those are separate field gates.
- Spike: **🟡 RESTRICTED** to read-only Owner field testing; **🔴 NOT a release-qualified Windows application**; gate reopens with actual target-machine launch + functional and visual acceptance proof.

## Marusya / CURRENT handoff
- In this candidate package, the local v0.1 source and evidence are intact.
- No canonical shared GPOS CURRENT file was overwritten. Later durable registry update requires exact target/currentness and bounded write authority.
- Next: conduct the field test in `FIELD_TEST.md`; return real results; repair defects before an independent production-ready release decision.

## Bone mining candidates (not promoted)
- Self-material decoration is a valid secondary product-context test, but not foundational proof of the renderer itself.
- File-origin browser launch is a separate acceptance gate from in-browser Canvas JS proof.
- Browser/CLI pixel-parity plus checked-in recipe enables useful cross-runtime deterministic asset assurance.
