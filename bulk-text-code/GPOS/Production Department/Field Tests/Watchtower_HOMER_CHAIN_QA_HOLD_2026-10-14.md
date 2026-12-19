# GPOS WATCHTOWER — HOMER / PRODUCTION CHAIN QA CHECKPOINT
Date: 2026-10-14
Classification: SOURCE-ONLY / NOT WINDOWS QUALIFIED / NOT INSTALLABLE / SPIKE HOLD

## Mission Control A01/P0 — owner intention and boundaries
Owner: Taste the actual Windows installer batch before handing over any EXE. Use the current production chain and characters selectively. NO RDC / NO POWERSHELL / NO COST / NO TOUCHING GRANDPA. Protect manually adopted, hash-verified Watchtower v0.4.5 and recordings. Existing application pinning makes arbitrary updater swapping forbidden.

## Exact failure and surgical delta
Owner on native Windows after approving v0.4.5 -> v0.4.6 observed: `cannot open parent for exit wait: The parameter is incorrect`.
Late OpenProcess(pid) after Watchtower exit is a race. In isolated source only:
- cmd/watchtower/main_windows.go: duplicate a real inheritable handle to current process before spawning installer; narrow handle access to SYNCHRONIZE | PROCESS_QUERY_LIMITED_INFORMATION; pass it using syscall.SysProcAttr.AdditionalInheritedHandles.
- cmd/watchtower-installer/main_windows.go: check GetProcessId of inherited handle against original PID, then WaitForSingleObject; don't reopen process using PID.
- cmd/watchtower-installer/handoff_windows_test.go: add compiled-only native test for fast parent exit and incorrect PID.
No changed recorded/engine modules: internal/capturelog, focusguard, frameclock, mediacore, mjpegavi, raster, storage. Source comparison reports exactly three changed/new paths above.

## Independent QA results actually executed here
- `go test ./... -count=1`: PASS (10 packages).
- `go test -race ./... -count=1`: PASS (10 packages).
- `GOOS=windows GOARCH=amd64 go vet ./...`: PASS.
- Native Win64 app and helper cross-compiled: PASS as PE candidates, NOT executed.
- Windows native Go test compiled: PASS, NOT executed.
- Independent structural checks: minimal access flags present, inherited handle passed, PID verified, bounded 30-second exit wait, no late OpenProcess, fail-closed handle error: PASS as *static checks*.
- Byte comparison of seven existing recording modules to v0.4.6 source baseline: UNCHANGED.
- Actual Win10 runtime fast-exit handling: NOT RUN.
- Actual isolated Win10 upgrade/rollback: NOT RUN.
- Actual Grandpa video retest: NOT RUN and NOT requested as first experiment.

## Selected production-chain slice: method/effect receipt
- Mission Control, T08, Gertruda: provenance and least privilege; recovered correct v0.4.6 source, preserved original.
- Jenny + technical road: confined patch to Windows handoff rather than rebuilding recorder.
- NDT Guy + Jerry: traced shutdown race and challenged fragile native timing.
- Tom: limited inherited process handle rights (source change).
- Dobby: repeated package tests/cross-compilation, no Windows runtime claim.
- Team Karren: reconciled exactly three source deltas and zero capture engine changes; no release artifacts.
- Farnsworth / QA-of-QA: identified mismatch between compiled Windows test and *executed* Windows test.
- Homer / TASTE THE BATCH: runtime Windows tasting UNFIRED — no authorized native runner verified.
- Spike: HOLD — **do not distribute as install-ready**.
- Ned / Kirill / Mayya review lenses: don't hand Owner a fourth broken installer to serve as the first test; respect CMD-only preference and protect existing state. These are representative review methods, not independent people.
- Marusya: source-only QA packet and exact blocker, not superseding Grandpa v0.4.5.
- Souffleur/Floor Polish: wording/final handoff scrubbed to avoid "Windows verified" and repeating manual checks; no autonomous worker fired.
- Release Pack: N/A, shipment prohibited; full creative production line not applicable to technical handoff repair.

## Hard block / Reopen criteria
1. Acquire an **approved isolated Windows 10/11 native test execution lane** (not Grandpa's installed Watchtower, not unrelated private project). No such lane has been verified. A clean dedicated private Windows CI project/workflow may be considered with distinct Owner authorization and cost policy, but not provisioned.
2. Run the *compiled* native handle test and delayed-exit, invalid-handle, missing-process, timeout tests; preserve logs with command, Windows environment and exit status.
3. In a disposable Windows folder, execute upgrade/install, v0.4.6 launch receipt, forced failed-start rollback, metadata/backup preservation, strict hash/provenance checks. Test negative cases.
4. Respect the v0.4.5 pinned updater checksum; qualify migration separately. Passing an isolated new-patch test does not retroactively patch existing v0.4.5.
5. Professor Farnsworth independently reviews test adequacy, Homer tests actual output, Spike authorizes release only with supported proof.

## CREW FIRED / MARUSYA DELTA / BONE WATCH
Crew effects above are review lenses executed by the assistant with tools; NOT independent agents, nor real platform workers. No GUI installer delivered.
MARUSYA: Existing Grandpa v0.4.5 remains unchanged; source-only candidate newer, but HOLD; no authorized Windows runner; exact next mission qualify isolated Windows-native test road.
BONE: A passing cross-compiled Windows test is only a compile check; it must never be reported as a functional pass. Inherited handles should have minimal rights; source verification is not installation proof.
