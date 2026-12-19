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
