# GPOS Production Department — Observer + Download Manager Routing Addendum

**Date:** 2026-10-14 (Owner local: America/Toronto)  
**Authority:** Owner explicit command in GPOS chat: "Update chain right now please" following discussion of integrating Observer and Download Manager.  
**Record status:** 🟢 OWNER-APPROVED PROCEDURAL / ROUTING UPDATE; 🟡 qualification pending; 🟣 runtime, installation, code transplantation, persistent monitoring and release remain behind their existing gates.  
**Attached master:** `/GPOS/Production Department/GPOS_PRODUCTION_CYCLE_CURRENT_2026-10-04.md` (read-only at admission).  
**Also respected:** Barrymore universal watchkeeping delta (2026-10-10), Factory F1 roles, Fairies Dwelling, T08 least privilege, T20 optimistic locking, Homer Taste the Batch, Team Karren/Farnsworth/Spike, Owner approvals and last-known-good preservation.  
**Change method:** Additive versioned record in the same Production Department. Master CURRENT and prior LKG/source records remain untouched. This addendum does not constitute in-place overwrite or proof of live deployment.

## A. Binding scope / no new production stage

Keep the existing **15-stage Production Cycle in its original order**. Add TWO optional specialist instruments at existing stages, selected by Mission Control according to the smallest-sufficient production slice. They are not separate factories, QA authorities, dispatchers, mandatory startup services, or replacements for the core producers.

1. **Watchtower Observer** — optional *visual evidence and diagnostics* producer-side instrument during actual Windows application runtime testing and applicable character QA / Homer Taste the Batch. Its captures, focus context, logs, and recording artifacts are evidence inputs only. Barrymore can assess whether the observer's evidence is current, complete and internally consistent; he does not certify product correctness. Technical QA and Spike retain independent authority.
2. **Download Manager** — optional *approved artifact-ingress and transfer-history* instrument during preflight/package intake and handoff where the current Windows source/engine has been qualified. Use queues, progress, cancellation, preview and history only under tested, authorized operations. Source Fairy / Dobby independently compare source identity, provenance, SHA-256, expected destination and package manifests; Download Manager never authorizes a package, release, code execution or overwrite.

Neither instrument fires for a one-icon design job, a cloud-only build with no relevant native Windows observation, or a job where proven native tooling already provides adequate evidence/transfer. Do not make a failing optional instrument block an otherwise valid build by default; if evidence required for a release claim is missing, HOLD that **claim** until suitable independent evidence is collected.

## B. Precise attachment points

- **P0, T08 and cellar:** Ray/Gertruda inspect exact current versions, LKG/source availability, test scope, privileges, machine/network road and cost. Decide whether each optional instrument adds evidence or transport value; otherwise mark **N-A**.
- **Jenny brief / Mario handoff:** Define per-tool bounded inputs, outputs, working directories, retention, supported file types, error semantics, privacy constraints and allowed actions; do not give Observer a generic GUI-action capability or Download Manager an unrestricted file/command role.
- **Selected producer executes:** Download Manager may receive *approved* build inputs/artifacts through a qualified connector. Keep existing source protection, immutable candidates, and independent SHA-256 checks. Do not duplicate Factory F1 job queues or reimplement the core build process inside Download Manager.
- **Character QA / Homer:** Observer may be started for an authorized test run when native Windows capture/recording is proven for the exact profile and target. Evidence shows what appeared on screen; API/backend, APK/Android and hidden-state validation remain separate. Run with informed approval, stop and failure controls, bounded storage, and masking/exclusion of passwords, tokens and sensitive content.
- **Barrymore / Team Karren:** Barrymore checks capture/receipt freshness and gaps. Karren reconciles expected vs received artifacts, hashes, version, duplication and cost/resource impact. Nonexistent log or nonrecording is reported as evidence missing, not as green runtime.
- **Farnsworth / Spike / release:** Independently challenge test coverage. No tool's existence, hash or video alone certifies successful installation, live functionality, device acceptance or commercial release. Spike retains the original release decision and Owner retains the approval gate.
- **Marusya closeout:** Per instrument report `FIRED / HOLD / N-A`, exact version and source, test environment, permission basis, what actually ran, objective benefit/overhead, artifacts + hashes, failures, and next gate. Deduplicate with existing QA rather than silently inflate pass counts.

## C. Current evidence and hard gates (as inspected on 2026-10-14)

**Watchtower:** Protected Grandpa-installed v0.4.5 and recordings are preserved. Owner-reported native Win10 v0.4.5→v0.4.6 in-app update failed with `cannot open parent for exit wait: The parameter is incorrect`. A bounded source-only process-handle repair passed Go tests and Windows cross-compilation, **not native-Windows execution**. The 2026-10-14 `GPOS_WATCHTOWER_HOMER_CHAIN_QA_HOLD_2026-10-14.md` says **SPIKE HOLD**. Do not hand out the repair as install-ready. Before production-lane integration, prove actual Windows recording/stop/focus/capture on a disposable non-destructive patient and quantify CPU/RAM/disk impact, dropped frames, sensitive-content boundaries, crash/failure handling, and unchanged v0.4.5 LKG. No automatic capture is authorized by this addendum.

**Download Manager:** Existing source candidates on Grandpa historically include `Program.cs`, `DownloadEngine.cs`, `DownloadQueue.cs`, `DownloadHistory.cs`, `PreviewService.cs`, `AdvancedMediaAdapter.cs`. The historical v1.7 and v2.0 DEV receipts are not current runtime proof; Option C v2.0 Windows build-road admission was **ORANGE / HOLD** on 2026-10-10. Qualify a read-only source/hash inventory, isolated v2.0 baseline compilation, actual Windows downloads including normal/slow/partial/unknown-length/cancel/failure cases, no auto-execution, correct queue/history, protected destinations and repeatable SHA-256 read-back. Specifically, a URL downloader **is not** a secure paired phone↔PC transfer engine; no such capability can be claimed from this source.

**Infrastructure:** Do not rely on retired Grandma phone/Termux relay. Do not use RDC, unrestricted remote shell, PowerShell policy bypass, paid subscriptions, public-source exposure, generic internet port openings or security weakening. No change to Supabase Factory F1 deployment, Worker #002 polling, or credentials is authorized. The optional local tooling must not create ongoing Supabase load.

## D. Application to parallel product lanes

- **Material Factory:** one application with integrated Gecko and Chameleon. Android API 36 RC1 compilation/signer/structural proof exists, but real phone install/functional QA and commercial acceptance are distinct pending gates. Windows Observer is applicable only when Material Factory's Windows EXE is being tested on a qualifying Windows host. Download Manager can assist only with authorized artifact retrieval; do not interfere with APK signing or source protection.
- **PocketHelm:** an independent named product candidate. It may investigate reuse of Observer capture/logging and Download Manager queue/history/preview under isolated, separately approved source interfaces, but neither is a ready-made PocketHelm product module. The secure Android↔Windows direct transport and complete job-return proof still need to be built and tested.
- **Other GPOS lines:** selected only when their exact scope calls for these capabilities, without background polling or mandatory participant overhead.

## E. First qualification experiments — not yet fired

**OBS-001:** On an authorized isolated Windows test application, start capture, record one bounded interaction, stop, inspect playback/log timestamps, compute file hashes, induce one harmless focus disruption, measure overhead and compare observer output with actual visible behaviour. Preserve Watchtower v0.4.5 LKG. If approved native execution lane unavailable, **HOLD**.

**DLM-001:** Retrieve one harmless test file with an independently known SHA-256 to a new fenced disposable folder; verify reported bytes, progress, cancellation, history and read-back hash. Then simulate interruption/retry under approved fixture. No production-source path as destination; never execute the result. If v2.0 build/run unavailable, **HOLD**.

**Combined assessment:** Compare with existing factory receipts and direct tooling; retain optional integration only if demonstrably better in evidence coverage or human time without harmful CPU/storage/quota cost. Record real metrics rather than forecasts.

## F. Execution / verification receipt

- P0 source/currentness examination: **FIRED** — existing master CURRENT read, Barrymore role addendum read, Watchtower 2026-10-14 HOLD and Download Manager source/build gate compared.
- Owner procedural chain change: **FIRED upon durable save/read-back of this addendum** (do not assert before verification).
- Observer runtime instrumentation: **NOT FIRED / HOLD qualification**.
- Download Manager factory ingress: **NOT FIRED / HOLD qualification**.
- Factory code/services/schedules/security/roles changed: **NO**.
- Protected prior Master CURRENT and LKGs: **UNCHANGED**.
- No new numbered stage, new final gate, new subscription or background process.

**GPOS position:** 🟢 Adopt the two optional instruments as role routing. 🟣 Actual integration and product claims remain at evidence and Owner gates.

**DM independent position:** 🟢 Agree; Observer first for visual QA value; Download Manager second after isolated Windows build and ingress proof. Neither can presently be called production-integrated.

**Crew reality:** Jerry/Souffleur check semantics, Marusya logs continuity, Dobby/Gertruda handle source/provenance and Bone Smuggler assesses reuse as review methods; no separate autonomous worker activation or background execution is claimed.

## 🦴 BONE WATCH / MINING FINDINGS

Candidate reuse: on-demand observer evidence and approved artifact-ingress interfaces can serve multiple products without mandatory always-on machinery. Requires natural production evidence and dedupe appraisal. No new Bone ID or XP awarded.
