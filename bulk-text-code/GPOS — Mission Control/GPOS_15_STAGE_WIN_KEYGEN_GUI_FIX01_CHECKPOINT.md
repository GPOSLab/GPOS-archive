# GPOS WIN KEYGEN GUI FIX01 — current checkpoint (2026-11-14)

## 🍺 Pub English
The bartender stamped a test barrel but the counter froze twice. We repaired the UI-thread plumbing in a fresh disposable build. **This is a candidate repair**, not a proven Windows field fix. The old bar, key and update machine were not changed.

## Source and decision
- Owner GO: repair repeated Win32 v0.1 GUI freeze, not overwrite installed/protected state.
- Original source: `/mnt/data/GPOS_WIN_KEYGEN_SELF_PROOF_2026-11-14/source/`; original binary ZIP and field key remain untouched.
- New source: `source/cmd/keygen/main_windows.go` only significant change; other modules copied byte-identical.
- Owner-approved original V07 artwork copied unchanged. No Image Creator, RDC, Cloud, or new factory.

## Actual patch
- Lock Win32 window creation, its callback and GetMessage pump to one OS thread (`runtime.LockOSThread`).
- Key generate/sign/verify/preinstall operations run on background Go goroutines; result passed via channel + PostMessage to locked GUI thread.
- Disable actions during operation, show status and a 1-second `UI ALIVE` tick.
- Retain explicit Owner YES/NO install dialog, default NO, rollback and LKG helper; helper code unchanged.
- No original field-test key bundled. Fresh candidate folder; no automatic migration.

## Evidence tier
🟢 Linux Go unit and race tests passed; Windows x64 cross-build and vet passed.
🟢 Real signed update artifact QA: 8/8 checks incl wrong key, tamper catalog, tamper ZIP.
🟢 Original updater, custody module, helper and icon byte-identical to old receipt.
🟡 Actual Windows responsiveness beyond five minutes NOT YET TESTED.
🟣 Self-update/installation/cloud/permanent key gate remains Owner controlled.

## Next precise field test
1. Close old hung app, preserve old `WIN_KEYGEN_SELFTEST_ONLY` folder, particularly both private/public test files.
2. Extract *new* ZIP in a fresh location. Do not merge with prior folder.
3. Double-click `GUI_FIX01_DISPOSABLE_ONLY/WIN_KEYGEN_SELFTEST_ONLY/RUN_WIN_KEYGEN_SELFTEST.cmd`.
4. Watch the `UI ALIVE` tick advance for **six minutes** and use Window drag and VIEW INSTALL RECEIPT to check responsiveness.
5. If still responsive, click 1 to create test identity once and confirm tick keeps moving. Preserve the new folder. Screenshot window with tick and status (not key contents).
6. If frozen again, STOP; report failure; no repeated click loop. If responsive, proceed to signing/verify in next gate.

## Crew / continuity
Jenny/engineering: patch candidate. Mayya: real Windows field proof missing. Jerry: visible responsive signal, one-click launcher. Marusya: local checkpoint only, external durable home not updated. Dobby/Gertruda/Bone Smuggler: candidate Win32 thread-affinity+worker delivery pattern; no Bone or XP.

## GPOS OPINION 🟡 YELLOW
Specific architecture defects repaired in source; not enough to claim field PASS.

## DM OPINION 🟡 YELLOW
Agree. Six-minute field responsiveness test is the deciding gate.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate reusable native Win32 GUI rule: LockOSThread for window message pump, use workers for blocking operations, PostMessage completions back to UI thread, prove UI heartbeat under field operation. No Bone/XP awarded.
