# GPOS — Engineering Craftsmanship Rulebook
## Modern instruments. Old-school ingenuity. Delicious graphics. Economical machinery.

**Edition:** v0.2 REVIEW DRAFT · 27 November 2026 (Toronto)
**Parent:** `GPOS_Engineering_Craftsmanship_Rulebook_v0.1_DRAFT_2026-11-27.md` (preserve unchanged).
**Home:** Existing Production Department; companion to Production Cycle and 7%GR, not a replacement authority.
**Status:** Proposed refinement for Owner review. No adoption, software build, test, deployment, device action, source mutation, new gate, department, perk or Bone award authorized. Existing safeguards and Owner HOLDs remain binding. The thirteen-rule count is retained for continuity, not a reason to keep redundant rules.

## 1. In My English

Previously we learned to build applications. Now we want to practice engineering craftsmanship: a beautiful, responsive, reliable product that respects the customer's hardware, storage, energy, time and money. Grandma and Grandpa are reference machines, not obstacles to be ignored. We choose meaningful hardware constraints early and challenge our own software before asking customers to upgrade. Legitimate feature requirements, supported OS/security updates and hardware limits may still justify a higher minimum.

Learn from the resourceful developers and artists of NES, Sega Genesis, 1990s arcade games, Contraptions and the smooth application behavior remembered from Half-Life 2 and Fallout. Learn their ingenuity, not their limitations or unverified internal algorithms. Do not presume all modern developers are wasteful. Think conventionally and unconventionally; verify logically. Quality is useful functionality, responsiveness, delightful visuals, safety and maintainability together — not minimum RAM or maximum detail in isolation.

## 2. Thirteen proposed rules

Authority labels follow existing 7GR-AM-001: INVARIANT (must), STANDARD (normally should; justify deviation), TARGET (aim). These are proposed production defaults, not new binding authority. Existing hard safeguards remain binding independently of this draft. Traffic-light state, authority and evidence strength are distinct.

### 01 — Hardware and customer first [STANDARD]
Identify the real target device(s), OS/engine versions, workload, screen/input needs and supported security boundary before architecture selection. Record a representative low-end reference and stronger device if relevant. Protect the customer's existing investment; investigate avoidable requirements before raising them. Maintain safe compatibility rather than indefinite support for insecure or unsupported platforms. Preserve good scaling on stronger hardware without making it mandatory. Justify necessary minimum-spec changes with evidence and Owner review.

### 02 — Artificial scarcity and headroom [STANDARD]
Set realistic soft budgets and reserve headroom for the OS, other apps and workload variation: installed/download size, peak and steady RAM, CPU/GPU/frame time, energy/thermal behavior, cache and temporary disk growth, network traffic when material, screen space, dependencies and maintenance effort. Distinguish permanent limits from provisional targets. Unknown baseline stays UNKNOWN. Overrun prompts investigation or an explicit budget trade-off, not automatic rejection. Do not choose arbitrary numbers or compromise safety/accessibility to meet them. Constraints are creative instruments, not self-imposed punishment.

### 03 — Molecular engineering, from system to component [STANDARD]
Map the important components and seams: purpose, interface, data ownership, allocation, dependencies, lifetime, release, recovery, and measured or estimated cost. Inspect duplicate buffers, conversions, retained references, queues, callbacks and repeated operations. Start at system level and descend only where evidence and risk justify it. Design for measurable performance early; do not prematurely optimize minor implementation details. Recover current source and protect the last-known-good before changes. An individually efficient component is not proof of an efficient whole.

### 04 — Resource intelligence and graceful degradation [STANDARD]
Use RAM, CPU/GPU, disk and network as resources, not enemies. Retain useful hot state when the latency benefit outweighs the cost; bound queues/caches and invalidate on correct identity and freshness. Defer optional work, prefer event-driven work where deadlines permit, and release genuinely idle resources safely. Under pressure, shed optional work before essential functionality; preserve user data, active media and deadlines. Unknown recoverability is not permission to evict. Account for reloading, decompression, I/O and peak transient allocations as well as steady state. Never force a single metric down at the expense of the actual experience without a justified trade-off.

### 05 — Runtime simplicity and total cost [STANDARD]
Prefer the smallest adequate architecture, readable code and suitable native/platform facilities. Move stable preparation (asset baking, lookup tables, static layers, validation) to production when beneficial. Compare code maintenance, storage, decoded memory, render cost, I/O and startup; precomputing or adding a cache can cost more than it saves. Share immutable assets where appropriate; don't bundle entire engines, AI models, diagnostic systems or libraries merely because the factory used them. Keep security-critical verification fresh. Do not duplicate platform work blindly or prematurely optimize away maintainability. Prefer reversible, explainable changes; document non-obvious optimizations.

### 06 — Delicious graphics: perceptual economy [TARGET]
Aim for original, visually rich and coherent composition: palettes, materials, silhouettes, highlights/shadows, depth, animation and personality. Achieve convincing perception rather than simulating every physical detail. Compare size-specific raster/vector assets, pre-rendering, reusable geometry/layers, texture tiling, palette choices and selective redraw where suitable; no universal cheapest technique. Separate compressed bytes, decoded bytes, rendering buffers and actual resident cost. Compare at target sizes, orientations and hardware. Preserve approved product identity, visual clarity and accessibility. Distinguish our UI artwork from third-party content and rendering engines. Study retro art for principles, not asset copying or compulsory pixel art.

### 07 — Micro-polish and screen economy [TARGET]
Give small controls, highlights, edges, feedback, error/empty/loading states and interactions considered craftsmanship. Every detail and screen element should earn its place visually or functionally; empty space, legible type and accessible touch targets are useful, not waste. Make transitions purposeful; respect reduced motion. Optimize optical quality at actual display size, not just enlarged inspection. Not every product needs decorative detail: a simple tool may be beautiful through clarity and consistency.

### 08 — Responsiveness and lifecycle continuity [TARGET for performance; existing correctness/safety boundaries retained]
Optimize experienced performance: useful first paint/feedback, input response, smooth frame pacing, startup and warm resume, scrolling, switching, minimize/restore and recovery from interruptions or process loss. Test the sequences that real users perform, not only average throughput. Track tail latency and jank where material, along with stability in long sessions. Prepare the next action only when likely benefit justifies speculation. Do not hide broken behavior with fake progress or remove required work to achieve speed. User data, recovery, privacy and critical tasks remain protected.

### 09 — Two ways of thinking [STANDARD]
Combine conventional engineering (known-good solutions, algorithms, contracts, measurements) and existing Mixing Cauldron methods (What if? reverse an assumption, recombine donors, shift work to another stage, explore cross-domain ideas). For material uncertain decisions, compare the simplest credible conventional option, an unusual option where useful, and KEEP/no-change. Not every job needs all three. A strange hypothesis is welcome; proof remains rigorous. Isolate experiments, preserve unsuccessful findings when reusable, and don't treat novelty as success. Never bypass protections in the name of creativity.

### 10 — Smallest sufficient decision [STANDARD; Diagnostic Basket method]
Use the existing Diagnostic Basket logic where applicable: choose high-impact candidate problems, rank by expected benefit/risk/effort, select the smallest sufficiently discriminating probes and stop when evidence is enough. Unknown/mixed causes remain unresolved; do not guess or skip mandatory safety checks. Compare the cost of investigating and of the optimization itself against likely benefit. Keep complex analysis factory-side by default; only lightweight qualified recipient functions earn runtime residency. Basket is a diagnostic donor, not universal optimizer or new permission authority. Earlier modeled probe savings are not real-device performance gains.

### 11 — Safety and recovery [existing INVARIANTS retained; POIROT routing STANDARD]
Preserve correctness, security, privacy, accessibility, approved identity, data integrity, permissions, safe lifecycle and applicable rollback/recovery. Use POIROT's existing Preflight, Execution, Memory, Investigation, Verification methods at appropriate boundaries. Confirm authorized action, preconditions, protected state and independently observable outcome. HOLD unsafe or unknown consequential actions. Separate evidence of source integrity from completeness and actual performance. POIROT supports existing Tom/Mayya/Donkey/Farnsworth/Spike/Owner gates; no duplicated gate, forced runtime engine or claim of independent QA from persona reasoning. Preserve existing tester-first and selective retest methods with exact dependency/target evidence.

### 12 — Weigh, compare, prove [STANDARD; existing evidence/release gates INVARIANT]
Baseline → hypothesis → smallest isolated authorized change → equivalent workload → repeated measurement → functional/visual/negative parity → KEEP/AMEND/RETIRE. Record source/build identity, device, OS, engine, workload, settings, temperature/background conditions if material, method, units, runs and variability. Measure attributable PSS/renderer and distinguish shared, native/Java/graphics memory where observable; do not add overlapping figures. Measure installed/download size separately. Include peak/steady RAM, CPU, frame pacing, latency, resume, energy or labeled proxies, cache/temporary storage as applicable. No invented unavailable readings. Report beneficial and adverse trade-offs; account for measurement overhead. A local source test, operation count, bitmap estimate or simulation is not a device benchmark. Do not make field/release claims before exact existing gates.

### 13 — 7%GR: stop, retain, learn [STANDARD; existing gates retained]
The 7% house-name is not a percentage target. Zero change may be best. Stop when the next increment no longer earns its cost or reduces meaningful risk; apply existing LAST CALL/PUMPKIN. Precision convergence should follow evidence, not perfectionism. Protect the proven baseline, keep reusable findings in existing learning and production homes, including negative results and rejected options when useful. Apply only relevant donors, not all inventions on every job. Distinguish FOUND/CANDIDATE/QA_TESTED/OWNER_APPROVED/IMPLEMENTED_IN_TARGET/TESTED_IN_TARGET/REUSED_IN_NEW_JOB per established learning route and approval scope. No automatic perks, Bone/XP awards, deployment or promotion.

## 3. Practical use within the existing Production Cycle

No extra department or universal gate. Use the smallest sufficient slice of the existing route:

| Existing owner/method | Material contribution |
|---|---|
| Owner / P0 / Ray / Gertruda / Mission Control | CURRENT source, target hardware and permission, frozen originals, least privilege. |
| Marge / Jenny | Required human experience, visual identity, resource and lifecycle contract; cheapest adequate alternatives in specialist briefs. |
| Mixing Cauldron / Basket / Mario / Luigi | Challenge assumptions, prioritize bottlenecks, trace seams and make proportionate choices. |
| Art Line / CHA / UI Forge / Blue Dragon / WünderKinder / Gecko / Chameleon / Art Pipe | Original economical art, size-aware detail, protected geometry and appropriate target checks; actual qualified producer only. |
| Kolobok / Starshiy Praporshchik | Visible precision and meaningful resource budget/headroom accounting. |
| POIROT / Tom / Mayya / Donkey Laboratory | Risk-proportional preflight, smallest real tests, negative and lifecycle cases, fresh verification. |
| Existing Bakery / TOOL002 / QA and Release Pack | Authorized source/build/APK/install/device/function stages; no stage conflation or source-only release claim. |
| Team Karren / Farnsworth / Spike / Owner | Reconcile, challenge evidence, apply existing release/Owner gate where relevant. |
| Jerry / Chef / Marusya / Bone crew | Human friction, stop check, durable state/next action and appraisal; no ceremonial invocation. |

**Light application:** a local label, icon or one small fix needs only the relevant existing brief and acceptance checks; no full resource ledger by default.
**Deep application:** new architecture, graphics pipeline, memory-sensitive behavior or major performance complaint merits target budgets, baseline, component and seam investigation and controlled comparative proof.
**High-risk application:** irreversible, security-sensitive or data-affecting changes retain existing stronger gates. A soft budget never weakens them.

## 4. Inspirations and donor custody (reference, not law)

- Even More Contraptions: Owner-observed micro-detail, material character, animated and articulated objects. Exact algorithms unknown.
- Toy Story (Genesis): graphical ingenuity and pre-rendered art; precise internal optimization mechanisms need source verification. Sonic 3D Blast: separate lead for streaming/decompression/reuse; do not attribute to Toy Story.
- NES/Genesis TMNT, Kirby, Comix Zone, Bare Knuckle/Streets of Rage, 1990s arcade beat 'em ups (Cadillacs and Dinosaurs, Alien vs. Predator, Shadow over Mystara): expressive palettes, sprites, materials, backgrounds, atmosphere and feedback. Arcade hardware had dedicated graphics capabilities; no equivalence to NES or Grandma assumed.
- Half-Life 2, Fallout: New Vegas and possibly Fallout 4: Owner's remembered smooth minimize/restore on modest computers, not verified benchmark, settings or exact specs.
- Artificial Economy, Energy Gel, PASS01–06, Mixing Cauldron and four Abominations (Diagnostic Basket, Pressure Soundtrack, Digital Flight Recorder, POIROT): inspect actual donor/recipient contracts and scoped receipts, use only applicable qualified pieces. DFR bounded audit/replay, optional measured telemetry/Pressure Soundtrack where helpful, never a mandatory resident suite. Earlier controlled tests are not native recipient evidence.
- Art School and existing Art Line: learn craft without copying assets or substituting protected original art. Existing GPOS visual-tool restrictions remain intact.

## 5. Compact work-card insert (use only relevant fields)

1. Target / CURRENT source / protected baseline / permitted scope.
2. Required human experience / hardware & workload / budget or UNKNOWN.
3. Most meaningful bottleneck / baseline and discriminating probe.
4. KEEP vs conventional vs unconventional candidate (where applicable) / donor and trade-offs.
5. Protected behavior, mandatory checks, recovery plan and separate Owner gates.
6. Actual before/after evidence, verdict, stop/next action and Marusya return; reusable findings if any.

### Optional resource ledger for material work (blank example)
| Component/seam | Metric/unit | Budget | Baseline | Candidate | Trade-off / protected behavior / verdict |
|---|---|---|---|---|---|
| Browser shell + attributable renderer | PSS MiB peak/steady | TBD | UNKNOWN | NOT RUN | Navigation/restore |
| Tabs and caches | PSS delta / resume latency | TBD | UNKNOWN | NOT RUN | Forms, playback, recovery |
| UI assets | Installed bytes / decoded bytes / frame time | TBD | UNKNOWN | NOT RUN | Approved appearance, legibility |
| Background work | CPU / energy proxy / deadlines | TBD | UNKNOWN | NOT RUN | Critical work continuity |
| Diagnostic overhead | Allocation / time / bytes | TBD | UNKNOWN | NOT RUN | Mandatory safety |

Micrathene is the proposed first natural field specimen, not an authorization to build. Preserve S02/LKG and C02/ART01 source; installed identity and native performance baseline remain unverified. No test performed for this review.

## 6. Revision disposition and authority

**KEEP**: thirteen themes, original Owner philosophy and references, existing 7%GR classifications and production/learning route.
**AMEND**: hardware-first to customer-first and supported hardware; scarcity to budgets/headroom; molecular inspection to system-first prioritization; runtime simplicity to total cost and maintainability; responsiveness to lifecycle and tail latency; safety wording separated from tool routing; measurement to fair comparison and negative trade-offs; stop to retain and transfer.
**CUT / MOVE**: mandatory all-component inspection, all-three-option comparisons on trivial tasks, any implied mandatory resident Basket/POIROT, redundant mandatory work-card fields. Keep detailed game references and donors in reference section, not law. These are removals of possible misleading interpretations or redundancies, not claims that v0.1 required them in every case.
**ADD**: resource headroom, thermal/energy/network/storage growth, platform security boundary, optimization and measurement overhead, maintenance/documentation, process-loss recovery, proportional light/deep/high-risk application.

Source review: actual v0.1 draft; `7GR_AM_001_PRECISION_AND_RULE_AUTHORITY_AMENDMENT.md`; `GPOS_PRODUCTION_CYCLE_CURRENT_2026-10-04.md` including Oct9 note; `GPOS_QA_Deployment_LAB01_Receipt_2026-11-24.md`; project Chessboard + Sanity Part 1. Prior v0.1 reference lineage remains applicable, including November 26 retro expedition/PASS01–06 and November 27 reverse transfer; no full new donor audit or complete current Core/late-amendment reconciliation in this review. Specialist opinions are assistant-applied perspectives using documented roles, not separately executed agents or independent tests.

GPOS GREEN for preservation/refinement; YELLOW practical qualification; PURPLE formal adoption. DM GREEN agrees with safeguards against overengineering, false performance claims and forced old-platform support. Owner chooses final wording and any adoption. Marusya: KEEP v0.1 unchanged; NEW v0.2 review draft; no supersession or change to software, rules in force or runtime. No new Bones/XP; candidates: headroom as a measurable customer resource and system-to-component convergence, subject to dedupe/appraisal.

**Pocket reminder:** Respect the hardware. Think in two ways. Weigh the whole system. Make it beautiful. Prove it safe. Stop when value stops.
