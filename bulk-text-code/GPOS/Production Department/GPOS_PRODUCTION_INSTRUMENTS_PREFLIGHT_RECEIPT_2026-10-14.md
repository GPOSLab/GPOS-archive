# GPOS PRODUCTION DEPARTMENT — Observer + Download Manager Qualification Checkpoint

**Date:** 2026-10-14 (Owner-local)  
**Parent routing record:** `GPOS_PRODUCTION_CYCLE_OBSERVER_DOWNLOAD_MANAGER_DELTA_2026-10-14.md`  
**Scope:** read-only archive inspection and isolated offline Go build/tests only.  
**Owner intent:** continue the approved optional-instrument admission; **not** authorization to touch Grandpa, start capture, install apps or change the 15-stage factory.  
**Disposition:** 🟢 Source preflight successful with one packaging warning; 🟡 Observer candidate; 🟠 Download Manager source unavailable; 🟣 native-Windows production integration HOLD.

## 1. Evidence taken this pass

| Package | ZIP CRC | Source manifest | SHA-256 (whole archive) |
|---|---|---|---|
| `GPOS_WATCHTOWER_v0.4.5_INSTALLER_SOURCE_AND_QA.zip` | PASS (65 entries) | 63 hashes MATCH | `eefeb2dc446c40ef19f53a70396db5207bad9234cd631ceeac881d92ad418ad2` |
| `GPOS_WATCHTOWER_v0.4.6_SOURCE_AND_QA.zip` | PASS (72 entries) | 71 hashes MATCH | `cc750cbb3771405459a217a19462fc85334b23dfce401ddb267628a8cc0f2fd2` |
| `Download_Manager_v2_SAFE_SOURCE_HANDOFF_NO_RDC.zip` | PASS (3 entries) | 2 hashes MATCH | `e302be37ddb88bedb8c9a17bf1d2b06dfdb775adfff95ddd4ee1cadb75b2c981` |

**Packaging warning:** Watchtower v0.4.5 has one ZIP member outside the manifest: `docs/GPOS_INSTALLER_QA_RECEIPT_2026-10-13.md`. Its manifest-listed 63 entries match; the additional document is **not** manifest-authenticated. Watchtower v0.4.6 has 71 manifest-checked entries and no unlisted members. Download Manager handoff has two manifest-checked files and no unlisted member besides the manifest itself.

## 2. Offline code checks — actually executed

| Source | Unit tests | Race tests | `go vet` | Windows x64 cross-build |
|---|---|---|---|---|
| Watchtower v0.4.5 | PASS | PASS | PASS | App PASS, installer PASS |
| Watchtower v0.4.6 | PASS | PASS | PASS | App PASS, installer PASS |

- Environment: Linux amd64, Go 1.23.2; tests were run in isolated copies with `GOPROXY=off`, `GOSUMDB=off`, `GOTOOLCHAIN=local`.  
- Commands per source: `go test ./... -count=1`, `go test -race ./... -count=1`, `go vet ./...`.  
- Windows cross-build per source: `GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build -trimpath -ldflags '-H=windowsgui'` for `./cmd/watchtower` and `./cmd/watchtower-installer`.  
- Cross-build outputs were test-only and remain outside protected source directories. **They must NOT be treated as install-ready or distributed to Grandpa.**  
- All six test/vet commands and four cross-build commands completed with exit code 0 in this test environment. Command logs/sha results are captured in the accompanying JSON report.

## 3. Download Manager disposition

- Retrieved `Download_Manager_v2_SAFE_SOURCE_HANDOFF_NO_RDC.zip` contains only the CMD exporter, README and manifest; **none of the six original C# source files** are present.  
- Manifest metadata explicitly says `windows_gui_or_compiler_tested=false`.  
- Therefore the kit's package integrity PASS is NOT a Download Manager engine/build/transfer qualification.  
- No Grandpa/Windows action, PowerShell invocation, network transfer, source export or automatic task was performed. DLM-001 remains HOLD until its actual engine source can be obtained through an authorized road and a clean Windows test lane.

## 4. Observer disposition

- Source checks support reuse consideration for capture, focusguard, storage, session logs, evidence/upgrade internals, not field-ready production integration.  
- This pass did not execute OBS-001: real Windows launch, video/screenshot capture, focus change, stop, playback, CPU/RAM/disk monitoring, privacy masking, or crash handling.  
- The newer 2026-10-14 Watchtower process-exit handle repair was **not** part of the recovered v0.4.6 ZIP tested here. It still needs independent native-Windows tests.  
- Owner-protected Grandpa Watchtower v0.4.5 and LKG remain untouched.

## 5. Production chain receipt

| Stage/instrument | FIRED / HOLD / N-A | Actual observed outcome |
|---|---|---|
| P0 / source & cellar | FIRED | Existing packages identified and inspected in isolated scratch copies |
| Dobby source/integrity QA | FIRED | ZIP CRC + manifest checks; v0.4.5 unlisted-file discrepancy disclosed |
| Jenny technical QA | FIRED | Six native Linux Go test/vet commands and four Windows-target cross-builds passed |
| Observer actual Windows capture | HOLD | No native Windows runner/test performed |
| Download Manager production ingress | HOLD | Original C# source absent from recovered helper kit |
| Barrymore ongoing monitoring | N-A | No live production observation started |
| Homer actual native Windows batch tasting | HOLD | No native Windows app run/recording/upgrade performed |
| Team Karren record reconciliation | FIRED | Source/test proofs separated from target-machine/runtime claims |
| Spike release gate | HOLD | No release-ready artifact claimed |
| Marusya versioned checkpoint | FIRED upon saved/read-back confirmation | Existing master and LKG remain unchanged |

## 6. Next smallest authorized work

1. Observer: recover newest *exact* isolated process-handle-repair source; qualify an approved disposable Windows 10/11 native test environment **without touching installed v0.4.5**, then execute OBS-001. Do not deploy an altered updater over the pinned helper.  
2. Download Manager: obtain a verified immutable six-source C# snapshot and actual Windows compiler preflight via qualified non-RDC transport. Test isolated baseline first; DLM-001 only when compilable.  
3. If both tools independently qualify, test one **opt-in** factory application scenario, measuring evidence completeness, CPU/RAM/storage, added time, failures and duplicate logging. Retain only measurable benefits.  
4. No new cloud polling, subscriptions, authorizations, auto-updates, or additional production stages by this checkpoint.

## Two opinions

**GPOS:** Proceed with Observer source-slice assessment; keep Windows activation on HOLD and Download Manager at source-recovery gate.  
**DM:** Agree. Offline pass alone cannot justify hooking either program into the live factory. Use a disposable Windows smoke-test as the next proof and report precise native evidence.

**Jerry/Souffleur:** Do not call cross-compiled source “Windows-tested.” **Marusya:** preserve owner decisions, original 15-stage chain, LKG, timestamps and diff. **Dobby/Gertruda/Bone Smuggler:** source archaeology, integrity, reuse finding; no autonomous sub-agent asserted.

## 🦴 BONE WATCH / MINING FINDINGS

Candidate: manifest-completeness check in addition to per-file hash validation catches unlisted payloads even when all declared hashes match. Proven in a real Watchtower source archive here. No Bone ID or XP awarded.
