# GPOS Download Manager v2.0 — Option C
## Build Admission / Mission Control Checkpoint — 2026-10-10

**Mission:** Continue the existing Windows Download Manager production line; no new factory, no Android substitute, no Watchtower/Diablo mixing.
**Owner:** Approved Option C and ordered continuation.
**Current disposition:** **ORANGE — BUILD ROAD DEGRADED / PURPLE — HOLD actual compilation pending qualified source/build access**.
**Work performed in this checkpoint:** read-only source/road evidence reconciliation, live F1 admission check, existing visual-baseline SHA-256 verification. No Windows/remote machine files changed; no executable created.

## 1. Owner-frozen design — verified locally (four out of four)

| Approved artifact | Bytes | SHA-256 | Check |
|---|---:|---|---|
| `GPOS_Download_Manager_v2_Option_C_DESKTOP_PREVIEW.png` | 574678 | `e87ef41163853d7155d6e21ce19d5b148d34b3be59a6b12b65de60f4709eedcd` | MATCH |
| `GPOS_Download_Manager_v2_Option_C_PHONE_REVIEW.png` | 459068 | `5f19e4b5e494805ad8cd1baf3be4696398d885e3559456024b8c2acf856930ed` | MATCH |
| `GPOS_Download_Manager_v2_Option_C_DESIGN_PREVIEW.html` | 20499 | `0ee8aa73ede6e7c8db07b6cbf20a8dbaa66d8dd4c6062a73b3863f38d0349692` | MATCH |
| `GPOS_Download_Manager_v2_Option_C_Production_Work_Package.md` | 17016 | `0f96fb1eecc5ca5bbf5d7a1f28a7f4e231decb88977850a6b6eef6e7d9d95342` | MATCH |

The freeze records and visual specimens reside in `/GPOS/Production Department/Field Tests/GPOS Download Manager/`. Matching frozen **design** hashes are not source hashes or Windows build proof.

## 2. Live Supabase read-only F1 observations

Read from the connected **GPOS Grandma Relay** project, tables `factory_f1_v06_bridge_config`, `factory_f1_v06_allowed_intents` and `factory_f1_workers` via SQL SELECT only.

- `factory_f1_v06_bridge_config`: `bridge_id=primary`, `credential_verified=false`, `enabled=false`, `verified_at=null`; row `updated_at=2026-10-05T14:23:01.468965+00:00`.
- Registered allowed intents: `PING` (credential qualification); `GPOS_CHA_F1_BREWERY_START`, `_STATUS`, `_PREVIEW`. No Windows Download Manager source inventory or build intent in this live list.
- `worker-002-action-v06`: heartbeat recorded `2026-10-10T04:00:18.999509+00:00`, declared capabilities CHA/local/lifecycle, **not proof of Windows build capability**.
- `worker-001-grandpa`: listed offline with last heartbeat `2026-10-04T20:30:02.601+00:00`. This is the F1 registry state, not an assertion about physical PC power state.
- No Download Manager-named jobs were returned from the F1 job table query.

**Interlock:** Do not bypass the disabled bridge, weaken credential checks, submit arbitrary commands, or treat a heartbeat as execution authorization.

## 3. Source and build identity

Previously observed in the dedicated Download Manager chat on Windows:
- Original project family: native C# WinForms app, WPF media preview component; original source at `C:\GPOS\Projects\STANDALONE\GPOS Download Manager\src`.
- Sources: `Program.cs`, `DownloadEngine.cs`, `DownloadQueue.cs`, `DownloadHistory.cs`, `PreviewService.cs`, `AdvancedMediaAdapter.cs`.
- Prior `build_v16\build_v2.cmd` uses .NET Framework 4 `csc.exe` and an outdated pre-migration absolute working directory. It outputs to `build_v16`, the original build folder. **Do not run unchanged.**
- `DownloadQueue.cs` and `DownloadHistory.cs` contain `System.Web.Script.Serialization`; check `System.Web.Extensions.dll` compiler reference. This is a source-level compatibility check, not a proved compiler failure.
- Old v1.7 sealed receipt (56/56 historically); v2.0 DEV historical checkpoint (60/60 historically). No repeat regression run during this checkpoint.
- Previously inspected historical binary paths returned not found; does not establish deletion elsewhere.

**Not yet captured:** full immutable current source tree snapshot, SHA-256 source manifest, exact current Windows compiler/assembly availability, isolated original-source baseline build, runtime proof.

## 4. Existing road selection / qualification

- **F1 / Grandma 5G:** HOLD for this job: bridge authentication disabled; only named CHA/PING intents live.
- **PPF:** Android cloud route historically proven; Windows desktop `.exe` build and source transport not demonstrated. Do not substitute proof.
- **Remote Desktop Commander:** no fallback to the earlier prohibited RDC production road absent explicit new Owner authorization and a bounded need. No RDC call made during this continuation.
- **Current ChatGPT execution workspace:** frozen previews available, but original C# project snapshot absent; `dotnet`, `mono`, `mcs`, `csc`, `msbuild`, Wine and MinGW-w64 compiler absent from PATH at time of inspection. Consequently cannot compile or genuinely Windows-runtime-test the original project here.
- **GitHub connector:** accessible repositories found are unrelated; no Download Manager repo identified. No private-source upload or new repository/publication authorized or performed.

## 5. Exact next permitted route

1. Restore/qualify the **existing** F1 authentication road using its preserved bounded PING proof without policy bypass, then admit a **Download Manager-specific read-only source inventory/export** action only within the existing GPOS bridge architecture (owner gate for any security/intent modification).
2. Copy the verified six-source snapshot and compiler reference manifest to an isolated candidate area through that authorized road; SHA-256 every file and retain original source untouched.
3. First compile unchanged v2.0 baseline into a **new** versioned candidate directory with corrected current source references and independently qualified .NET Framework references. Verify PE/CLR identity; do not overwrite `build_v16`.
4. Only after the baseline actually compiles and launches on representative Windows: implement Owner-frozen Option C visual transplant. Every visible control maps to a real handler. Real active-transfer pause, speed and ETA remain **UNIMPLEMENTED/UNVERIFIED** unless separately proved.
5. Run functionality, cancellation, output hash, queue/history, permission/security, resize/DPI and fault regression; independently test the actual Windows executable under Homer TASTE THE BATCH.
6. Team Karren → Farnsworth → Spike PASS/RESTRICT/HOLD → release pack → Marusya CURRENT checkpoint → Bone Watch. Do not claim Windows-ready until launch and transfer proof.

## 6. Grandma temporary pacemaker

Job's previously specified 8 milestone denominator is unchanged. **0/8 build milestones fully verified** (source+road identification milestone requires actual source SHA-256 manifest). **Pacemaker DISARMED / work slice HOLD**, not ACTIVE or fictitious percentage. Design freeze integrity proof is separately 4/4 MATCH, not overall build progress.

## 7. Material crew effects

- **Ray:** historical F1 status superseded by today's direct bridge admission facts, still HOLD.
- **Gertruda:** original source/LKG identity not discarded; no invented replacement application.
- **Jenny/Mario:** Windows compile path and source transport must be independently qualified; old absolute working directory and `System.Web.Extensions` remain compiler preflight issues.
- **Jerry:** prevent confusing Android qualification, a UI prototype, F1 heartbeat, and actual Windows executable proof.
- **Tom/Ned:** no credential bypass, admin requirement, risky workaround, public-source upload, or manual Owner CMD carousel.
- **Dobby:** exact preview design hash comparisons 4/4 MATCH; no source hash claim.
- **Marusya:** preserve this bounded checkpoint without overwriting CURRENT until a versioned write road is verified.

## 8. Two opinions

**GPOS:** ORANGE for build road; PURPLE actual build HOLD until admitted source transport and isolated compiler access. Frozen Owner design GREEN.
**DM:** Agree. Reusing qualified machinery is valuable, but shipping a recreated/untested `.exe` would violate the Owner's actual product and release requirements.

## 9. Bone Watch

**Candidate:** Distinguish three independent readiness claims: *frozen appearance integrity*, *source/build-road admission*, and *actual executable runtime acceptance*. A successful asset hash or worker heartbeat proves neither of the latter two. No new Bone/XP claimed.
