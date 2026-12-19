# GPOS Universal APK Builder 1.0 — Candidate Source-Intake Socket

**Classification:** working *read-only build admission* component of the proposed
**upgrade to original Grandma APK Builder v0.99**. Not a new APK compiler,
fully built v1.0, signable package, standalone factory, app, or authorization.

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
