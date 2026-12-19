# GPOS Universal APK Builder — RC2 actual own-tools physical handoff receipt

**Date:** Toronto Oct 20, 2026 / verified Oct 21 UTC.
**Owner:** GO — continue universal APK Builder, not KeyGen-only.
**Scope:** Read-only admitted Android sources → original Source Ferry ZIP export/verify. No compiler replacement, signed build, production code deployment, phone control or paid GitHub Actions.

## What actually ran

1. **Original Grandma source archeology / Ray+Gertruda:** Existing APK Builder Core **v0.99** had historical successful builds; exact original engine/portable SDK adapter still **NOT RECOVERED**. September 10 Doomsday ZIP inspected safely: 68 members, no v0.99 builder source. October 13 critical-core cloud ZIP still opaque (download/restore unavailable); protected Grandpa source rollback not accessed and RDC forbidden. Do not invent a v0.99 executable or falsely promote a substitute.
2. **Source Fairy + Dobby:** Recovered original **GPOS Source Ferry v0.1 RC1**, ZIP SHA256 `de838710d4cfd1946272beeaf59de3d1cd77c3d8bb17472d7e024b33b53983c7`; original Python bytes SHA256 `9acf5ebcceb55c34ff5fc944fdaeca7d886e392b2a07d6b46f8a66baf989ecf8`. Reran its original regression suite **23/23 PASS**, source unchanged. Original **GPOS PPF v0.1.0** SHA256 `e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b` actually executed the new test suite.
3. **New smallest legitimate socket:** `source_ferry_handoff.py` is a thin adapter *inside* the existing APK Builder candidate. It invokes exact hash-pinned original Source Ferry, not a new exporter. Requires `STATIC_ADMISSION_PASS_ONLY` from existing `apk_intake.py`. Enumerates only SHA-pinned Gradle/source files plus optional approved, SHA-pinned UFO **already materialized** assets. Original Ferry applies symlink/secret-name/path, size and no-overwrite checks and independently packages/verifies ZIP; new bridge compares ZIP members back to intake pins, rechecks source and records separate verified-source-only receipt. No Gradle, phone, network, build, install, sign, release or live UFO call.
4. **Existing PPF admission / Donkey:** `inspect` action ran the **31/31** existing core unit tests, exit **0**. `test` action, guarded by `qa/run_pinned_source_ferry_suite.py`, ran **51/51** including **20 original-engine integration tests**, exit **0**. Critically, missing `GPOS_SOURCE_FERRY_ORIGINAL` produced **HOLD / PPF exit 2**, not 31-pass / 20-skipped false green. Original Ferry source mutation and wrong SHA are rejected. No PPF `build`/`package` action configured.

## Actual independently pinned production specimens

- **KeyGen:** GitHub pinned `build.gradle`, `settings.gradle`, `app/build.gradle` from `gpos-keymaker-mf-signer-inspection-donkey-v01`; source Git blobs separately verified against local bytes. Source Ferry exported **3/3** matching entries, archive SHA256 **`5ad73b188e1533bc98714a2cc0db51d889f3bc52c81f434029bf0a617d2b5cde`**, **2,005** bytes. This is its exact *build definition snapshot*, not full KeyGen source nor Android execution.
- **R&R File Rescuers, minimal config:** pinned old `gpos-mf-api36-lab` source (Gradle 8.7.3, Java17, API34/min26); **3/3** config files ZIP SHA256 **`0ee40cdc6f7e164cdee205727f74bbbf50766d8accdafc0bbf7ff050f1864a6a`**, **1,391** bytes.
- **Material Workshop:** validated three original Gradle declaration files extracted from independently SHA-verified Oct10 original handoff (no dependency manager / builder program implied); **3/3** ZIP SHA256 **`caac2cfb60cdeaa1701636ceaafab955ad6a57072dcd7edbba6b13400ba7c5d9`**, **1,577** bytes.
- **R&R File Rescuers, COMPLETE recorded GitHub app tree:** GitHub `gpos-mf-api36-lab` tree inspection independently confirmed **exactly six tracked file blobs** under `rr-file-rescuers/`: `.ppf.json`, `app/build.gradle`, `app/src/main/AndroidManifest.xml`, `app/src/main/java/com/gpos/rrfilerescuers/MainActivity.java`, `build.gradle`, `settings.gradle`. Each copied file independently matched the exact Git blob SHA1. A new workorder pinned all SIX SHA256 values. Actual original Source Ferry snapshot verified **6/6**, ZIP SHA256 **`d4a02616daec1365ed86bfe347e21f7a3d13a7158ecda3053c0a1dff630899ec`**, **3,615** bytes. This shows whole recorded small Android source tree handoff, **not** an APK or proof Gradle compilation passes today. Historical R&R `.ppf.json` includes build-capable commands but was only stored as *bytes*, NEVER invoked in this task.
- **APK Builder 0.99 requested:** existing source intake returned **`HOLD_ORIGINAL_V099_SOURCE`**, bridge exit **2**, and **no ZIP or success receipt**. Historic v0.99 executable still unqualified.
- **Deliberate independent archive tampering:** corrupted a disposable copy of KeyGen source archive by adding data to `source/settings.gradle` without changing manifest. The original Source Ferry `verify` correctly rejected it with **`File size mismatch`**; original ZIP unchanged.

See `qa/RC2_REAL_SOURCE_FERRY_FIELD_RECEIPT.json` for four source fingerprints, exact receipt/ZIP checksums and source sizes. The four snapshots cover **15 total exported file instances**, including one complete six-file project and three separate three-file build configurations. Each is explicitly **source only**.

## Security and product truth

- **No CI runs launched**, no Android SDK/Gradle build, no paid runner, no APK compiled, no production signing key or certificates used, no real phone, Windows machine, Grandpa remote control or Supabase. No Google Drive upload.
- Source Ferry's filename/extension denylist does not prove arbitrary source text is free of embedded secrets. Only preselected, non-sensitive project configurations and one simple app skeleton were exported, all in a bounded disposable environment. Production source should be independently scanned/custodied before any external transport.
- Preserve existing UFO v0.2 historical physical handoff results as a **separate, current-run UNVERIFIED** capability. The synthetic UFO asset port bytes in Donkey tests do not prove v0.2's former phone runtime remains reachable.
- Original TOOL002 is a Windows read-only Inspector; **was not executed** here. Readiness ladder remains **STATIC → SOURCE ZIP → COMPILED → APK VERIFIED → INSTALLED → DEVICE/FUNCTION → RELEASE**. Exactly **SOURCE ZIP** level is newly qualified for these specimens.
- GPOS universal APK Builder **1.0 NOT RELEASED**. Original v0.99 source recovery and adapter acceptance HOLD. Both KeyGen and Universal Builder Owner signing/install/release gates unchanged.

## Reuse and next route

Existing source export and integrity machinery belongs to **GPOS Source Ferry**, not the APK Builder. PPF remains the job runner, UFO the historical physical asset connector, TOOL002 the Windows Android readiness inspector. This bridge is strictly an APK Builder input socket and is already useful to multiple unrelated GPOS Android projects.

**Next smallest engineering milestone:** verify a real disposable Android **APK compilation and packaging** through an Owner-approved qualified existing builder (original v0.99 when source recovered; otherwise PPF+Gradle with separate CI/quota approval), then use TOOL002/Donkey to verify identity, ABI, permission/signature and Android9 behavior. Do not rebrand source export as APK success.

**Crew method effects (not autonomous agents):** Gertruda/Ray — original and provenance; Dobby/Source Fairy — SHA256 and ZIP verification; Jerry — missing-original false-green prevented; Donkey/Test Fairy — 51/51; Farnsworth — mutated ZIP challenge; Spike/Tom — no signer/CI authority; Praporshchik — zero runner spend; Marusya — this durable receipt; Bone Smuggler/Chef — original Source Ferry reused, no duplicate source exporter or compiler.

**BONE WATCH:** A project becoming portable as SHA-verified source is a real milestone distinct from build, APK, install and function. Require full **original tool identity + original test suite + real production specimen + adversarial evidence** before GREEN at that layer.
