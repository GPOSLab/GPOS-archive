# GPOS / TOOL006 — SHARED DISPATCH BRIDGE01 — Grandpa import failure and FIX02

**Date:** 2026-11-10, America/Toronto. **Home:** `/GPOS/Tool Room/TOOL-006 Mission Control`. **Status:** 🟠 original launcher failed on Grandpa; 🟢 FIX02 launch technique locally qualified using isolated interpreter; 🟡 actual FIX02 Grandpa field proof pending. Existing Owner HOLD and protected GPOS scope unchanged.

## Owner observation
Screenshot of Grandpa `D:\GPOS\Temp\AI_Core_Lab01\GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01`: original one-click launcher ran copied original `gpos_tool006_frontdoor_slice03.py`, then raised `ModuleNotFoundError: No module named 'gpos_tool006_link_slice02'` on line 22. Launcher caught failure and reported `STATUS: HOLD`. The failed field execution did not demonstrate shared dispatcher, Qwen or Mario worker. The user followed supplied directions; this is a GPOS qualification flaw.

## Evidence and diagnosis
- Verified `gpos_tool006_link_slice02.py` IS PRESENT next to the front door inside the delivered 5,415,057-byte `GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01_2026-11-10.zip` (94 members), and in the sealed pre-delivery source tree. This is NOT a missing-file-in-ZIP defect.
- Original front door prepended `CATCHER_ROOT` to `sys.path` but not its own `ROOT` before importing `gpos_tool006_link_slice02`.
- Grandpa's Python distribution is Windows `Python313-embed` (isolated `._pth` module path behavior). Earlier local tests used ordinary Python interpreter with script directory implicitly importable, which did not test the delivery runtime.
- Reproduced the exact ModuleNotFoundError with Python `-I` against the sealed front door and observed the adjacent module is present.

## FIX02 (no source modification)
Additive external 2,091-byte Windows launcher `GPOS_TOOL006_SHARED_BRIDGE_FIX02_READONLY.cmd` (SHA-256 `13b0e973bcfa09f8b5ced4f180a8c6ab0954eb9a9941b198d4fa7973b8fe2dc1`). It targets the specific existing Grandpa extraction folder, checks the existing embedded Python/front door/Slice02 module/receipt folder and no existing universe receipt, and launches the ORIGINAL copied front door through `Python313-embed -I -c '...sys.path.insert(...);runpy.run_path(...)'`. The only path adjustment is in process memory at startup; no installed source, original ZIP, worker, project, model, DB, permissions or package content is modified. No RDC. Runs from Downloads without moving into the extracted folder. Only if its expected fixed locations exist; otherwise HOLD. Preserves first receipt.

## Verification completed in disposable host lab
- Before FIX02, replicated the exception in isolated interpreter.
- After FIX02-equivalent invocation, read-only NDT source/crew preview executed and wrote isolated receipt; `METHOD_EXECUTED=0` (correct).
- After FIX02-equivalent invocation, `universe --gpos-execute-readonly` ran copied original TOOL006 front door → shared dispatcher → original Ant Farm → Mario worker with two *mock localhost Qwen replies*, saved bounded receipt with `verified_method_count=1`, `local_qwen_calls=2`, `HOLD_UNPROVEN_ACTION` and `native_tool006_chat_ingress_connected=false`.
- Second identical call refused before contacting the model: `HOLD_RECEIPT_EXISTS`, two Qwen calls total; copied front door SHA unchanged (`adb9a1acee83c405730378a1ff44d2a6f6767d995503c42abe6c2136a7ec02d9`).
- Tests used Linux CPython `-I` to reproduce the isolated import semantics; **not a real Windows embedded Python execution test**. Actual Windows `cmd.exe` launch and Grandpa Qwen response still pending.

## CURRENT status and exact next action
**Owner:** leave previous HOLD window, package, JOIN02-JOIN05, prior receipts and originals untouched. Download the single FIX02 launcher; next step can be one double-click from Downloads while Grandpa's local Qwen server is running. Photograph outcome; do not rerun, even if HOLD. No additional ZIP or protected edit.

**Jerry:** Earlier 12/12 ordinary-Python tests did not exercise the Windows embedded runtime, so the prior broad `ready for Grandpa` claim was premature. Qualify the real launcher/isolated mode for future deliveries, not just code/library hash tests. No one-character-per-ZIP regressions.

**Marusya:** Original field attempt **FAIL/SAFE HOLD (import)**, not success; missing-module-packaging hypothesis superseded by path-isolation diagnosis. FIX02 local pass, Grandpa unresolved. No native authenticated ChatGPT ingress, current full Barrel, full agent execution, learning or release proven.

**Bone Watch:** reusable candidate `Test the deployed interpreter's import path and actual launcher before delivery; embedded Python may omit script directory`. Dedupe/appraise in existing Bone machinery; no XP awarded.
