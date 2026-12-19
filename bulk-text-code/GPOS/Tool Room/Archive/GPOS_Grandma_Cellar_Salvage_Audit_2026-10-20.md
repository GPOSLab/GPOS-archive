# GPOS — PREVIOUS GRANDMA CELLAR / SALVAGE AUDIT

**Date:** 2026-10-20, America/Toronto (evidence rechecked through 2026-10-21 UTC)
**Owner mission:** Check what GPOS invented for its previous Grandma before using other builders/tools, and identify inventions whose source, backups, runtime proof, or integration were not properly preserved for future reference.
**Authority:** Read-only research and isolated/disposable testing only. This **is a supplementary evidence receipt, not a new CURRENT, source restoration, release approval, new tool or production system.**
**Changes to operational GPOS:** None. No phone, Grandpa remote session, CI dispatch, signing, cloud database, paid service, deployment, or existing user file mutation.

## Overall assessment

**RECOVERED AND VERIFIED:** Multiple source/test packages survive outside old Grandma, as does the historical Doomsday kit. A genuine fresh Source Ferry test ran 23/23 PASS. Fairies source/QA package and original Windows candidate EXE independently match documented saved SHA-256. The Photo Organizer source, including its integrity-checking/hashing modules and tests, also survives—but a fresh test run exposed a reproducibility/test-oracle defect (3/4). No source rewrite was performed.

**DOCUMENTED BUT NOT YET RECOVERED/REQUALIFIED:** Original APK Builder Core v0.99 implementation and dependencies, Pocket Inspector exact source/rebuild road, the Owner-recalled original picture/file truth checker identity, old Grandma's phone-only components, complete original release signing chain, and the current working state of local Grandpa copies. The fact these were not independently recovered in *this check* does not prove they are lost.

**GREATEST RISK:** A cloud copy of the large October 13 critical-core backup exists, but a tested off-device restore remains unproven; the GPOS own-tools-first selection mechanism and automatic test/crew dispatch also have documented failures. **Do not replace these with new systems: prove and reconnect existing mechanisms.**

## 1. Independent tests / preservation receipts from this audit

| Exact artifact | Observed test/evidence | Boundary |
|---|---|---|
| `/GPOS/Doomsday Survival Kits/GPOS_Doomsday_Survival_Kit_v1.1_2026-09-10.zip` | 11,334,279 bytes; SHA256 `bf8300be2125cab29d7183bdbfcbbc4954a572f55a98c5230f5b2ac36687760f`; recorded `.sha256` MATCH; 68 ZIP entries; full ZIP CRC PASS | Sept 10 historical handbook/baseline collection, not full Oct 13 phone or tool-source backup; no APK Builder/File Checker filename evidence in its 68 members |
| `/GPOS/Tool Room/GPOS Source Ferry/GPOS_Source_Ferry_v0.1_RC1.zip` | SHA256 `de838710d4cfd1946272beeaf59de3d1cd77c3d8bb17472d7e024b33b53983c7`; 9 ZIP members; CRC PASS; extracted original unit tests **23/23 PASS** in Python 3.13.5, disposable workspace | Real no-dependency source allowlist / manifest snapshot worker. Windows field proof and KeyGen-specific integration not proven |
| `/GPOS/Tool Room/TOOL-001 Protected Image Composer/GPOS_TOOL_001_PROTECTED_IMAGE_COMPOSER_v0.1.zip` | SHA256 `fbc127dcb683f337f8af1ba0cf652618ffa79348735a3ce7a63478cabb0fdd69`; four ZIP members incl. protected-image HTML implementation; CRC PASS | Protected pixel equality is **not** proof that an arbitrary file is authentic or of an image's original origin. Not confirmed the Owner's original 'File Checker' |
| `/GPOS/Tool Room/TOOL-002 Android Readiness Inspector/TOOL002_ANDROID_READINESS_INSPECTOR_v1.5.zip` | SHA256 `60890a8a6a89804c2529695ee07b5ef6c20182690985a694d911a7a29fd70dba`; four ZIP members incl. actual `.ps1` script and `.bat` wrapper; CRC PASS | Existence/source intact; native target runtime and universal Android readiness remain unproven |
| `/GPOS/Tool Room/GPOS Fairies/GPOS_Fairies_v0.2_RC1_SOURCE_AND_FACTORY_QA.zip` | SHA256 `a7b3a480dbc2272286b383034f8fa7e1fcb9ac684080d4e52a7e29017262885d`; 20 entries, original Go code/tests and legacy Source Ferry implementation; CRC PASS; exact hash matches its saved artifact-hash manifest | Source and build candidate recovered; Windows real launch/UI acceptance remains HOLD |
| `/GPOS/Tool Room/GPOS Fairies/GPOS_Fairies_v0.2_RC1_WINDOWS_CANDIDATE.exe` | 5,900,800 bytes, `MZ` PE header; SHA256 `d893d6ffa6599cb0ec8afc67011b438cd8a23849d6ac352b068b9a02e845af85` matches saved artifact-hash manifest | Not an installed/runtime-approved release |
| Root Library `GPOS_Photo_Organizer_Sacrificial_Lamb_v0_1.zip` | 21,330 bytes; SHA256 `8217ebb1a248e2292f1dc30c723cf0e47ce99bc6d9b213ade4e3029e42df0f4d`; 19 entries with Python modules scanner, hashing, planner, GUI, tests; CRC PASS; fresh tests **3/4 PASS, 1 FAIL** | Historic BUILD_STATUS recorded 4/4. On Python 3.13.5 + Pillow 12.3.0, the test `test_planner_holds_duplicate_risk` wrongly assumed a specific duplicate filename would be held. Actual recommendation may pick the other byte-identical image in a tie; one duplicate is still held and the original ZIP/source are untouched. Deterministic tie-break and test contract require qualification. No real-owner library test |
| Root Library `Material_Workshop_v0.1.0_GRANDMA_APK_BUILDER_HANDOFF_NOT_APK.zip` | 7,196,699 bytes; SHA256 `74b91748f052bdd9ec4057e88bb1c3e8dbfb7c9c8fa9a107a51bc6c15c6a5d3a`; 106 entries incl. Android Gradle project and build-handoff documentation; CRC PASS | Preserves a former route to Grandma APK Builder. It does **not** contain/qualify the builder executable or constitute an APK itself |

All above tests ran locally against copied/disposable artifacts; no ZIP member was treated as a trusted installed app. Full CRC and external SHA checks are not substitutes for runtime or completeness proof.

## 2. October 13 critical-core cloud backup: actual versus claimed

Existing **Dropbox** folder `/GPOS Doomsday/` has three separate files, metadata independently fetched on this date:
- `GPOS_CRITICAL_CORE_20261013_012210.zip`, 143,684,522 bytes (server modified 2026-10-13 UTC);
- `GPOS_CRITICAL_CORE_20261013_012210.zip.sha256.txt`, recorded SHA256 `87805401a235ea38b11bcfa4f3bb38b33ce8ac7f44b554dd0485434f2f7176d5`;
- `GPOS_CRITICAL_CORE_20261013_012210.report.txt`, file count 1,786; total raw source bytes 237,327,986; ZIP bytes 143,684,522; excluded 378 files and 16 folders; original local member-vs-source hashes verified.

**Important stale-state correction:** The October 13 report itself says `CLOUD STATUS: NOT UPLOADED`; the ZIP **is currently visible in Dropbox**, so that line reflects its creation time, not present existence.

**Still HOLD:** Independent *downloaded cloud bytes* SHA256 and ZIP-entry inventory/restore test. Library materialization failed with `Dropbox file materialize failed`, and Dropbox refused a temporary direct-download link (`NOT_ALLOWED`); no bypass attempted. Cannot assert that the ZIP includes exact APK Builder sources, original File Checker, protected signing-key material, old phone-only directories, or a complete usable restore. The backup report explicitly excluded credentials and caches by name/type and warns filters may not catch every embedded secret. **Do not broadly extract/upload/share the archive until its scope and security are reviewed.** No new Dropbox or Google Drive storage was consumed by this audit.

Older independent `/GPOS/Doomsday Survival Kits/` September 10 kit is validated as above; its smaller contents cannot substitute for the October 13 critical-core backup.

## 3. Existing original inventions: use/qualification ledger

Legend: **PROVEN-BOUNDED** = actual specific test or historic real usage; **SOURCE-FOUND** = implementation recovered/archived but no current device acceptance; **DOCUMENTED** = procedural/system design exists; **NOT RECOVERED** = exact executable or source not independently found in accessible records (not necessarily lost); **HOLD** = needed safety/currentness gate open.

### Speed and economy
- **GPOS APK Builder Core 0.99** — PROVEN-BOUNDED historically on old Grandma for Media Player / Test Finger APKs; exact executable/source/toolchain **NOT RECOVERED from inspected accessible standalone artifacts**. Historical path `~/GPOS/Builder/APKBuilder/bin/gpos-apk-build.sh`. Do not infer it cannot survive inside the unread large backup, on Grandpa, or in a different repo/branch.
- **PPF Pocket Pockin' Finger** — SOURCE-FOUND (`/GPOS/PPF/ppf.py`) and prior bounded cloud APK/Node build proof; GPOS-built orchestration, although previous Android build profiles used **Gradle underneath**. Not a separate independent Android compiler.
- **Smarter + Faster Pass (Oct 1)** — DOCUMENTED `GPOS_SMARTER_FASTER_PASS_CURRENT_2026-10-01.md`: HOT RESUME, freshness leases, FAST lane/deep lane, scope limiter, reuse before expensive road, tool-call batching, maximum two unproductive retries, truthful progress heartbeat. Source instructions saved; consistent natural-use/latency benchmarking not established.
- **Five Core Parts + Performance Tune** — DOCUMENTED `/GPOS/Jims Library/GPOS_INTERNAL_COMPUTER_MAP_FIVE_CORE_PARTS_v0.1.md`, `GPOS_PERFORMANCE_TUNE_INTEGRATED_v0.1.md`: minimal state, shortest qualified route, proportional verification. Neither represents five new apps.
- **Tool005 currentness; Tool006 dispatch; Tool007 salvage** — records/sockets exist, natural dispatch not universal. Currentness and small proofs should fire automatically per relevant job.

### Durability / source and recovery
- **Source Ferry v0.1 RC1** — source recovered, real hash/ZIP tests PASS now; suited for exact allowlisted source snapshots before remote assembly.
- **Source Fairy/Fairies Dwelling v0.2 RC1** — own Windows Go-source candidate and EXE preserved; offline proof and hash verified; Windows field acceptance HOLD; other Fairy roles not automatically independent running processes.
- **Original File Checker / picture-file truth checker** — **UNRESOLVED identity**. User remembers a distinctive early application for file/picture 'truthness' and integrity. TOOL001 and Photo Organizer contain related bounded mechanisms but **identity equivalence NOT PROVEN**. Do not rename, erase or substitute the original claim.
- **Photo Organizer** — original scanner/hash/planner source now recovered and proven present; review-only; false assumptions from historical 4/4 report caught in current 3/4 test; don't use to manipulate personal photos until requalified.
- **Pocket Inspector** — historical phone APK/metadata checks documented; current original source/device reachability not proven.
- **Doomsday / Source rollback backup** — original September 10 kit integrity green; October 13 Dropbox backup exists but cloud hash/restore HOLD; legacy `GPOS_SOURCE_ROLLBACK_20260930_151800` Grandpa-side location historically recorded but **not live-inspected in this audit**.
- **Shared updater / Grandma Supervisor & Relay** — historical source and authenticated handoff/receipt pattern documented; old `grandma-s20fe` identity is retired and must never be blindly reused, nor may old queued jobs be replayed into successor devices. Signer/package hash/Owner install gates mandatory.

### Reliability / assurance
- **TOOL002 Android Readiness Inspector** — script/archive recovered; its separate STATIC / BUILD / APK / INSTALL / DEVICE / FUNCTION proof layers must be used on KeyGen, even before native tool requalification.
- **Donkey Lab automatic routing** — Owner-approved October 16 procedural instruction, but no proven universal automation. New/changed artifacts require the smallest actual test, not only paperwork.
- **Farnsworth / independent QA / Spike** — independent challenge of test truth and release policy; an assistant's mutation test is not independent third-party QA.
- **Reliability Room / Shaun / TOOL003 Pumpkin** — source/records and bounded suites exist; cross-chat missed-trigger recovery and whole-tool qualification remain open. Older Night Sheep state may be stale; do not silently enable scheduling.
- **Watchtower Observer + Download Manager** — approved optional preflight/transport instruments; Windows runtime/upgrade and complete Download Manager source/current version not safely qualified in this audit. Do not make them ceremonial dependencies for cloud-only builds.
- **GPOS Central Pacemaker** — existing performance/resource optimization effort with October 16 database-timeout evidence; one-snapshot/other optimization is candidate and not proven production improvement. Avoid unsupervised Supabase changes or costly branches.
- **Reanimator / source archaeology, Bone Watch & Notebook** — documented/intact ideas and records, actual automatic capture and reuse must be distinguished from names on a roster.

## 4. Search reach / missing evidence

- Inspected original `/GPOS` Library root and relevant Tool Room/PPF/Production/Donkey folders. Recursive `/GPOS` Library listing enumerated **542 entries** over three pages in this audit; no independently verified standalone `GPOS APK Builder Core 0.99` source archive or File Checker under that obvious filename was established there.
- Extended general Library scan inspected **first 3,000 entries across 15 pages only** and uncovered Photo Organizer **source ZIP** and Material Workshop prior builder handoff ZIP. This is **not** a complete worldwide/account inventory: more pages remained. Recursive Google Drive/Dropbox mounts reported unsupported, so do not interpret negative search as definitive absence.
- Query-scoped `GPOSLab` GitHub code search on default branches for `GPOS_APK_BUILDER_CORE`, `gpos-apk-build.sh`, `GPOS File Checker`, `PhotoOrganizer`, `PocketInspector`, `GPOS_SOURCE_ROLLBACK_20260930_151800` returned no indexed matches; this does **not** cover all historical/private branch content, binary ZIPs or local Grandpa.
- Dropbox archival 143 MB file exists but direct cloud-byte materialization and temporary download were blocked. No alternative bypass pursued.
- No current access or examination of retired phone, Grandpa local filesystem, live Android installation, Windows GUI, production signer, paid cloud, secrets, or old device pairing was performed.

## 5. Correct next qualified actions, ranked

**P0 — Preserve original assets:** Keep the October 13 cloud backup unmodified. Later, through an authorized qualified read-only route, perform **independent downloaded SHA256, ZIP member inventory, and an isolated safe restore specimen**. Check embedded secret exposure before expanded copying. No phone/credential changes.

**P0 — Recover builder source:** Locate/version-pin `gpos-apk-build.sh`, its actual Android SDK dependencies and historical 0.99 runtime receipt in the surviving Grandpa protected `GPOS_SOURCE_ROLLBACK_20260930_151800` or the October 13 backup, if safely accessible. Do **not** claim '0.99 ready today' without source/current runnable proof.

**P1 — Resolve original checker identity:** Archaeology against old version/photo-checking discussions, archived source and named files. Keep TOOL001, Photo Organizer, Source Ferry and Pocket Inspector separate until exact origin is proven.

**P1 — Correct the Photo Organizer test proof:** In an isolated candidate (not its archived original), confirm deterministic tie-break / recommended duplicate and fix over-specific path expectation; obtain real read-only photo library proof later with separate consent.

**P1 — KeyGen builder-road qualification:** Current KeyGen Java/Android source, dependencies (Bouncy Castle, AndroidX core/documentfile), API35 compile, minSdk28, variants/SAF tests -> check own APK Builder 0.99 and PPF first; only then choose Gradle/cloud tools by documented technical fit. Current release remains Owner HOLD, no new expensive Android9 CI, no permanent keys/signing/install.

**P2 — Reliability integration without new buildings:** Use TOOL005+TOOL006+Donkey+Farnsworth+Marusya/Bone Watch on the next real authorized work item; record FIRED effect, actual proof, missing edges, time saved/avoided retries. Do not create TOOL008, competing Test Lab, new memory database, updater, backup provider, or scheduled agent merely for audit completeness.

## 6. Fact check / owner's established rule

**OWN TOOLS FIRST**, but qualify the exact **capability/socket**, not its label. Standard Java, Android SDK, libraries or Gradle may be legitimate dependencies under a GPOS-controlled build system. A GPOS build wrapper around Gradle is GPOS-owned orchestration, **not** a fully self-developed Android compiler. External road chosen only with a concrete, documented gap, cost/safety implications, and an exit/rollback option.

`OWNER JOB → TOOL005 CURRENTNESS / CELLAR → EXISTING INVENTION INVENTORY → QUALIFIED SOCKET COMPARISON → SMALLEST OWN ROAD → DONKEY EVIDENCE → INDEPENDENT QA → OWNER GATES → MARUSYA DELTA → BONE WATCH`.

**Audit result:** Partial but substantive. Existing inventions/source and independently checked archives recovered; unresolved original-source and restore gaps explicitly retained. No original code, GPOS CURRENT, release policy, backups, phones, or credentials changed.
