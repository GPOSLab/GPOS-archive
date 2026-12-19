# GPOS Production Department — Instruments Integration Lab v0.1

**Local date:** October 14, 2026 (America/Toronto).  
**Authority:** Owner: "Let's continue build here and prove)".  
**Scope:** Isolated sandbox only; unchanged master Production Cycle, Grandpa, live Watchtower, Download Manager and Material Factory.

## Exact implemented slice

Recovered Watchtower v0.4.6 `internal/capturelog` and `internal/focusguard` functions are called by additive Go package `internal/productionprobe`, which creates a **synthetic** window observation and real event/PNG evidence. The new `ReceiveLocal` adapter only permits literal `127.0.0.1` HTTP, fences its output, verifies SHA-256, enforces a size bound and fails closed on overwrites, redirects and cancellation. It is an **independent harness**, not a transplanted Download Manager implementation. A Linux executable exercised the full transfer of the actual generated session files, then independently revalidated the received session.

## Test summary (executed)

- **13 / 13 PASS:** 13 Go tests, including integration round-trip, expected failures and actual loopback HTTP retrieval. `go test ./internal/productionprobe -count=1 -v`.
- **Full regression PASS:** Original Watchtower packages plus productionprobe, `go test ./... -count=1`.
- **Full race suite PASS:** `go test -race ./... -count=1`.
- **go vet PASS:** `go vet ./...`.
- **Linux executable PASS:** ELF x86-64 ran; generated session, log + two PNGs; loopback transfer of **3 files**, each SHA verified; resulting session passed validation.
- **Independent check PASS:** Separate Python reader checked **71 / 71 original source manifest entries unchanged**, 3 transferred file identities/hashes, 2 PNG decode checks, exact six-event sequence, and presence of one stop and focus lost/recovered events.
- **Win64 cross-compile PASS:** `GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build` yielded PE32+ console candidate; Windows execution **NOT RUN**.

## Test cases (13)

1. TestWatchtowerGenuineCapturelogAndFocusguard — PASS
2. TestObserverTamperingRejected — PASS
3. TestObserverMissingStopRejected — PASS
4. TestIngressRealLoopbackDownload — PASS
5. TestIngressMismatchNoDestination — PASS
6. TestIngressNoOverwrite — PASS
7. TestIngressOversizedRejected — PASS
8. TestIngressTraversalDenied — PASS
9. TestIngressExternalNetworkDenied — PASS
10. TestIngressRedirectDenied — PASS
11. TestIngressCancelDenied — PASS
12. TestIngressSlowDeadline — PASS
13. TestWatchtowerEvidenceRoundTripViaLocalIngress — PASS

## Binary proof

- Linux binary SHA256: `ee0ddaadd951bf5bf087b4803f0fd1aba374400c4d01275e95342bb1215be442` (executed Linux).
- Windows x64 candidate SHA256: `f5579b06ac62c7366122f6d6c60a44061b0ef126b67502ade5aa28ba43bc3c6a` (**cross-built only**).
- E2E JSON SHA256: `5b9d0bdf9cf392d291492574fec8f3be045198980c1115f2e1d771ebb883a699`.

## Real limitations and required gates

- **Observer runtime HOLD:** No genuine Windows pixels, native capture, focus-switching or Windows installer upgrade/rollback test. Watchtower v0.4.5 remains last known installed version; the newer handle/upgrade fix has not been native-Windows verified.
- **Download Manager runtime HOLD:** The original 6 C# source files and actual Download Manager v2.0 functional engine were not recovered; it has not run. This experiment proves only an *interface contract* for safe artifact ingress, not integration with the original downloader.
- **Production attachment HOLD:** No live GPOS Factory, F1, Supabase, device pairing, Material Factory build or PocketHelm app was changed.
- **No cloud cost:** no paid services or remote APIs used by the test. This is source-level local-only proof, not an OS-wide network trace.

## Crew / production-chain receipt

**P0 / Gertruda / Dobby — FIRED:** verified original archive lineage and independently checked unchanged 71-entry Watchtower manifest.  
**Jenny / Mario — FIRED:** added standalone bounded probe package, reused actual Watchtower APIs, connected a local-only ingress adapter.  
**Jerry / NDT / Team Karren — FIRED as methods:** 13 adversarial and ordinary tests, log reconciliation, checksum and output inspection.  
**Homer — FIRED for Linux synthetic executable only; native Windows taste HOLD.**  
**Barrymore — N-A:** no autonomous watcher or recurring process fired.  
**Farnsworth / Spike — HOLD commercial/native runtime release**; cannot infer platform qualification from cross-compile.  
**Marusya — checkpoint:** retain production-cycle addendum and isolated test receipt; no changes to master CURRENT or project LKG.

## Two opinions

**GPOS:** 🟢 Accept the **sandbox integration contract** as proven. 🟡 Observer and 🟠 original Download Manager remain field-qualification candidates; 🟣 release HOLD.  
**DM:** Agree. The coupled test is genuinely useful and detects corrupt or unsafe evidence, but the real improvement in production speed/quality must be measured on a disposable Windows test and then in a narrow authorized production slice.

## 🦴 BONE WATCH / MINING FINDINGS

Candidate — immutable evidence handoff: an Observer writes hashes, bounded local ingress transfers corresponding files, and an independent checker validates received artifacts with no overwrite. This is real synthetic end-to-end proof; production benefit unmeasured. No new Bone ID/XP.
