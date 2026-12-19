# GPOS — Engineering Craftsmanship Rulebook
## Old-school ingenuity. Modern instruments. Delicious graphics. Economical machinery.

**Edition:** v0.1 DRAFT · 27 November 2026 (Toronto)  
**Home:** Existing Production Department; companion to existing Production Cycle and 7%GR.  
**Authority:** Owner discussion captured; proposed production defaults for Owner review, not an approved amendment, new department, release gate, command or permanent perk.  
**Scope:** All existing and future GPOS software, proportionate to the work. No application build, installation, experiment, protected-source change, or live automation authorized by this document.

## 1. In My English — why we are doing this

We have learned to build applications. Now we want to learn to build them exceptionally well. The Owner remembers rich, carefully polished NES, Sega Genesis and 1990s arcade games, and the smooth minimize/restore experience of Half-Life 2 and Fallout games on modest computers. Those experiences are artistic and user-experience references, not measured benchmarks or proof of particular historical algorithms. The Owner wants us to examine the software almost at the molecular level: every component, resource, relationship and graphical ingredient; use both conventional and unconventional thinking; and apply genuinely useful knowledge from our existing machinery.

We should respect the hardware a customer already owns. Grandma and Grandpa are reference machines, not excuses to increase requirements. Make the most of their capabilities without sacrificing correctness, security, accessibility, maintainability or delightful appearance. Powerful hardware remains welcome when the product genuinely needs it. Do not presume every modern developer is wasteful or that all large games are poorly engineered. The goal is to challenge unjustified consumption, not reject progress.

## 2. Thirteen proposed rules

The labels below use the existing 7GR-AM-001 vocabulary: INVARIANT (must), STANDARD (normally should; justified deviation), TARGET (aim). These are proposed classifications for this companion; existing binding safeguards are retained, not newly granted. Rule authority is separate from traffic-light disposition and A/B/C/D evidence strength. No evidence means no proven GREEN.

### 01 — Hardware first [STANDARD]
Define actual target devices and workload before selecting architecture. Respect RAM, storage, CPU/GPU, battery, OS/API support, display size and input constraints. Record device/OS/engine version rather than assuming remembered specs are current. Do not transfer avoidable engineering cost to the customer through unnecessary upgrade requirements. A genuinely necessary higher minimum may be justified with evidence and Owner acceptance.

### 02 — Artificial scarcity [STANDARD]
Set realistic, soft budgets for installed and download size, steady and peak RAM, latency, frame time, energy, storage/cache growth, screen space and dependency/code complexity. Unknown baseline is UNKNOWN, not a fabricated number. A budget overrun triggers investigation and a justified trade-off, not automatic rejection. Safety and accessibility are not bargaining chips. Limits should stimulate creativity, not become quotas.

### 03 — Molecular engineering [STANDARD]
For each material component identify its purpose, dependencies, inputs/outputs, owner, initialization, allocation, lifetime, release, recovery and resource cost. Inspect seams as well as parts: duplicate buffers, conversions, copies, callbacks, repeated work, retained references, queues and overlapping caches. Start with big consumers; use proportionate detail rather than auditing every byte on every job. Source inspection before redesign; protect last-known-good.

### 04 — Resource intelligence [STANDARD]
RAM is useful; waste is the enemy. Keep valuable hot resources when that improves the whole experience; bound caches and queues; defer optional initialization; share only safely immutable data; release what is no longer needed. Prefer event-driven work over unnecessary polling, with required deadlines and service continuity protected. Measure CPU/GPU, I/O, latency and battery trade-offs, not just RAM. Never evict unsaved work or unknown state merely to improve a number.

### 05 — Production-time complexity, runtime simplicity [STANDARD]
Prepare static materials, size-specific assets, lookup tables and reusable layers during production where beneficial. Use native/platform capabilities when suitable; do not bundle entire engines, models, diagnostics or dependencies merely because they helped create the product. Separate compressed storage, decoded image bytes, rendering buffers and actual resident memory. Avoid excessive precomputation that increases storage or hurts dynamic correctness. Compare real alternatives.

### 06 — Delicious graphics and perceptual economy [TARGET]
Aim for rich colour, convincing materials, expressive silhouettes, lighting, depth, restrained animation and visual personality per unit of computational cost. Study Contraptions, Toy Story, NES/Genesis TMNT, Bare Knuckle/Streets of Rage and 1990s arcade beat 'em ups for craft, not copying their assets or appearance. Use size-specific detail, selective layers, reusable sprites/geometry, palette choices, texture tiling, clipping and redraw where appropriate. No blanket graphics reduction or assumed rendering speedup. Preserve approved product identity and legibility; Marge/Art Line evaluate real outputs. Third-party content and rendering engines are distinct from our own controllable graphics.

### 07 — Micro-polish and limited screen space [TARGET]
Small elements deserve the same thoughtful design as major ones: icons, edges, highlights, feedback, small transitions, empty and error states. Every screen element should earn its place, with hierarchy and sufficient touch targets; compact is not cramped. Keep visually expressive details that help, remove clutter, respect accessibility and reduced-motion settings. Evaluate at actual display size and orientation, including Grandma.

### 08 — Perceived performance and continuity [TARGET]
Fast launch, immediate useful feedback, smooth scroll/interaction, stable frame pacing, responsive tab/page switches, minimize/restore, foreground/background transitions and graceful recovery are part of quality. Test cold and warm paths, long sessions, interruptions, memory pressure and low-resource behavior. Protect unsaved data, playback and critical tasks; optional effects may degrade first. No fake progress indicators or masking broken behavior. Low RAM with constant reloads may be worse than a bounded useful cache.

### 09 — Two ways of thinking [STANDARD]
Use conventional engineering (proven patterns, algorithms, measurements, known contracts) and the existing Mixing Cauldron's unconventional questions (What if? reverse assumptions, recombine existing ingredients, move work across stages, borrow ideas from other domains). Do not assume all programmers think alike, or that unusual solutions are better. Think freely; verify logically. Compare the simplest sound conventional solution, a justified alternative and KEEP/no-change when relevant. Isolate experiments, accept failed hypotheses, preserve evidence and avoid gratuitous novelty.

### 10 — Basket: economical decisions [STANDARD]
Reuse Diagnostic Basket's applicable method: identify candidate causes/choices, choose the smallest sufficiently discriminating probes, stop when evidence is enough, preserve UNKNOWN and mixed-fault HOLD. Prioritize expected user impact and cost, including cost of measurement and decision machinery. Do not skip mandatory checks. Prefer using Basket in factory-side decisions; transfer only a small qualified function into an app if it genuinely earns its cost. Prior controlled modeled savings are not RAM or device-speed measurements.

### 11 — POIROT: safety and verification [INVARIANT for existing safety boundaries; proposed method routing STANDARD]
Use existing POIROT abilities as relevant: Preflight, Execution, Memory, Investigation, Verification. Confirm authorized scope, actual preconditions, intended action, protected state, recovery/rollback and independently observable postcondition. Unknown safety = HOLD affected action, not guess. Check correctness, security, privacy, accessibility and regression under resource pressure. Do not reduce safety to save RAM. POIROT supports, never replaces Tom, Mayya, Donkey, Farnsworth, Spike or Owner authority. No mandatory resident POIROT engine; no qualification beyond actual donor and target receipts.

### 12 — Weigh, compare, prove [STANDARD; existing evidence and release boundaries INVARIANT]
Record baseline → hypothesis → smallest isolated change → equivalent workload → measurement → parity/negative tests → rollback/KEEP/AMEND/RETIRE. Use real target devices when claiming real target performance. Measure attributable process and renderer PSS (where available), native/Java/graphics memory where distinguishable, peak/steady state, startup/restore latency, frame pacing, CPU/energy proxies and installed size separately. Avoid double counting shared memory; mark unavailable metrics. Repeat enough to distinguish noise; report variability and regressions. Keep APK size distinct from RAM. Preserve mandatory tests and approval gates; never turn a host test, operation count, estimate, simulated result or attractive screenshot into a native performance PASS.

### 13 — 7%GR: stop when value stops [STANDARD; existing gates INVARIANT]
7% is not a numerical saving mandate. Zero change may be the right answer. Improve the most important bottlenecks, converge precision only as evidence warrants, and apply LAST CALL/PUMPKIN against diminishing returns or repetitive work. Keep the original working solution when better evidence is absent. Do not force every donor into every project. Return genuinely reusable findings to existing learning/production homes; distinguish found, candidate, tested, approved, implemented and target-tested. No invented Bone, XP, deployment or permanent promotion.

## 3. Existing production route — no new factory

| Existing stage / capability | Proposed application |
|---|---|
| P0 / Owner intent / Mission Control | Recover CURRENT source, reference hardware, budgets, permission and frozen originals; select smallest relevant slice. |
| Marge / Jenny | Define the desired human experience and graphical richness; translate it into concrete resource and lifecycle constraints. |
| Mixing Cauldron / applicable inventive methods | Challenge expensive assumptions; compare conventional and unusual hypotheses. |
| Basket / Mario / Luigi / Kolobok | Prioritize real bottlenecks, trace dependencies and measure the meaningful seams. |
| Art Line / UI Forge / Blue Dragon / CHA / WünderKinder / Gecko / Chameleon / Art Pipe | Reuse qualified tools, prepare efficient assets, preserve style and assess actual sizes. No substitute machinery or invented executions. |
| PASS01–06, Artificial Economy, Energy Gel and other existing lessons | Inspect actual donor and target contracts; apply only evidence-backed eligible mechanisms. Do not conflate precomputation, cache residency, hash reuse and live state. |
| POIROT / Tom / Mayya / Donkey Laboratory | Preflight, negative cases, functional parity, recovery and security; retain tester-first work and existing independent checks. |
| Existing Bakery / TOOL002 / Release Pack | When separately authorized, use existing build/sign/install/release route; distinguish source, build, APK, install, device and function evidence. |
| Team Karren / Farnsworth / Spike / Owner | Reconcile receipts and costs, check adequacy of assurance, respect existing release and human gates. |
| Jerry / Marusya / Dobby / Gertruda / Bone Smuggler | Catch friction, preserve provenance and currentness, capture candidates and avoid invented rewards. |

This is a routing companion, not a new mandatory checklist added to every tiny task. No claim of an installed or automatic dispatcher. No additional resident engine is required by the rulebook.

## 4. Reference library of inspirations

| Reference | What we want to learn | Evidence boundary |
|---|---|---|
| Even More Contraptions | Micro-detail, material character, articulated mechanisms, small lively animations | Owner artistic observation; exact internal methods require research. |
| Toy Story (Genesis) | Pre-rendered visual richness, depth and graphical ingenuity under limits | Existing expedition distinguishes confirmed pre-rendered art from unverified exact methods. |
| Sonic 3D Blast | Bounded streaming, decompression and reuse as research leads | Do not misattribute those techniques to Toy Story; target-specific tests required. |
| NES / Genesis TMNT, Kirby, Comix Zone | Palette discipline, expressive sprites, reuse, depth, environmental personality | Inspirations, not copied assets or measured internal costs. |
| Bare Knuckle / Streets of Rage; 1990s arcade beat 'em ups (Cadillacs and Dinosaurs, Alien vs. Predator, Shadow over Mystara) | Colour, surfaces, atmosphere, meaningful tiny details, visual feedback | Arcade machines had specialized hardware; no blanket equivalence to NES or modern phones. |
| Half-Life 2; Fallout: New Vegas and possibly Fallout 4 | Smooth minimize/restore and satisfying perceived responsiveness on the Owner's remembered modest systems | Owner experience, not verified graphics settings, hardware identity or performance benchmark. |
| Mixing Cauldron / four Abominations | Cross-domain combination and disciplined unusual hypotheses | Existing bounded lab evidence; native recipient integration not assumed. |

No obligation to make modern UI resemble pixel art. Learn the artistic and engineering principles, create original assets and retain product identity.

## 5. One-page work-card insert (proposal, use proportionately)

- Product / exact CURRENT source / protected original: ___
- Reference device / OS / engine / workload: ___
- Required user experience and frozen requirements: ___
- Budget / baseline / measurement units (unknown if not measured): ___
- Biggest suspected cost and Basket's discriminating probe: ___
- Conventional option / unconventional option / KEEP: ___
- Eligible existing donor(s), exact qualification and boundary: ___
- POIROT preflight, protected state, recovery and mandatory checks: ___
- Authorized isolated change and before/after evidence: ___
- Parity, negative cases, real-device limits and trade-offs: ___
- Verdict / justification / next action / original work-card return: ___
- Marusya provenance and Bone Watch candidate (or Nothing learned.): ___

### Example measurement ledger (blank, not test results)
| Component | Cost category / unit | Baseline | Candidate | Protected behavior | Decision |
|---|---|---|---|---|---|
| Browser shell and attributable renderer processes | PSS MiB; peak/steady | UNKNOWN | NOT RUN | Navigation/restore | HOLD measurement |
| Additional tabs / cache | PSS delta; restore latency | UNKNOWN | NOT RUN | Unsaved forms/media | HOLD measurement |
| Artwork | Installed bytes; decoded bytes; frame time | UNKNOWN | NOT RUN | Approved visual identity | HOLD measurement |
| Background tasks / media | CPU, energy proxy, service continuity | UNKNOWN | NOT RUN | Required playback | HOLD measurement |
| Diagnostic policy itself | Allocations, execution time, footprint | UNKNOWN | NOT RUN | Mandatory safety | HOLD measurement |

Micrathene is a proposed first field specimen, not permission to act. Preserve S02/LKG and exact C02/ART01 candidates. Actual installed browser identity and native performance baseline remain unverified in this discussion. Current Owner direction: discussion only, no build or optimization run.

## 6. Custody, authority and later adoption

Sources: Owner discussion, 27 Nov 2026, GPOS Mission Control (primary source for preferences); `7GR_AM_001_PRECISION_AND_RULE_AUTHORITY_AMENDMENT.md` (9 Sep; active amendment in inspected record; check latest Core at future promotion); `GPOS_Chessboard_Sanity_Part_1_Current_Source_2026-10-31.md` (existing Production Cycle, specialist and evidence boundaries); `GPOS_Retro_Games_Engineering_Expedition_Toy_Story_2026-11-26.md`; `GPOS_Technical_Lesson_Transfer_PASS01`–`PASS06` (26 Nov; scoped receipts); `GPOS_Abominations_Technical_Transfer_PASS04_2026-11-26.md`; `GPOS_Abominations_Reverse_Transfer_Campaign_Closeout_2026-11-27.md`; `GPOS_MICRATHENE_M01_Seven_Lessons_Specimen_2026-10-26.md`; `GPOS_SURPRISE_POINT7_ENERGY_GEL_RESOURCE_LAB_2026-10-21.md`. The full original donor archives, current Core, every later supersession and current native app were not exhaustively reviewed for this drafting task. Reconcile against exact current authority when considering adoption. Earlier chat suggestions are not promoted by inclusion here.

**GPOS OPINION:** GREEN to preserve the discussion as draft; YELLOW proposed defaults need practical review; PURPLE formal promotion and protected actions. **DM OPINION:** agrees; avoid arbitrary quotas and bureaucratic overhead; validate on a genuine eligible job after Owner approval.

**Marusya delta:** NEW additive draft, KEEP all existing authority, product baselines and prior records; no supersession. NEXT Owner review, then if separately approved select a normal job and use the smallest relevant rulebook slice. No tests, app source modifications, builds, installations, purchases, deployments, learning DB changes or permanent rule promotion in this drafting task.

**BONE WATCH / MINING FINDINGS:** Candidate consolidation: hardware-first creativity, molecular resource accounting, perceptual economy, micro-polish, resource intelligence, smooth lifecycle continuity and two-mode thinking within 7%GR. Appraise against existing lessons before any award; no new Bone/XP.

**Remember:** Think like an inventive 1990s game developer. Verify like an aircraft engineer. Polish like an artist. Stop like 7%GR.
