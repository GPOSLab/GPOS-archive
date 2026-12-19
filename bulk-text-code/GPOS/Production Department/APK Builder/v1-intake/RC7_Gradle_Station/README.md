# GPOS Universal APK Builder 1.0 — Candidate Source-Intake Socket

**Classification:** working *read-only build admission* component of the proposed
**upgrade to original Grandma APK Builder v0.99**. Not a new APK compiler,
fully built v1.0, signable package, standalone factory, app, or authorization.

## RC5 — bounded **passive host preflight** (2026-10-21)

RC5 adds `rc5_host_preflight.py` as a **non-executing inspector**, not a
compiler, execution engine, CI workflow or build permit. It re-runs the
existing RC4 `manual_build_ticket.review` against the actual staged, private,
source-hashed six-file R&R specimen using the **original** Source Ferry before
looking for offline file metadata of JDK 17+, Gradle 8.9, Android platform 34,
and Build Tools 34.0.0. This is metadata presence only; a forged all-present
mock host still returns `HOLD_BUILD_APPROVAL_REQUIRED`, never `build_authorized`.
It does not run `java`, `gradle --version`, compilers, installers, network or PPF
`build`. Credentials, signer, device operations and paid CI are untouched.

The added `tests/test_rc5_host_preflight.py` exercises 20 adversarial/positive
cases, including source mutation, stale private stage, hidden keystore,
symlinked launcher, contradictory SDK roots and spoofed host metadata. The
original pinned Source Fairy + PPF `test` lane passes **131/131** on RC5.
Original v0.99 and earlier RC4 package/hashes are preserved separately; the
RC5 ZIP has its *own* SHA manifest, not an obsolete RC4 aggregate manifest.
The old RC4 candidate `.ppf.json` exposes **only inspect/test**. The actual
R&R staged `.ppf.json` has a build recipe but is **not execution authority**.

Only the Owner may authorize a new, disposable **debug-only R&R build** after
host and quota/provenance review; actual APK, TOOL002, device installation,
production signing and release require separate proof and approvals.

Existing roads reused:

- **Grandma APK Builder v0.99:** historically real APK builds; original engine
  source/executable has **not been recovered** on surviving accessible tools.
  A requested `legacy-v099` route therefore **HOLDs**, even for valid sources.
- **UFO v0.2:** upstream artifact transport; this intake only verifies hashes of
  an already materialized allowlisted UFO port. It does *not* copy or render.
- **PPF 0.1:** existing named-action execution: the included `.ppf.json` exposes
  only the `test` action, **not** `build`/`package`/`sign`/`install`.
- **TOOL002:** owns the Android evidence ladder STATIC→BUILD→APK→INSTALL→DEVICE.
  This component makes **only** a conservative read-only declaration check.

## What works here

`apk_intake.py` consumes a JSON work order with the exact versioned contract
`gpos.apkbuilder.intake/1`, pinned SHA-256 input files and explicit expected
Android source declarations. It emits deterministic receipts with separate
source identity, declared API/Java/AGP, direct dependency declarations and
variant checks. A material mismatch or unsafe input **fails closed**. Source
and UFO inputs are only READ; no build commands, SDK installs, Gradle, signing,
network, CI, credentials, source copying, or device changes are implemented.

Supported *declarative intake* in this candidate is **Groovy Android Gradle
source** (`gradle-groovy`). This is not a Gradle parser or dependency resolver:
complex/dynamic Gradle, Kotlin DSL, unreadable values, runtime Gradle model,
version catalogs, transitive libraries and packaging results must be separately
qualified. `legacy-v099` is a protected original-builder recovery HOLD.

### Example

From a working directory containing a checked-out project `my-app/` and a
work-order JSON `example.intake.json`:

```bash
python3 apk_intake.py --workspace /safe/isolated/workspace --spec example.intake.json
```

For optional proof output, use `--receipt /safe/evidence/new-receipt.json`;
the evidence directory must already exist, be **outside the workspace**, and
the filename must not exist. The program won't replace existing receipts.

Receipt decisions:

| Exit | Result | Meaning |
|---|---|---|
| 0 | `STATIC_ADMISSION_PASS_ONLY` | Pinned source + declared capabilities matched. **No APK.** |
| 3 | `HOLD_STATIC_SOURCE_MISMATCH` or `HOLD_ORIGINAL_V099_SOURCE` | Correct source or engine qualification missing. **No APK.** |
| 2 | `REJECT` | Unsafe path, mismatched hash, forbidden authority, bad schema, etc. **No APK.** |

### Regression and real-project proof

The local Donkey suite has **31 positive/negative tests**, including symlink,
traversal, altered source, unknown UFO port, invalid hash, unauthorized build,
release, invalid Gradle declarations, missing original v0.99 source and
idempotent receipt no-overwrite.

Three distinct REAL GPOS GitHub/library Gradle file sets are verified by
Git blob IDs (where applicable), pinned by SHA-256, and admitted as source
**STATIC ONLY**: Universal KeyGen `lab03Debug`; R&R File Rescuers `Debug`;
Material Workshop `Debug`. A fourth `legacy-v099` admission correctly HOLDs.
The 3+1 receipt summaries are kept in `qa/` (no application source/keys).

The local Python unit suite also runs through the **original existing GPOS
PPF** `.ppf.json` `test` named action. No CI or APK was launched for this slice.

## Next milestones — not authorized as automatic operations

1. Safely recover original `gpos-apk-build.sh` and v0.99 toolchain from a
   qualified, read-only recovery route (Grandpa rollback or protected Oct 13
   archive). Identify license/toolchain/assets without exposing secrets.
2. Pin an actual v0.99 adapter and qualify disposable Android 9/modern SDK
   compatibility, Java17, AndroidX/BC, resource/ABI packaging and flavor names.
3. Reuse existing UFO → PPF/qualified original APK Builder → TOOL002 → Donkey
   evidence/release pipeline. Only a separately authorized build may produce
   disposable-debug APK; real signer/phone install and release are separate gates.

**Never** infer a production signature, APK install, true Android runtime,
Gradle transitive availability or v0.99 recovery from a static green receipt.

## RC2 — REAL GPOS SOURCE FERRY HANDOFF (Oct 20 Toronto / Oct 21 UTC)

The previous 31/31 source-intake checks still work unchanged. RC2 connects the
read-only intake to the **actual previously invented GPOS Source Ferry v0.1 RC1**
instead of writing a second exporter. This does not implement APK compilation.

- `source_ferry_handoff.py` admits the exact pinned project, verifies the original
  Source Ferry **source SHA-256** before loading it, and feeds that original
  export engine ONLY pinned Gradle files, optional explicitly pinned Java/XML
  project files and approved UFO port input files. Original Source Ferry owns
  the allowlist, secret file-extension denial, symlink/path traversal limits,
  bounded ZIP export, member SHA checks and no-overwrite behavior.
- `qa/run_pinned_source_ferry_suite.py` is a fail-closed test entry point: absent
  or modified original Source Ferry means HOLD (PPF exit 2), **not skipped-pass**.
- The original PPF 0.1 named `inspect` action runs the basic 31/31 intake suite;
  `test` requires original Ferry and runs all 51/51 integrated tests. **Neither
  PPF action builds, signs, installs or uploads an APK.** The manifest only
  configures `inspect` and `test`, not `build`/`package`.

Recovery of ORIGINAL GPOS Source Ferry engine:

- Source ZIP: `GPOS_Source_Ferry_v0.1_RC1.zip` in existing GPOS Tool Room.
- ZIP SHA-256: `de838710d4cfd1946272beeaf59de3d1cd77c3d8bb17472d7e024b33b53983c7`.
- Unmodified `source_ferry.py` SHA-256:
  `9acf5ebcceb55c34ff5fc944fdaeca7d886e392b2a07d6b46f8a66baf989ecf8`.
- RC2 intentionally does **not** clone or modify the Source Ferry engine; obtain
  its verified source from the existing Tool Room package when running the
  integration lane. The original Source Ferry's own isolated 23/23 tests passed.

Example on a DISPOSABLE workstation with an already verified full project
source and pinned `workorder.json` inside a separate workspace:

```sh
# Core intake tests without Source Ferry:
python3 /path/to/existing/ppf.py --project /safe/apk-builder/v1-intake \
  --action inspect --manifest .ppf.json --receipt qa/core.json

# Full integration tests require the ORIGINAL SHA-pinned Source Ferry file:
export GPOS_SOURCE_FERRY_ORIGINAL=/verified/toolroom/source_ferry.py
python3 /path/to/existing/ppf.py --project /safe/apk-builder/v1-intake \
  --action test --manifest .ppf.json --receipt qa/integration.json

# Export actual pinned project bytes WITHOUT building an APK:
python3 source_ferry_handoff.py --workspace /safe/input-workspace \
  --spec workorder.json --original-source-ferry "$GPOS_SOURCE_FERRY_ORIGINAL" \
  --output-dir /safe/external-existing-evidence-dir \
  --receipt /safe/external-existing-evidence-dir/handoff.json
```

Never put the evidence export destination inside the source workspace. Build
output would need an entirely separate Owner-authorized action and engine.
The archive is a *verified snapshot of selected/pinned files*, not proof of
repo completeness unless independently compared with the exact branch tree.

**Real trial:** 3 distinct original GPOS project configurations admitted/exported
(3 files each) and **one complete six-file GitHub-branch source tree** for R&R
File Rescuers (all six Git blob identities matched the original repository).
Malformed/tampered ZIP, unauthorized build/release, missing original Ferry,
unsafe destinations and unrecovered APK Builder 0.99 were rejected. See the
versioned RC2 QA receipt for exact hashes and limitations.

**PROTECTION:** UFO v0.2 historically proved physical producer-artifact transport
on old Grandma; its current runnable implementation is not independently qualified.
RC2 does not claim to launch its former phone runtime. Optional `ufo_inputs`
uses pinned file bytes already delivered into a project, and must not be
misrepresented as live UFO automation. Source Ferry rejects `.apk`, signing
keys and other blocked extensions. Its name/path filter is not a guarantee
that every possible embedded credential in arbitrary source text is detected;
inspect inputs before external transmission. No project package is released.

## RC3 — VERIFIED SOURCE REASSEMBLY TO DISPOSABLE PPF WORKSPACE (Oct 21, 2026)

RC3 adds **`source_ferry_stage.py`**, a small receiver for the ORIGINAL
SHA-pinned Source Ferry v0.1 RC1 format. It **does not duplicate** the existing
export engine, APK compiler, PPF, UFO or TOOL002.

Given a previously verified Source Ferry snapshot, an exact project work order,
the original unchanged Source Ferry code and an existing separate staging parent:

- Verifies the ZIP using original `Source Ferry.verify` **before writing**.
- Requires source-to-workorder SHA-256 identity, Android manifest + Java source,
  full pinned Gradle files and an original existing `.ppf.json` build recipe.
- Checks a **debug-only, variant-matched** Gradle assembly command and APK path
  from the existing PPF manifest; **never executes it**.
- Writes all pinned files to a new private **disposable** workspace with no
  overwrites, then runs the **existing** `apk_intake.inspect` again against the
  reassembled project. Failure removes the disposable staging directory.
- Emits a bounded receipt with `build_executed=false`, `apk_generated=false`,
  `signing_performed=false` and a separate note that a verified snapshot is not
  proof of complete GitHub tree unless checked independently.

### Real project (not synthetic)

RC2's **R&R File Rescuers** full 6-file snapshot, SHA-256
`d4a02616daec1365ed86bfe347e21f7a3d13a7158ecda3053c0a1dff630899ec`,
was **restored and re-hashed** into a new workspace. Independent read-only GitHub
branch tree `gpos-mf-api36-lab` contains exactly 6 project blobs and all 6
rehydrated file Git-blob IDs matched. Existing `.ppf.json` includes only
`gradle :app:assembleDebug --no-daemon`, output
`app/build/outputs/apk/debug/app-debug.apk` — **reviewed as data, NEVER RUN**.

Original GPOS PPF ran all 78 regression tests **78/78 PASS** (51 prior + 27
RC3 cases). The original Source Ferry was SHA-pinned for the entire suite,
so missing Ferry is HOLD, not a test-skip GREEN. A deliberately tampered REAL
R&R archive is rejected, and direct `PPF --action build` on this candidate
fails `ACTION_NOT_CONFIGURED` (exit 2). No Android SDK, Gradle, CI, APK,
private phone, original v0.99 builder, production signer, updater or release.

### Safe manual source-staging example (not APK build)

```sh
export GPOS_SOURCE_FERRY_ORIGINAL=/verified/original/source_ferry.py
python3 source_ferry_stage.py \
  --source-snapshot /safe/rr-full-ferry.zip \
  --spec /safe/rr-full-workorder.json \
  --original-source-ferry "$GPOS_SOURCE_FERRY_ORIGINAL" \
  --stage-parent /scratch/existing-empty-parent \
  --receipt /evidence/existing-dir/brand-new-receipt.json
```

**HOLD gates:** Grandpa recovery, KeyGen signer, RC3 source reassembly to
production compiler, APK generation, phone install, Android runtime and release
are distinct admissions requiring separate evidence and Owner authority.

**RC3 evidence:** `qa/GPOS_APK_BUILDER_RC3_DISPOSABLE_RESTAGE_2026-10-21.md`.

## RC4 — original PPF manual debug-build approval ticket (Oct 21, 2026)

RC4 adds `manual_build_ticket.py`, a **read-only gate between RC3's disposable
source-restoration receipt and a future, separately Owner-authorized existing
PPF build**. This is one more narrow adapter on the **same universal APK Builder
line**, not another APK compiler, task scheduler or build department.

- Re-verifies the original SHA-pinned Source Ferry engine, the actual Ferry ZIP,
  all work-order input hashes, exact six-file staged source inventory, private
  staging path and the original `.ppf.json` **debug-only** recipe. Calls the
  existing `apk_intake.inspect` again; does not invent another Gradle parser.
- Emits a deterministic evidence-bound ticket labeled
  `HOLD_BUILD_APPROVAL_REQUIRED`, with the exact *reviewed, NOT EXECUTED* PPF
  `build` command, expected debug APK path, source fingerprint and source ZIP
  identity. The ticket does **not** authorize PPF, CI minutes, production signer,
  install, update or release. No command from a source PPF manifest is executed.
- Refuses forged/stale restoration receipts, altered Source Ferry code, changed
  source bytes, extra files (including signing keys), symlinks, missing files,
  unexpected build recipes, mismatched snapshots, insecure staging and forged
  authority claims. A new ticket receipt is created exclusively outside the
  reassembled project's disposable directory; no overwrites.
- The pinned field fixture is the **real six-file R&R File Rescuers** snapshot
  from RC3 (`GPOS_Universal_APK_Builder_RC3_Actual_RR_Restore_EVIDENCE_ONLY.zip`).
  `qa/run_pinned_source_ferry_suite.py` now requires BOTH the exact original
  Source Ferry code and the exact RC3 evidence archive (SHA-256
  `731882c795fdf529d2ffc1bf207a0c445b56fe1004e96e546c58bbe05af94fa5`)
  before running any integrated tests. Missing/altered tools and evidence
  **HOLD**, never silently skip into a false full-suite pass.

**Proof:** 78 prior + 33 new = **111/111 local test PASS**, executed through
original PPF v0.1; **6/6 real R&R GitHub blob identities rechecked**. Mutation
challenge (isolated copy only): disable one of two extra-file checks, tests
still pass because of defense in depth; disable both, suite fails as intended,
catching a mistakenly accepted extra file/hidden signing key.

### CLI — source inspection only; NEVER builds

```sh
export GPOS_SOURCE_FERRY_ORIGINAL=/safe/original/source_ferry.py
export GPOS_APK_BUILDER_RC3_EVIDENCE_ZIP=/safe/evidence/RC3-original-evidence.zip
python3 /safe/our/original/ppf.py --project /safe/apk-builder \
  --action test --manifest .ppf.json --receipt qa/rc4-tests.json

python3 manual_build_ticket.py \
  --stage-receipt /safe/evidence/rc3-stage-receipt.json \
  --spec /safe/evidence/workorder.json \
  --snapshot /safe/evidence/source-ferry-snapshot.zip \
  --original-source-ferry "$GPOS_SOURCE_FERRY_ORIGINAL" \
  --stage-parent /safe/disposable/staging-parent \
  --receipt /safe/separate-evidence/rc4-NEW-ticket.json
```

**HOLD:** Real APK compilation, APK bytes/signature/permissions, Android 9
emulator, Owner Galaxy S8, signing key custody and original v0.99 compatibility
remain unproven. In particular, this ticket is **not** a persistent build
approval: project state or project/code hashes changing after ticket creation
requires re-review, and the runtime/CI road needs an explicit new Owner gate.

## RC6 — Original PPF dispatch test, real R&R build held (2026-10-21)

RC6 uses the **existing pinned GPOS PPF** to execute a bounded `build` action on a disposable **non-Android marker fixture**. Ten additional Donkey tests qualify action routing, artifact hashes and failures; total **141/141 tests PASS via original PPF**. The real original R&R source was separately reverified 6/6 through the existing Source Ferry and RC4/RC5 review. Its Gradle debug-build command was *not executed* because Gradle and Android SDK tools were absent. The Owner's laptop is closed and off-limits: no Remote Desktop Commander, computer status check or computer access. No APK compiled, no CI, no keys, no install, no release. Existing `.ppf.json` still configures only `inspect` and `test` for the APK Builder; RC6 does **not** add a build authority to it. The test fixture's `build` action is not the Android application's build.

See `qa/GPOS_APK_BUILDER_RC6_ORIGINAL_PPF_DISPATCH_2026-10-21.md` and `qa/RC6_REAL_RR_HOST_HOLD.json`. Next: qualify a separate free disposable Android toolchain, preserve binary-source provenance and only then attempt the already-requested one-time R&R debug build via original PPF; retain separate signing, install, release and remote-device gates.

## RC7 — GPOS Gradle Station: official binaries only, source-only HOLD

**Status:** `RC7_OFFLINE_STATION_CODE_PROVEN_BINARIES_NOT_INSTALLED`.
This remains the SAME GPOS Universal APK Builder and existing original PPF.
RC7 adds `gradle_station.py`, an **offline** station verifier/stager, not a new
compiler or Gradle implementation. It does not contact devices, download,
execute Gradle, sign, compile, install or release an APK.

- R&R's genuine source pins AGP `8.7.3`; official compatibility baseline:
  Gradle `8.9`, JDK >=17, SDK platform `android-34`, Build Tools >=`34.0.0`.
- Official Gradle 8.9 binary-only distribution SHA-256:
  `d725d707bfabd4dfdc958c624003b3c80accc03f7037b5122c4b1d0ef15cecab`.
- Official Gradle 8.9 Wrapper JAR SHA-256:
  `498495120a03b9a6ab5d155f5de3c8f0d986a449153702fb80fc80e134484f17`.
- Official upstream checksum reference: https://gradle.org/release-checksums/
- The Gradle distribution could not be fetched by the disposable container
  (network DNS blocked), so NO Gradle/Wrapper binaries have been installed or run.
- `gradle_station.py inspect` checks candidate local asset hashes without
  executing the toolchain. `stage` only accepts verified assets into a **new**
  output directory beneath an opt-in disposable marker, and still returns a
  `build_permission=false` receipt. It never modifies R&R originals.
- The `gradle_wrapper.properties.reference` is a **reference only**; no fake
  `gradlew`, `gradlew.bat` or `gradle-wrapper.jar` has been generated. Genuine
  Wrapper scripts must come from Gradle's official `:wrapper` task later.
- Original R&R `.ppf.json` still invokes `gradle :app:assembleDebug --no-daemon`;
  do NOT retarget it until original build approval and genuine toolchain
  qualification on a disposable host. Neither a synthetic fixture nor an
  executable filename proves that an APK has been compiled.
- PPF original pinned at SHA-256
  `e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b`.
  Source Ferry source pinned at
  `9acf5ebcceb55c34ff5fc944fdaeca7d886e392b2a07d6b46f8a66baf989ecf8`.
- Donkey tested with the original PPF: `166/166` PASS including 25 RC7
  tests. An initial orchestration run failed one inherited RC6 test because
  the tester omitted the R&R snapshot environment variable; after correcting
  test setup, all 166 passed. Preserve that distinction; no code regression.
- Grandpa is closed; **no Remote Desktop Commander**, no remote access and no
  laptop status checks. No paid CI, installation, permanent signing or release.
- Protected Grandma original APK Builder v0.99 remains unchanged and separate.

**Next gate:** obtain authentic official binaries through an Owner-approved
no-cost delivery route and verify hashes; then independently qualify JDK, SDK,
Wrapper provenance and run policy. Only then consider one explicitly authorized
disposable R&R debug build via the original PPF. No automatic approval by RC7.
