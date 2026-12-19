# UFO — UNIVERSAL FORGE ODAPTER — v0.1 CURRENT

**Date:** 2026-10-03
**Status:** 🟢 LKG / CONTRACT QUALIFIED 13/13 / PHONE-VISIBLE
**Project:** UFO — Universal Forge Odapter
**Version:** v0.1.0

## PURPOSE
UFO is the lightweight old-TV-style odapter box between GPOS visual/build machines. It is plumbing, not a creative tool and not new authority.

Canonical route:
**MACHINE-SPECIFIC PLUG → UFO UNIVERSAL FORGE CONTRACT → MACHINE-SPECIFIC OUTPUT ADAPTER**

Current first assembly line:
**CHA → UFO ← Blue Dragon / Icon Maker; UI Forge → UFO → Android build plan → existing APK Builder / PPF road.**

## CURRENT PORTS
- `cha.artwork@1`
- `blue-dragon.icon-pack@1`
- `ui-forge.ui-package@1`
- output: `apk-builder.android-project@1`
- active profile: `showcase-android@1`

## VERIFIED UFO v0.1 CONTRACT
Grandma qualification returned **13/13 PASS**:
1. valid CHA plug accepted;
2. valid Blue Dragon plug accepted;
3. valid UI Forge plug accepted;
4. unknown port rejected;
5. wrong contract version rejected;
6. malformed SHA-256 rejected;
7. absolute artifact path rejected;
8. path traversal rejected;
9. duplicate artifact ID rejected;
10. missing producer provenance rejected;
11. missing required workshop port rejected;
12. complete bundle emitted an Android build plan;
13. assembly identity remained deterministic across plug ordering.

Marker: `UFA_V0_1_13_OF_13_GREEN`

Deterministic assembly SHA-256:
`58a08b7a5890cb2a3ae6a930f7aaf5463a22dca5fe5378e8dfc5e1e517cc0dbb`

## PHONE HOMES
Private working source:
`$HOME/GPOS/Projects/STANDALONE/Universal Forge Adapter/v0.1/`

Owner-visible mirror:
`Internal storage/GPOS/Projects/STANDALONE/Universal Forge Adapter/v0.1/`

Evidence:
- `EVIDENCE/UFA_V0_1_ANDROID_PLAN.json`
- `EVIDENCE/UFA_V0_1_QUALIFICATION.txt`

## RUNTIME / ENVIRONMENT BOUNDARY
Grandma does not currently have Node. Node was deliberately **not installed** merely for this project. The universal contract was qualified through the existing Gradle/Groovy runtime. JavaScript adapter/CLI files are candidate portable implementations and are not claimed Node-runtime-proven on Grandma.

## V0.1 BOUNDARY
UFO currently validates contracts, provenance, artifact hashes/paths, required ports and emits a deterministic Android **PLAN_ONLY** handoff. It does not yet copy real producer artifacts into an APK Builder tree, invoke APK Builder, invent business logic, create artwork, design icons, or design UI.

## NEXT EXACT ACTION
Use UFO on the first real showcase Android application with exact real hashes/artifacts from:
- CHA,
- Blue Dragon / Icon Maker,
- UI Forge.

That real integration becomes the field patient for v0.2. Add/alter ports only when actual project needs prove the requirement.

## BACKWARD-COMPATIBILITY LOCK
Human-facing project name is now **UFO — Universal Forge Odapter**. The already-qualified wire/protocol identifier `gpos.ufa/0.1`, evidence marker `UFA_V0_1_13_OF_13_GREEN`, existing folder names, and v0.1 artifact paths are intentionally preserved so the first LKG remains byte/protocol compatible. Future protocol renaming must be earned by a real versioned migration, never by silently rewriting v0.1.

## ROLLBACK / LKG
Preserve v0.1 contract and port registry as first LKG before any v0.2 schema or adapter change.

## CREW EFFECTS
- Gertruda: found the pre-existing 7%GR Adapter Contract so UFA reused anti-bloat/plumbing principles instead of creating duplicate adapter doctrine.
- Jerry: caught the runtime assumption that Grandma had Node.
- Dobby: preserved exact project/evidence paths and visible mirror.
- NDT Guy: kept contract proof separate from language/runtime proof and from actual APK materialization.
- Chef: held v0.1 to four ports and PLAN_ONLY output; no GUI or orchestration empire.
- Marusya: this CURRENT file is the durable v0.1 handoff.

## BONE WATCH
Reusable finding: **Universal integration should standardize the plug contract first, not force every machine onto the same runtime.** Producer runtimes may differ; the connection contract must remain portable, versioned, fail-closed and evidence-bearing.
