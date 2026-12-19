# GPOS — UI Forge M8–M10 modernization / ecosystem-wide upgrade brief

**Date:** 2026-10-31 (America/Toronto)  
**Owner mission:** "Let's continue and let's upgrade UI Forge. Let's see what there could be."  
**Status:** 🟢 SOURCE RECOVERED + M7.1 BENCH REPRODUCED; 🟡 ADDITIVE UPGRADE SPECIFICATION PREPARED; 🟠 M7.2.2 LINEAGE UNRESOLVED; 🟣 NO M8 CODE, PACKAGED APP, INSTALL OR RELEASE.  
**Authority:** Owner → existing GPOS Production Department → existing UI Forge machinery. This record is an additive planning/evidence packet in the existing UI Forge home, not an alternative governing CURRENT or new department.

## 1. Owner meaning / requirements

- UI Forge is shared **GPOS-wide infrastructure**, not an engine created for KeyGen or any single application. Each consumer is an example, never the upgrade's scope owner.
- GPOS tooling is reciprocal: **what existing GPOS capabilities can help this upgrade? what can this upgrade contribute to existing and future tools, applications and chat presentation?** Benefits must be real, modular and qualified, not forced or merely named.
- UI Forge should improve layouts **inside supported ChatGPT conversation formatting** and also across **Android, Windows, web, dashboards, internal tools, future applications**. Each renderer has distinct limits; ChatGPT owns its own app shell and native renderer.
- Improve professional quality, information hierarchy, ergonomic density, efficiency, consistency, delightful usability and accessible touch. Do not equate decorative artwork, expensive materials or extra cards with quality.
- Preserve the one Factory, Production Cycle, Marge/Jenny authority, original UI Forge/Blue Dragon/Material Factory/Gecko/Chameleon, UFO/Mario, Fairies and character QA. No new Forge, department, authority, permanent background agent or competing factory.
- Preserve previous proven code/files, signing identity, protected app originals, known-good installations and prior receipts; do not silently downgrade M7.2.2 or inflate an APK name into complete runtime proof.

## 2. Source recovery and fresh read-only evidence

**Proven baseline:** `/GPOS/Projects/UI Forge/M7.1/` (original raw Library files), checkpoint `/GPOS/00_CURRENT/UI_FORGE_M7_1_CHECKPOINT_2026-10-03.md`, preceding crew routing preflight `/GPOS/Projects/UI Forge/UI_FORGE_CREW_ROUTING_PREFLIGHT_2026-10-31.md`.

Fresh local M7.1 SHA-256 checks match exact `SHA256SUMS.txt`:

| File | SHA-256 |
| --- | --- |
| `m7_gate_engine.js` | `19a225f999d2fd3d42bc99ee24dcd06d7a8e4c3f6b735d9d09b350bccc9c4986` |
| `m7_cli.js` | `027daa523c81d5239d7611825e2577702974b729190e456987e0916d81334f52` |
| `m7_profiles.json` | `6d52bad7d500024fa6f530dd9c48fe47629a2b52cbf6d28df614b62537ed460c` |

**Real original code re-executed (Node v22.16.0, disposable local output, unmodified original source):**

- Reference fixture `Reminder_M5_manual_regions_pass01.json`: **62 regions, 47 enabled routes (35 day + 12 non-day)**.
- Reproduced original report: **GREEN on 941×1672, 360×800, 390×844, 412×915**, zero problems on all four; newly produced complete JSON equals saved historical `Reminder_M7_validation_report.json` after removing only `generated_utc`.
- Adversarial fixture **duplicate region name → RED, exit 70, DUPLICATE_REGION_NAME**.
- Adversarial fixture **frozen source marked modified → RED, exit 70, FROZEN_SOURCE_MODIFIED**.
- These are **source/bench tests only**, not pixel-diff, on-Grandma touch, Android native runtime, cross-chat autopilot, phone UI aesthetics or live app/backend evidence.

**Unresolved version seam:** Existing UFO v0.2 current record references actual physical bytes of `GPOS-UI-Forge-M7.2.2-debug.apk`, SHA-256 `a1cadaa7c341b03377747390fef801f439f65418b2d5c9e68f0e07e60b2fd050`, and prior runtime/shell qualification. The complete source, patch lineage and comparative capabilities relative to M7.1 were not recovered from checked Library/Dropbox filenames or GitHub default-branch code search. Its APK evidence is respected; M7.1 remains **verified engine baseline**, not declared highest extant package. **No original was replaced or promoted.**

## 3. Actual gap from original M7.1 source

M7.1 code normalizes semantic regions (`STATIC_ART`, `CLICKABLE`, `DYNAMIC_CONTENT`, `DYNAMIC_CONTAINER`, `OVERLAY`, `PROTECTED`, `DECORATIVE`, `UNKNOWN`) and validates geometry, safe-area fitting, route completeness, hitboxes/overlaps, frozen-source integrity and dynamic layer policy. It returns deterministic structured audit reports.

M7.1 **does not currently expose a proven typed information/content schema, design-token processing, hierarchy/typography analysis, ergonomic density evaluation, automated choice of cards vs prose vs comparison, state-specific component vocabulary, semantic accessibility validation, or a reusable multi-renderer component export contract.** These are proposed additions, not criticisms of the geometry engine's documented purpose.

## 4. Candidate capabilities (one engine, multiple consumers)

| Priority | Candidate capability | GPOS-wide value | Caution / proof |
| --- | --- | --- | --- |
| **P0 / M8** | **Typed information contract** | Reusable `metric`, `status`, `comparison`, `procedure`, `narrative`, `timeline`, `progress`, `action` blocks; preserve value, unit, provenance, freshness and explicit UNKNOWN/HOLD | No invented values; schema compatibility and negative cases |
| **P0 / M8** | **Layout-choice planner** | Explains why a card/table/chart/text is appropriate, chooses compact layout for narrow devices, gives author/Owner override | Transparent heuristics first; don't pretend AI inferred unprovided facts |
| **P0 / M8** | **Ergonomic / hierarchy QA** | Checks unnecessary panel bulk, spacing scale, main-action prominence, related-field grouping, legibility, scroll/overflow and focus flow | Need actual rendered measurement and human/phone test, not aesthetic score invented by model |
| **P0 / M8** | **Design-token/skin contract** | Shared typography, spacing, semantic colors, surfaces, radii, type ramp and dark/light variants | Align with DTCG 2025.10; Gecko/Chameleon own material synthesis, Blue Dragon owns precision icons |
| **P1 / M9** | **Adaptive component library** | Status with provenance, metric cluster, comparison, progress, decision, procedure, compact list, error/empty/loading states | Native ChatGPT can render only supported components; adapters differ |
| **P1 / M9** | **Accessibility / locale audit** | Contrast, labels, state not color alone, focus, target size, enlarged text, long words and localization | Android touch typically ≥48dp; web WCAG 2.2 AA target ≥24 CSS px with exceptions; separate contexts |
| **P1 / M9** | **Honest evidence/status semantics** | 🟢 proven, 🟡 caution, 🟠 degraded, 🔴 blocked, 🟣 Owner HOLD; provenance and date distinguish actual from planned | A pretty badge must not fake approval or measured results |
| **P1 / M9** | **Deterministic change/preview diff** | Compare old/new measured hierarchy and geometry, identify illegal drift in frozen originals | TOOL004/ST-DES-001 already protect sources; extend instead of duplicating |
| **P2 / M10** | **Adapter/export interfaces** | Same information contract can inform ChatGPT-authorable structures, browser DOM/CSS, native Android view models, Windows interfaces | No claim of directly controlling ChatGPT app chrome; implementation per target required |
| **P2 / M10** | **Performance and device budgets** | Grandma S8 small-screen responsiveness, low CPU/RAM/startup, no unintended horizontal scroll | Browser/emulator/real phone are separately receipted evidence layers |
| **P2 / M10** | **Reusable producer/consumer receipts** | Named components with source version, hash, contract, compatibility, real consumer test; handoff through established UFO/Mario and Source/Evidence Fairy | No new registry/approval bureaucracy; reuse existing artifact ledger/Marusya homes |

### Suggested first minimum M8 slice (NOT IMPLEMENTED)

**Three interoperable information components**, chosen because they apply almost everywhere: 
1. `metric_card`: typed value+unit+label+provenance; compact one/two/three-card presentation or plain-text fallback.
2. `evidence_status`: verdict, reason, evidence class (`observed`, `bench`, `reported`, `candidate`), updated date, permitted state; unknown is not coerced to GREEN.
3. `responsive_comparison`: 2–4 meaningful rows; two-column desktop presentation, stacked narrow-screen presentation; no sideways scroll.

**Support contracts:** one DTCG-compatible minimal token group for spacing/typography/surface semantics, one explainable layout-choice manifest, platform-specific renderer adapters supplied separately, and an additive output that can be checked by existing M7.1 geometry engine when applicable.

**Anti-bloat rule:** The tool may select normal prose. The number of cards must not increase just because components exist. The first task is correct organization, then appearance.

## 5. Concrete acceptance matrix for first candidate

1. **Protected originals:** original M7.1 checksum matches; no overwrite of M7.2.2 APK, active consumers, frozen designs or signer artifacts. Negative mutation case RED.
2. **Typed semantics:** valid `value/unit/source/state` accepted; missing provenance and invalid units/types flagged; no synthetic numeric stats or false GREEN; UNKNOWN/HOLD explicit.
3. **Layout-choice behaviour:** procedures choose short steps; 1–4 comparable measures choose metrics; comparative data choose stacked rows for 360px; nuanced prose stays prose. Layout rationale recorded, override permitted.
4. **Responsiveness:** 360/390/412 CSS px browser fixtures and actual S8 Android 9 device acceptance **separately**; no horizontal overflow; long labels and enlarged text tested.
5. **Ergonomics:** tappable Android controls no smaller than ~48dp active area; support labels, focus order, visible error/disabled/loading states; avoid giant decorative gaps while preserving necessary whitespace.
6. **Role-method QA:** Marge hierarchy, Jenny exact schema/API, Kolobok measured geometry, Jerry actual usability friction, Drifter/Scammer drift+odd states, Donkey negative and regression tests, Farnsworth independent challenge only when finality material.
7. **Consumer portability:** one reusable component proven on at least two materially different legitimate GPOS consumers or two separately qualified presentation targets **before** any universal compatibility claim; each has exact success/failure receipt.
8. **Performance:** on S8 record startup and interactions, avoid jank; evidence not synthetic thresholds. Original M7.1 benchmark unchanged by extension.
9. **No fake integration:** ChatGPT-native messages remain controlled by ChatGPT. A JSON-to-chat authoring recommendation does not mean UI Forge is connected to or replacing ChatGPT rendering. An APK build does not prove a working native device interface.

## 6. One existing Factory / specialists / Fairies

**Production slice: UI Forge modernization; small research/source slice now, build later.**

- **Marge**: overall cross-GPOS design hierarchy and final creative cut.
- **Jenny**: typed contract, versioned adapter boundaries, exact scoped producer brief; do not make artwork generator responsible for deterministic geometry.
- **UI Forge**: shared source geometry and proposed information/ergonomics qualification.
- **Jerry**: accessibility, narrow-screen density, terminology drift, inappropriate presentation and repeated Owner burden.
- **Kolobok**: actual dimensions, tap targets, alignment and source-frozen drift checks when rendered artifacts exist.
- **Dobby/Gertruda/Ray**: immutable source recovery, provenance hashes, salvage and reuse candidates.
- **Material Factory Gecko/Chameleon + Blue Dragon**: contribute their own proven token/material/icon outputs only when actually needed; no duplicate producer.
- **Mario/UFO, Source/Evidence Fairy**: port/provenance adapters when real cross-producer handoff requires them, not just narrated participation.
- **Donkey/NDT/Scammer/Farnsworth**: proportional tests, negative cases, independent evidence checks.
- **Marusya**: retain exact current versus proposal, separated version lines, source identity, next gates.
- **Bone Smuggler/Dobby/Gertruda**: capture candidate reusable components before dedupe/appraisal; never award fictitious Bone/XP.

## 7. Cross-consumer exchange (existing and future)

**Inputs to UI Forge:** existing M7 geometry engine; Designer/Production route; real consumer feedback; Blue Dragon icon family contract; Material Factory finish recipes where relevant; TOOL004, ST-DES-001, NDT/Donkey methods; verified Source/Evidence transport.

**Outputs from UI Forge:** typed information and layout guidance for chat authoring; platform-specific component specifications; semantic QA reports for apps/dashboards; reusable visual design tokens; accessibility/ergonomic audits; qualification receipts and reusable tested samples.

For every future UI Forge feature: `WHO NEEDS IT → WHAT EXISTING TOOL CAN SUPPLY IT → WHAT CONCRETE NEW OUTPUT DOES IT PRODUCE → WHO ELSE CAN REUSE IT → WHAT TEST PROVES THAT SECOND CONSUMER → WHICH RECORD HOLDS THE EVIDENCE`. This is the existing GPOS reciprocal reuse method, not a new gate.

## 8. Existing standards reviewed (external inputs, not GPOS proof)

- DTCG 2025.10 stable design token format, published October 28, 2025: https://www.w3.org/community/design-tokens/ ; https://www.designtokens.org/faq/ . It is a community-group stable format, not a W3C Recommendation on the Standards Track.
- Android developer guidance: minimum target region ~48dp: https://developer.android.com/guide/topics/ui/accessibility/views/apps-views .
- W3C WCAG 2.2: target size minimum AA 24×24 CSS pixels with exceptions, separate from Android dp recommendations: https://www.w3.org/TR/WCAG22/ .

## 9. Current state and next exact handoff

**Completed this turn:** source search in current GPOS Library, bounded Dropbox names, GitHub default branch; original M7.1 raw source recovered and SHA-verified; original Node gate run against Reminder, four GREEN profiles, report deterministic match, two synthetic negative controls RED; external design system/accessibility source review; additive upgrade concept and acceptance criteria.

**NOT completed:** full M7.2.2 APK/source lineage reconciliation; M8 implementation and independent compilation; a renderer bridge; real Android hardware test; adoption of design tokens in live Material Factory/Blue Dragon; cross-chat automatic integration; approval for production release.

**Exact next action:** Locate/recover the original `GPOS-UI-Forge-M7.2.2-debug.apk` and its build/source record via an authorized source/Grandma route, compare with M7.1 engine files and package claims. Then launch a **separate/additive M8 isolated proof** on protected copies, using the three selected component contracts and baseline/negative tests above; keep source and APK LKG intact and do not promote a new version merely for having a proposal.

**GPOS opinion:** 🟢 M7.1 exact baseline and geometry proof; 🟡 M8/M9/M10 capability candidates high-value across GPOS; 🟠 M7.2.2 lineage and automatic chat renderer integration unresolved; 🟣 release/installation/production promotion Owner gate.

**DM independent opinion:** Agree. First upgrade should emphasize information structure and ergonomics with transparent rules rather than image generation, ornamental cards or a new app-specific design program. Use old code as a stable organ until proven successor earns qualification; the most valuable future deliverable is a reusable multi-consumer information contract.

**CREW FIRED in this turn:** Gertruda/Dobby source and fingerprint verification (actual SHA/manifest); Jenny source contract/API gap analysis; Jerry cross-app scope and anti-card-overuse check; Marge prioritization of meaningful hierarchy; Donkey test method through true original Node CLI and two actual negative controls (no independent Donkey-agent execution); Marusya additive evidence and handoff. Kolobok full visual/phone acceptance, Mario/UFO new integration, Fairies native execution, Spike final release = NOT FIRED.

**🦴 BONE WATCH / MINING FINDINGS:** Candidate 'geometry GREEN ≠ information presentation/ergonomic GREEN' overlaps existing Designer Department / Kolobok/Jerry rules; candidate 'shared typed presentation contract improves chat+app reuse' overlaps existing modularity/UFO principles. Preserve for dedupe; **no Bone or XP awarded**.
