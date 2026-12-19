# GPOS — OwlGuard Molecular Enrichment LAB01 / CURRENT

**Date:** 2026-12-05 Toronto  
**Home:** `/GPOS/Projects/Micrathene/S07RecoveryIntake/`  
**Status:** additive experimental checkpoint; not a replacement for OwlGuard LAB12 A03 and not a production promotion.

## Owner direction and scope

Owner said GO to begin enriching OwlGuard with useful GPOS molecules. This GO is applied to source recovery, donor comparison, disposable host-side experiments, and evidence packaging. It does **not** authorize a native Android build, signing, installation, device test, field activation, automatic update, enforcement, release, or changes to the protected installed browser.

Keep the original installed browser/LKG, signer, data, Silver Owl appearance, working audio/radio, downloads, TLS/navigation/security behavior, user/site exceptions, Shield OFF behavior, and original A03 source unchanged.

## Current recipient source

Latest recovered OwlGuard field-candidate source is LAB12 A03, not LAB11:

- `OwlGuard-LAB12-A03-Field-Source.zip`
- 1,385,812 bytes
- SHA-256 `a68919123617f1887bcf9284bdc8084296dd7420c085b219a030795c8d92dbb1`

A03 is source-only, unbaked and uninstalled. Its field cosmetic policy and new-window trial remain separate, default-OFF candidate behavior. The molecular experiment did not change `MainActivity`, manifest, permissions, media service, artwork or UI.

## Completed molecular experiment

**Artifact:** `OwlGuard-Molecular-LAB01-Combined-Candidate.zip`  
**Archive SHA-256:** `63249e25cb8fd8fb7da5e6b7bb05f7dc963150f5255be8392b75f3505eb926d1`

The package is an additive disposable candidate assembled from the exact A03 source subset. It contains source, replay script, tests, pinned list assets, evidence and SHA manifest. It contains no compiled classes or APK.

### Molecule 1 — DRONE B01 direct evaluator

- Reused the previously qualified direct shadow evaluator against the exact A03 recipient classes.
- Checks applicable page exceptions before parsing the resource URL.
- Uses existing parsed indexes and existing rule matching; adds no new rules, no verdict cache, no network fetch and no enforcement.
- The donor's `Counter.java` was lab-only instrumentation with a static mutable counter. It was deliberately excluded from the runtime candidate; clean runtime code uses `URI.create` directly.
- The candidate is wired only into `OwlGuardSubsystem.evaluate`; existing `ShadowSession` and browser adapter continue through the same public shadow boundary.

### Molecule 2 — Fairies / LF01 verified stage plus streaming parser

- A03 already contains the Java port of LF01's bounded stream/hash intake in `VerifiedInputStage`.
- Candidate preserves exact external SHA-256 pins, size caps, bounded streaming copy, exclusive staged-file creation and file sync.
- The verified stage becomes an internal package-private capability. `prepareVerified(stage)` parses directly from the private staged files instead of re-reading full list byte arrays, copying them into a second temporary directory and materializing every line with `Files.readAllLines`.
- `OwlGuard`, `PageExceptionGate` and `ContextGate` now consume UTF-8 lines through `BufferedReader`; ordering, line numbers, conditional depth and decisions were preserved on the tested corpus.
- The public `prepare(Path, pins...)` contract remains available. The private stage cannot be loaded after close; close is idempotent and retains cleanup retry if deletion fails.
- Trust assumption: the stage files remain inside the app's private staging directory and are not mutated by hostile same-process code between successful pin verification and parsing. This is not a malicious-local-writer guarantee.

## Actual evidence

JDK host compilation with `javac --release 8` succeeded. Only JDK source/target-8 obsolescence warnings were emitted.

- Clean DRONE vs original `ContextGate` path: **114,668/114,668 decision parity**.
- Existing subsystem suite: **38 assertions PASS**, including 10,000 concurrent reads and 500 snapshot swaps.
- Browser shadow adapter: **24 assertions PASS**.
- Verified-stage differential: **14 assertions PASS**.
- `ShadowSession`: **14 assertions PASS** for owner scope, 1-in-8 sampling, site exceptions, main-frame exclusion, STOP, late-loader epoch rejection and no raw URL in the report.
- A03 cosmetic policy: **32 assertions PASS**.
- A03 mock DOM: **42 assertions PASS**; not WebView rendering or a live website.
- Full `replay.sh` replay completed successfully.

Five fresh JVM runs per variant on the same host with `-Xmx128m`, pinned list inputs, private stage copy/hash, load and four representative decisions:

| Measure | Original A03 path | Combined candidate | Difference |
|---|---:|---:|---:|
| Median wall time | 0.77 s | 0.58 s | 24.7% lower |
| Median measured stage/load time | 631 ms | 483 ms | 23.5% lower |
| Median maximum RSS | 138,108 KiB | 131,608 KiB | 4.7% lower |

These are host JVM measurements. Wall time includes JVM startup; RSS is noisy and includes the JVM. No Android/S9/S20 FE RAM, battery, thermal, native runtime or live browsing claim follows. Seven Percent Golden Rule is not a numeric target.

## Donor pool appraisal

| Donor / method | Disposition for OwlGuard |
|---|---|
| DRONE B01 direct evaluator | **Included in disposable candidate; host parity passed.** |
| DRONE B02 A exact-page token | Promising on stable pages; no native tab/document/session binding yet. Keep test-only. |
| DRONE B02 B/C fused resource buckets | Parity passed in donor tests; C retained about 8.35 MiB additional host heap across 60,042 buckets. Do not adopt by default. |
| DRONE B08 adaptive thresholds 2/4/8 | No universal winner across changing/mixed/stable workloads. Park. |
| OwlGuard LAB10/11 generation-bound snapshots, stale-publish refusal and rollback | **KEEP.** Already present; do not duplicate. |
| Fairies LAB06 / LF01 bounded validation, evidence, archive, delivery and restore | **KEEP and selectively reuse.** Do not copy the whole Go runtime. |
| Diagnostic Basket, POIROT / 9 Rabbits Case, DFR, Pumpkin | Advisory/QA methods: smallest discriminating probe, contradiction checks, bounded stage trace, no unchanged retry. Not resident runtime agents. |
| BENDER / Download Manager typed job identity | Future update-job lifecycle candidate only; no automatic OwlGuard updater exists. |
| Visual Doctor / Artificial Eye / UI Forge / Material Factory | Future controlled cosmetic-layout QA; keep heavyweight tooling factory-side. |
| Retro-game selective update and scheduling | Hypotheses only until exact game mechanisms and recipient benefit are recovered and tested. |
| Ant Farm communication patterns | Not imported; no demonstrated need in this local shadow evaluator. |

## Exact change boundary

Only five existing A03 Java files differ in the candidate: `ContextGate.java`, `OwlGuard.java`, `OwlGuardSubsystem.java`, `PageExceptionGate.java`, and `VerifiedInputStage.java`. One clean `Drone.java` is added. All other A03 Java files included in the package are byte-identical to A03. Original source and donor archives remain unchanged.

## Verdict and next action

- **GPOS OPINION — GREEN:** two compatible molecules have been qualified together in a disposable host candidate; original behavior and authority gates remain intact.
- **DM OPINION — GREEN/YELLOW:** agree with the combination and measured host result. Candidate is worth preserving, but evidence is same-author host evidence, not independent QA or Android field qualification.
- **ORANGE:** filtering completeness remains materially limited by unsupported exception/context semantics and absence of mature reference-engine parity.
- **PURPLE:** native bake, signing, installation, live enforcement, automatic updates and release remain Owner-gated.

Next smallest useful action: independent Donkey/Farnsworth review of this exact candidate and its negative cases. After that, qualify DRONE B02 A-only page-token reuse against a recipient-bound session/document identity and actual workload distribution. Do not import B/C or adaptive thresholds by default.

## CREW FIRED — concrete effects

- **Jenny:** kept the change at the existing shadow API boundary; no public API or browser-host redesign.
- **Gadget:** proposed and qualified the compatible DRONE + LF01/Fairy combination rather than importing a whole engine.
- **Luigi:** isolated the duplicate hash/copy/whole-file parsing seam in the verified-input handoff.
- **Jerry:** caught the donor's static lab `Counter` instrumentation and prevented it entering the runtime candidate.
- **Gertruda:** recovered and checked exact recipient/donor archive lineage and shared-file hashes.
- **Dobby:** preserved originals and worked only in disposable copies.
- **Farnsworth:** meta-check found that current tests are same-author, not independent QA; that limitation is retained explicitly.
- **Tom:** no credentials, cookies or raw URL logging added; no new blocking authority.
- **Marusya:** this checkpoint and the candidate archive preserve the additive current state and exact re-entry point.

Marge/design crew: N/A; no visual redesign. No independent character execution is claimed.

## 🦴 BONE WATCH / MINING FINDINGS

1. A verified private staging object can act as a bounded handoff capability so a recipient does not need to re-hash and re-copy the same immutable inputs, provided the private-stage assumption is explicit and preserved.
2. An evaluator donor should be transplanted without its test-only global instrumentation; the counter is useful in the bench, not in runtime.
3. Page-context reuse and fused indexes have workload/memory trade-offs; parity alone is not enough to promote them.

Candidate reusable findings only; no Bone or XP awarded.
