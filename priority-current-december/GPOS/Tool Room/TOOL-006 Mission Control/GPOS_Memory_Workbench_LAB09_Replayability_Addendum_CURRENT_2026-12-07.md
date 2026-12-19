# CURRENT ADDENDUM — LAB09 replayability repair

**Date:** 2026-12-07 (America/Toronto)
**Home:** Existing `/GPOS/Tool Room/TOOL-006 Mission Control/`
**Parent current:** `GPOS_Memory_Workbench_LAB09_External_Observation_Retrieval_CURRENT_2026-12-07.md`

## What was found
The first packaged LAB09 evidence archive contained the correct candidate code and original source archives, but its portable replay driver unpacked only the outer LAB08 archive. The exact recovered Hermes runtime lives inside nested Stage02/Hermes donor archives, so a clean extraction stopped before test setup with `FileNotFoundError` for `hermes/runtime.zip`.

## Repair
The replay driver now:
1. Extracts the exact pinned LAB08 source archive.
2. Extracts its nested Stage02 archive.
3. Extracts the nested Hermes Learning Loop archive.
4. Extracts the external-learning diagnostic archive.
5. Builds a disposable runtime and SQLite candidate, applies the candidate-only patch, and executes the same targeted and regression checks.

## Fresh extraction result
- ZIP CRC: PASS.
- Clean extraction into a new directory: PASS.
- LAB09 targeted assertions: **26/26 PASS**.
- Existing Runtime v0.5 regression suite: **44/44 PASS**.
- Existing Hermes cross-scope regression suite: **5/5 PASS**.
- No source files, original LAB08 archive, original candidate database, installed runtime, live PostgreSQL database, device, or external platform modified.

The replayable package is `GPOS_Memory_Workbench_LAB09_External_Observation_Retrieval_REPLAYABLE_Evidence_2026-12-07.zip`. It supersedes the earlier LAB09 evidence ZIP **for clean replay packaging only**. The underlying candidate code and 26/26 test receipt are unchanged.

## Current boundaries
This remains a disposable candidate, not a deployed fix. The method retrieves already captured EXTERNAL chat observations; it does not create automatic all-chat intake, authenticate external teachers, enforce access control, promote lessons, or authorize cross-project learning. GUI was syntax-checked but not launched; visual acceptance remains pending.

**Next turn:** Marge reviews usability; Kolobok checks rendered geometry when an authorized disposable GUI run is available; Mario/UFO/Gadget prepare the smallest source patch for Owner review. No live database write or production patch is authorized by this addendum.

## Bone Watch
Reusable repair finding: a portable test package must unpack the full nested donor chain, not merely the outer archive. A passing in-place test is not sufficient proof of clean-room replay. Candidate only; no Bone ID or XP awarded.
