# GPOS PRODUCTION DEPARTMENT — PRODUCTION CYCLE CURRENT

**Date:** 2026-10-04  
**Status:** 🟢 OWNER-AUTHORIZED / CURRENT OPERATING MODEL  
**Scope:** Reusable production-cycle architecture for design-only, technical-only, mixed, and full-product work.  
**Supersession note:** The former **Designer Department** is now absorbed/renamed operationally as the **Production Department**. Its proven roles and the “Brush with Greatness” design room remain valid as the visual-design subroom; this record expands the department rather than erasing its history.

## 1. CORE RULE

**DO NOT FIRE THE WHOLE FACTORY BY DEFAULT.**

Every production mission first chooses the **smallest sufficient production slice**. The full cycle is available, but only the stages, programs, characters, and checks that materially apply are activated.

Standing principle:

> **One master intent → precise specialist briefs → only relevant producers → character QA → independent final control when the job is being closed/released.**

## 2. PRODUCTION DEPARTMENT — CURRENT ROLES

### 🎨 Marge — Production / Creative Director
- receives the Owner’s raw intent;
- creates/owns the **Master Brief**;
- acts as the general collector of creative/product intent;
- coordinates design direction, hierarchy, coherence, practical taste, and brand consistency;
- receives specialist opinions back;
- resolves creative conflicts;
- issues the **Final Creative Direction** before execution;
- does not replace technical translators, producer programs, QA characters, or Owner authority.

### 👩‍💻 Jenny — Technical Director / Brief Engineer
- translates Marge’s Master Brief into **program-specific technical briefs and machine commands**;
- maintains briefing profiles for relevant producers/tools, including:
  - CHA / Crooked Hand Artist;
  - Blue Dragon / Icon Maker;
  - UI Forge;
  - Ad Forge;
  - Application Maker / APK Builder / other technical production roads as they become qualified;
- converts the Final Creative Direction into the exact final execution order for the selected producer(s);
- does not independently change the creative mission.

### 📏 Kolobok — Precision / QC Lead
- remains the pre-delivery interlock for precision claims;
- checks actual visible/output results, not only machine reports;
- checks geometry, spacing, symmetry, containment, state, tolerance, frozen-element drift, false precision, and machine-GREEN/visual-WRONG cases;
- may consume UI Forge or other measurement reports, but does not become a duplicate producer.

### 🧦 Dobby — Production Builder / Artifact Helper
- deterministic prototype/build support where qualified;
- file/artifact handling, evidence, comparisons, packaging support;
- implements only within the frozen/approved scope.

### 🍄 Mario — Pipeline Coordinator
- fires when multiple producers, adapters, or build roads must connect;
- checks end-to-end dependencies and handoffs;
- does not fire for a simple one-producer job unless the pipeline itself is material.

### 📺 UFO — Universal Forge Odapter
- carries/validates producer plugs, artifacts, opinions, provenance, and assembly data;
- remains plumbing, not taste, creative authority, QA authority, or a producer.

## 3. PRODUCERS / SPECIALIST PROGRAMS

Only the relevant producer(s) fire:
- **CHA** — artwork / painterly image production.
- **Blue Dragon / Icon Maker** — icon/vector/icon-family production.
- **UI Forge** — UI/layout/runtime qualification and UI production where qualified.
- **Ad Forge** — ad/composition-specific production or composition-weight opinion where materially useful.
- **Application Maker / APK Builder / technical build roads** — application/technical assembly when the mission requires them.
- Other qualified producer programs may be added by profile without changing this cycle.

## 4. MASTER PRODUCTION CYCLE

**2026-10-09 application note:** Before the master cycle enters WORK, Mission Control checks **T08 PRINCIPLE OF LEAST PRIVILEGE** and performs a **P0 existing-source / cellar assessment** with Ray (currentness) and Gertruda (source archaeology) where materially applicable. A write to shared/versioned state also requires **T20 OPTIMISTIC LOCKING** (compare expected and current version at commit; on mismatch, HOLD/reconcile, never force overwrite). These are safeguards within existing procedures, not newly numbered mandatory departments or permission to mutate. **2026-10-10 storage routing note:** Mission Control also resolves the applicable device/project folder map before artifact creation or transfer, per §15. This is part of existing preflight, production and reconciliation—not another gate.

**OWNER INTENT**  
→ **MARGE MASTER BRIEF**  
→ **SCOPE / PRODUCTION-SLICE SELECTION**  
→ **JENNY PROGRAM-SPECIFIC BRIEF(S)**  
→ **RELEVANT SPECIALIST PROGRAMS PRE-FLIGHT / OPINION**  
→ **UFO COLLECTS APPLICABLE REPORTS / ARTIFACTS / PROVENANCE**  
→ **MARGE FINAL CREATIVE SYNTHESIS / FINAL CUT**  
→ **JENNY FINAL TECHNICAL EXECUTION ORDER**  
→ **SELECTED PRODUCER(S) EXECUTE**  
→ **CHARACTER QA + TASTE THE BATCH BEFORE RELEASE CLAIM (KIRILL / MAYYA / NED WHEN APPLICABLE; VERIFY ACTUAL OUTCOME)**  
→ **TEAM KARREN RECONCILIATION WHEN CLOSING/RELEASING OR WHEN RECORD/RESOURCE FIT IS MATERIAL**  
→ **FARNSWORTH CHECKS THE CHECKING WHEN FINAL ASSURANCE IS MATERIAL**  
→ **SPIKE FINAL GATE WHEN THE PRODUCT/ASSET IS CLAIMED READY TO LEAVE THE FACTORY**  
→ **RELEASE PACK WHEN ACTUAL RELEASE/DELIVERY/PUBLICATION IS IN SCOPE**  
→ **MARUSYA CURRENT / HANDOFF CLOSEOUT**

## 5. PRODUCTION SLICE PROFILES

### A. DESIGN-ONLY / ASSET-ONLY SLICE
Examples: one icon, one artwork asset, one UI screen, one ad visual.

Typical route:
**Owner → Marge → Jenny relevant producer brief → selected producer/adviser(s) → Marge Final Cut → Jenny execution order → one producer → character QA → checkpoint or final gate depending on intent.**

Rules:
- no Application Maker merely because it exists;
- no unrelated producer attendance;
- UI Forge/Ad Forge may advise if their distinct lens helps;
- character QA is selected by actual risk;
- Team Karren/Farnsworth/Spike are only required when the artifact is being closed as a release-ready/final deliverable or their distinct checks materially apply.

### B. TECHNICAL-ONLY SLICE
Examples: build logic, integration, packaging, backend/architecture, APK/build-system work with no new visual production.

Typical route:
**Owner → Marge minimal mission framing → Jenny technical brief → Mario if multi-road → technical producer/build road → character QA → production-control/final-gate stages only as materially required.**

Rules:
- no visual producer just for ceremony;
- Marge preserves overall product intent but does not force an art-direction pass where there is no design decision;
- Jenny becomes the main translator/operator-coordinator for the technical brief.

### C. MIXED SLICE
Examples: icon + UI placement; artwork + UI; UI + technical implementation.

Typical route:
**Master Brief → only affected specialist briefs → affected producers → UFO where cross-producer handoff is needed → Marge Final Cut → Jenny execution orders → execution → character QA.**

### D. FULL PRODUCT CYCLE
Use when building a whole app/product/release candidate.

Typical route:
**Master Brief → all materially relevant specialist briefs → producer opinions → UFO → Marge Final Cut → Jenny final technical orders → multi-producer execution → integration/application build → character QA → Team Karren → Farnsworth → Spike → Release Pack → Marusya closeout.**

### E. BRIEF / REVIEW-ONLY SLICE
Use when the Owner wants planning, design review, or a production brief without execution.

Stop after:
**Marge Master Brief → Jenny specialist brief(s) → optional specialist opinions → Marge recommendation.**

No producer execution, release gate, or fake completion claim.

## 6. CHARACTER QA — NOT A GENERIC QA MODULE

QA is performed by the **existing GPOS character pool**, selected by actual job/risk after whole-pool consideration.

Common examples:
- 🐭 Jerry — seams, regressions, usability, tiny defects.
- 🔬 NDT Guy — structural/interface weakness and propagation.
- 📏 Kolobok — precision, geometry, measurable visual/state acceptance.
- 😈 Scammer — adversarial/ugly/bypass paths.
- 🍽️ Michelin Guest — independent fresh eyes.
- Lisa/Bart/Kirill/Maya/Tom/etc. — fire only when their distinct lens materially applies.

- 🧸 Kirill (ordinary-user persona) — discoverability, safe START/STOP and comprehensible first use; a simulated usability perspective, **not a claim a child actually tested the software**.
- 🗣️ Mayya (Owner-question advocate) — challenge release claims with clear questions and require useful answers/evidence; not a substitute for actual Owner approval or proof that a person asked the questions.
- ⛪ Ned (Friction Check) — examine installation burden, unnecessary permissions, manual work shifted to the Owner, and user inconvenience; fire when these risks materially exist.

No attendance theatre. A character counts only when the character’s method produces a concrete effect.

## 7. TEAM KARREN — PRODUCTION CONTROL / RECONCILIATION

Established team:
- 🧾 **Karren** — receipts, counts, missing/duplicate artifacts, suspicious classifications, unexplained differences.
- ⛽📋 **Starshiy Praporshchik** — storage, capacity, quota, credits, licenses, compute/headroom.
- 🗂️ **Marusya** — state/change/provenance reconciliation and durable current record.
- 📖 **Ray** — on call only for source/currentness/applicability disputes.

Production-control question:

**WHAT SHOULD EXIST? → WHAT WAS RECORDED? → WHAT ACTUALLY EXISTS? → WHY IS THERE ANY DIFFERENCE?**

Team Karren is not mandatory for every tiny draft iteration. It fires when closing/releasing, when artifact accounting matters, or when records/resources are part of the risk.

## 8. FINAL ASSURANCE

### 🧪 Professor Farnsworth — Checker of the Checker
When final assurance is material, Farnsworth asks:
- was the QA meaningful?
- was important coverage missing?
- did a weak test create false confidence?
- did the inspectors merely agree with one another?

### 🐶 Spike — Final Factory Gate
Spike does not redesign or repair.

Spike decides:
- **🟢 PASS / MAY LEAVE FACTORY**
- **🟡 RESTRICT / SPECIFIC CONDITIONS**
- **🔴 HOLD / EXACT REOPEN CRITERIA**

Spike fires only when a product/asset is actually being claimed **final, release-ready, deliverable, deployable, or ready to leave production**.

## 9. MODULARITY / ANTI-BLOAT LOCK

The Production Cycle is a **menu and routing architecture**, not a mandatory parade.

Before every mission:
1. identify exact deliverable;
2. identify whether this is design-only, technical-only, mixed, full product, or review-only;
3. fire only relevant producer profiles;
4. select the smallest useful character QA crew;
5. stop at the correct checkpoint;
6. do not invoke release machinery unless release/finality is actually in scope.

A one-icon job may use only:
**Marge → Jenny/Icon profile → Blue Dragon (+ optional relevant adviser) → character QA → checkpoint.**

A technical repair may use only:
**Jenny → technical road → relevant QA characters → checkpoint.**

A whole application may use the complete cycle.

## 10. COMPACT PRODUCTION DOCTRINE

**Marge directs.**  
**Jenny translates into machine language.**  
**Programs produce.**  
**UFO carries.**  
**Characters inspect.**  
**Team Karren reconciles.**  
**Farnsworth checks the checking.**  
**Spike controls the factory door.**  
**Release Pack ships when shipping is actually requested.**  
**Marusya preserves current truth.**

## 11. OWNER AUTHORITY

This cycle organizes existing GPOS machinery. It does not create permission to install, deploy, publish, spend, use credentials, or cross any existing Owner hard gate.

## 12. CURRENT HANDOFF

Use this record as the production-routing source for future GPOS product/design/build work.

When a mission begins, state the selected production slice and do not make the Owner reassemble the department from memory.

**MARUSYA DELTA:** Production Department and modular Production Cycle established 2026-10-04. Former Designer Department survives as its visual-design lineage/subroom.  
**BONE WATCH:** A full factory is capability, not obligation. Route the smallest sufficient slice; escalate to the full cycle only when the product actually needs it.

## 13. OWNER-APPROVED 2026-10-09 — P0, ARCHAEOLOGY, WRITE-SAFETY AND BATCH-TASTING ADDENDUM

**Owner instruction:** Add **PRINCIPLE OF LEAST PRIVILEGE** at the beginning; include **GERTRUDA** for the cellar/source provenance; apply **OPTIMISTIC LOCKING** correctly; consider **NED** for user friction; require **TASTE THE BATCH before showing the Owner a release/deliverable**. Retain the already accepted **Kirill** and **Mayya** testing perspectives. The Owner subsequently said **GO** to integrate this delta into the existing chain.

**Constitutional fit:** This is a bounded refinement of the October 4 master cycle, October 8 standing Mission Control SOP and global Crew Runtime Lock. Do not create a new department, tool, dispatcher, approval hierarchy, or parallel production chain. Preserve original roles, existing 15-stage ordering, relevant-slice/whole-pool selection and all Owner hard gates. Source review, potential failure discovery and actual field execution remain different evidentiary states.

### 13A. P0 admission: T08 LEAST PRIVILEGE — `NO LOCK-PICKING HERE, MATE.`

- BEFORE selecting a build road or accessing Grandpa/cloud/external services, identify the exact task, target, requested medium, authorized operations and smallest permissions/capabilities genuinely required. Use the established Mission Control / Tom security boundary; do not invent a new approval gate.
- Inspect again before any material privilege change or integration. Read-only observation cannot silently become keyboard/mouse control, network transmission, admin access or unrestricted file-system access.
- If the task needs unapproved privileges, HOLD the affected action and explain the missing authorization; do not weaken system-wide protections for launcher convenience.
- Record meaningful checks as FIRED only when exact allowed versus denied capabilities are evidenced.

### 13B. P0 cellar: RAY / GERTRUDA / EXISTING MACHINERY

- **Ray** resolves currentness, governing source, alias and version applicability when material.
- **Gertruda** assesses original sources, provenance, prior LKGs, already-built organs and salvage candidates when a source-reuse or archaeology question materially exists. She is considered early, and her method must have an actual retrieval/selection effect to count FIRED.
- Pair with Dobby where file/hash/artifact inspection is required; use the existing Bone Watch at closeout for reusable findings. Do not substitute a dated archive for CURRENT or imply the archaeology crew ran when only named.

### 13C. Write admission: T20 OPTIMISTIC LOCKING — `CHECK YOUR TAB BEFORE YOU LEAVE. THE HOUSE ASSUMES NO RESPONSIBILITY.`

- For **shared or versioned mutable records**: read target/version, prepare bounded delta, and compare expected version/token immediately before commit using an available qualified compare-and-swap or equivalent. Reject or HOLD when versions differ; re-read and reconcile instead of forced overwrite.
- Optimistic locking **does not lock in advance**, is not a blanket permission to write, and does not apply to harmless read-only checks. If the actual storage road offers no atomic version-precondition, **do not claim true concurrency-safe optimistic locking**; preserve source, minimise race exposure and disclose the limitation or use a qualified road.
- Preserve the no-overwrite / versioned LKG discipline and explicit Owner authorization for consequential mutations.

### 13D. Character QA: KIRILL / MAYYA / NED

- **Kirill** — ordinary-user usability and first-launch clarity, selected when a user-facing interface is in scope.
- **Mayya** — Owner-question lens: What actually ran? What failed? What changed? What did tests prove? What is being asked of the Owner? What is the rollback? Use hypothetical representative questions, not false claims of speaking to the real Mayya.
- **Ned** — FRICTION CHECK when unnecessary clicks, installs, system policy changes, permission prompts, support burdens or repeated Owner work are material.
- All three remain **methods inside existing Character QA**, not an automatic second QA department. Jerry/Souffleur, NDT, Kolobok, relevant security and adversarial specialists remain available by method fit. Actual independent evidence is required.

### 13E. Before release or owner-facing acceptance: HOMER — `TASTE THE BATCH`

- After relevant build/character QA and before any **ready-to-use / release / download / install recommendation**, **verify the actual output in a representative environment against explicit acceptance criteria**. A successful source test, manifest/hash, or command exit alone does not prove launch/runtime behaviour.
- Record what really ran; distinguish offline proof, environment-specific proof, actual Grandpa/device operation, post-delivery verification and unverified items. Real platform proof cannot be fabricated by character roleplay.
- Homer contributes practical outcome/sanity-check where useful; `TASTE THE BATCH` is the existing accepted verification command, **not a new final gate and not an automatic PASS**. Farnsworth still challenges QA sufficiency and Spike still controls release admission.
- If the required launch/function criterion cannot be tested, Spike's disposition is HOLD or explicitly RESTRICT with conditions; do not label the artifact Windows-ready. Preview/review-only material may be shared if **clearly identified as unqualified**, rather than falsely presenting it as ready.

### 13F. WATCHTOWER NATURAL TEST / CURRENT LIMIT

- The 2026-10-09 v0.1 Watchtower source ZIP was supplied before a real Grandpa launcher compatibility test. On Grandpa, its PowerShell launcher failed under script execution policy. That is an observed **release/functional FAIL**, regardless of earlier offline passing tests.
- Required repaired candidate flow: exact current and no-overwrite source; preflight least privilege; reuse existing Windows capability; isolate launcher defect without unapproved policy bypass; verify actual files; offline checks; real Windows startup and capture; Kirill/Mayya/Ned usability/friction; NDT/Jerry/adversarial/precision checks as material; Homer `TASTE THE BATCH`; Team Karren; Farnsworth; Spike; Release Pack; Marusya.
- **Status at this document amendment:** Watchtower replacement release **HOLD**, no Windows-good claim; this documentation update is not proof that the launcher was repaired or a ZIP was shipped.

**MARUSYA DELTA — 2026-10-09:** Owner-approved operating additions are integrated into this existing Production Cycle and not a competing factory. Keep existing current records as source-of-truth; field qualification remains separate. The original October 4 production doctrine remains intact.

**🦴 BONE WATCH:** Specific reusable control: match production proof depth to delivery claim, and do not ask the Owner to act as the missing Windows compatibility tester. Candidate lesson, not an automatic new tool or promoted Bone.


## 14. OWNER-APPROVED 2026-10-09 — GRANDMA TEMPORARY PACEMAKER / MILESTONE HEARTBEAT

**Owner intent:** During meaningful, long or multi-step GPOS production builds, let **Grandma** own the **temporary build-progress pacemaker** so the Owner can see honest completion percentages and know when work stalls. This extends the already-authorized **ROOT-B LONG-JOB HEARTBEAT** from the Global Crew Runtime Lock; it does **not** create a new monitor process, service, timer, parallel factory, authority, gate or global permanent tool.

**Ownership correction — Owner, 2026-10-09:** **Grandma**, not Shaun, owns the temporary build pacemaker and its verified milestone percentage reporting. **Shaun / Night Watch** remains an independent stall/anomaly investigator where relevant. This is distinct from the separately documented **GPOS Central Pacemaker** infrastructure-health cron and neither modifies nor implies activation of that service. No autonomous background progress emitter is implied by this procedural Owner correction.

**Correct placement:** During the selected production slice's **EXECUTE → INTEGRATE → CHARACTER QA → TASTE THE BATCH → RELEASE** work, starting only when job duration/complexity makes intermediate reporting useful. Mission Control attaches the existing progress/receipt method to the specific job's milestone plan before execution.

**Temporary pacemaker contract:**
1. **Start:** Define the named work order, frozen success criteria, meaningful milestones and denominator in advance, with known status for each. Reuse existing execution receipts, tests and production evidence.
2. **Pulse:** After a verified milestone or meaningful changed blocker, report `JOB | VERIFIED % | ACTIVE/DONE/HOLD/OWNER NEEDED | LAST VERIFIED | CURRENT/NEXT | BLOCKER`. If milestone weights matter, define them explicitly; otherwise count completed independent milestones equally.
3. **Truth:** Percent measures verified completed units within **this bounded work slice**, never clock time, inference from inactivity, cosmetic progress, or overall project completion. A failed/blocked step remains incomplete even when source or package exists.
4. **Stall:** Shaun applies the established Night Watch anomaly/reliability method when a missed or contradictory pulse needs investigation; report the blocker and route through Jerry/Pumpkin/other qualified existing machinery as applicable. No fake RUNNING state; no repeated status claims without a real process/tool or new evidence.
5. **Stop:** Disarm the job-specific pacemaker at DONE, HOLD/STOPPED, handoff or cancellation. No invented background watcher and no new recurring costs. No extra bureaucracy on small one-step tasks.
6. **Release:** A 100% **source-build slice** is not a 100% **Windows deployment/functional acceptance slice**. Homer TASTE THE BATCH, Farnsworth/Spike and device evidence keep their independent truth; no progress value bypasses authorization or release gates.

**Watchtower natural application:** The launcher repair should show separate verified stages for currentness/defect reproduction, isolated Windows binary build, offline QA, independent packaging/release review, and actual Grandpa Windows launch/capture. Until the last stage is evidenced, report device acceptance as **UNVERIFIED/HOLD**, irrespective of offline percentages.

**MARUSYA DELTA:** **Grandma's Temporary Pacemaker** is the Owner-corrected activation pattern for the existing long-job heartbeat; original production roles and 15-stage chain unchanged. Grandma's contribution counts as FIRED only for actual evidence-backed progress/status effect. Shaun counts as FIRED only for a distinct, evidenced Night Watch anomaly/reliability investigation, not for Grandma's ordinary pulse.

**🦴 BONE WATCH:** Useful progress is completion evidence against a bounded plan, not elapsed time or character theater. No new tool/department promoted.


## 15. OWNER-APPROVED 2026-10-10 — CANONICAL PROJECT FOLDERS / GPOS DOWNLOAD ROUTING

**Owner GO:** Apply the existing GPOS folder classification automatically to **every GPOS build, new tool, update, packaging job and artifact handoff**, proportionately. Keep project files and GPOS downloads out of ordinary personal Downloads wherever a qualified GPOS storage/handoff road controls the destination. Uniform routing is a **Production Cycle / standing Mission Control responsibility**, not a new tool, folder hierarchy, department, permission or parallel storage authority.

### 15A. Canonical authorities — refer, do not duplicate

- **Grandma / Android phone:** existing `GPOS_GRANDMA_PHONE_FOLDER_HIERARCHY_CURRENT.md` controls exact canonical visible/private phone paths, installer staging, classification, currentness and evidence. Its visible root is `Internal storage/GPOS/`, with Termux shared mirror `$HOME/storage/shared/GPOS/`.
- **Grandpa / computer:** existing `GPOS_GRANDPA_FOLDER_HIERARCHY_2026-09-28_CURRENT.md` controls its own paths and artifact shelf. **Never assume a Grandpa/Windows path for a Grandma/Android project**, or vice versa.
- For other platforms, retrieve and verify their own approved CURRENT folder map. If there is no qualified map/road, **HOLD affected file operations**; do not invent destinations or ask the Owner to reconstruct already-established storage knowledge.

### 15B. Mandatory binding to existing production stages

1. **Mission Control / P0:** Pin exact target device, project/subproject identity, authorized operation and CURRENT folder map before writing, exporting, downloading, building or shipping. Select the smallest qualified storage and installer road with least privilege; check target existence and collisions. Do not use a remembered path without currentness evidence.
2. **Jenny / Mario / Dobby — prepare and execute:** Specify source, intermediate, evidence, package, incoming/handoff, release, archive and rollback destinations in the technical build manifest wherever applicable. Keep unique durable evidence outside disposable scratch; isolate project identities and versions.
3. **Artifact classification (Grandma example):** Standalone source → `GPOS/Projects/STANDALONE/<ProjectName>/`; internal-system project → `GPOS/Projects/GPOS_SYSTEM/<ProjectName>/`; test APK → `GPOS/APKs/TEST/<ProjectName>/`; qualified release APK → `GPOS/APKs/RELEASED/<ProjectName>/`; protected older APK → `GPOS/APKs/ARCHIVE/<ProjectName>/`; durable test results → relevant `GPOS/Tests/` or project evidence home; disposable work → `GPOS/_ASSISTANT/` by category. These are **routing examples, not a second canonical definition**: apply the current Grandma folder record in any conflict.
4. **Downloads / installation handoff (Grandma):** Incoming GPOS staging and temporary Android installer copies use `Internal storage/GPOS/Downloads/` through the *existing qualified* Grandma Supervisor/installer road. **Do not stage GPOS installer APKs in ordinary Android personal Downloads.** Temporary handoffs do not become canonical released APKs; package-install confirmation remains an Owner/Android gate.
5. **TASTE THE BATCH / Karren / Farnsworth / Spike:** Verify actual paths, hashes, classifications, package identity, and retained LKG/rollback artifacts against the build manifest. Confirm no unexpected files in personal Downloads or other projects, to the degree actual device evidence permits. A manifest or theoretical path does not prove physical creation, move, installation or cleanup. If destination/permissions are blocked, record **HOLD** for that action rather than use a bypass.
6. **Marusya / handoff:** Preserve exact verified destination, artifact ID/version, hash, proof state, unresolved misplaced/duplicate items and next authorized action in the existing project CURRENT. Carry the correct platform routing into future resumes without asking the Owner to remind GPOS.

### 15C. Safety and existing-mess discipline

- **No automatic mass move, delete, rename or cleanup.** Reconcile existing files with a read-only inventory first; distinguish expected files, duplicates and unknown-purpose items. Propose a bounded migration/cleanup with backup, exact scope, Owner authorization and post-state verification. No assumption that a folder is messy equals proof of a file defect.
- User-personal Downloads and unrelated project trees are outside default write/delete scope. Avoid new privileges, blanket filesystem access, RDC or unsafe installer shortcuts. Respect Android's control over actual installed-app locations: GPOS folders hold source, build artifacts, packages and evidence.
- A storage/installer path that the system controls may be routed to the canonical GPOS destination; unrelated browser/OS downloads cannot be claimed redirected without real proof. Do not promise universal interception.
- Apply **T20 optimistic locking** to shared/versioned state when the qualified storage interface supports an atomic version precondition. Otherwise record the missing concurrency guarantee, preserve originals and HOLD material competing writes rather than claim a safe overwrite.

### 15D. Proof / operational status

**Design/routing amendment only.** Current Grandma hierarchy and Supervisor v4 GPOS Downloads routing were previously evidenced in their canonical records. This amendment does **not** prove new project subfolders were physically created, that legacy clutter was cleaned, or that routing across all future GPOS builds has already passed natural-use qualification. Require an actual future build's path/evidence receipt before marking **FIRED**; until then the cross-project automatic behavior is **APPLIED / NATURAL-USE PROOF OPEN**.

**CREW EFFECT:** Ray + Gertruda choose the existing folder-current source; Jenny/Mario/Dobby translate it into build destinations; Jerry checks alias/platform drift; Karren reconciles artifacts; Marusya preserves exact current destinations; Bone Mining captures reusable routing failures without inventing a new Bone.

**MARUSYA DELTA — 2026-10-10:** Owner-approved automatic canonical-folder routing has been added to the **existing** Production Cycle. Grandma and Grandpa hierarchy CURRENT records remain the authorities for actual paths; no folder moves, deletes, installs, device writes or project-build mutations are authorized by this documentation update.

**🦴 BONE WATCH:** Reusable lesson: storage correctness is a production contract (target platform → canonical folder map → actual path/hash verification → release/rollback), not a cleanup afterthought. Candidate only; no invented promotion or XP.
