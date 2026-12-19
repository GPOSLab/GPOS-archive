# CHA REANIMATION — ORGAN 001 — 15% CHECKPOINT — 2026-10-01

**Status:** 🟢 15% SOURCE AUTOPSY COMPLETE / NO LAB EXECUTION YET / NO GEAR PROMOTION
**Frozen specimen:** `C:\GPOS\Projects\STANDALONE\Crooked Hand Artist\REANIMATOR_LAB\ORGAN_001\FROZEN_SOURCE`

## Proven current source anatomy

All ten frozen files were read through the bounded `GPOS_CHA_ORGAN1_SOURCE` nerve after byte-identical extraction proof.

### Core behavior now proven from source
- Mask polarity is consistent across the main edit path: **0/black = protected; >0/white = authorized**.
- `CHA_MaskStrictBridge001.py` is a proof script, not a reusable library function. It converts source to RGB, mask to L, composes via `result.paste(candidate, mask=mask)`, and fails if any protected pixel changes or if no authorized pixel changes.
- `CHA_ArtistBackend001.py` defines the provider-neutral contract: frozen `ArtistJob(source, mask, instruction, candidate_output)`, `validate_job(job)`, and fail-closed `run_artist(job)`. It checks source/mask existence, size equality, non-empty instruction, and non-empty authorized mask.
- `CHA_EditLane001.py` is a CLI orchestration shell coupled directly to LaMa. It constructs `ArtistJob`, calls `run_lama`, then independently verifies zero protected changes and at least one authorized change.
- `CHA_LaMaArtist001.py` is the real local backend adapter. It thresholds mask >0 for the model, pads to multiples of 8, loads `big-lama.pt` on CPU, saves a RAW output, then performs a strict source-preserving paste and checks protected pixels before saving the candidate.

## Coupling / defects found

1. **Hard-coded corpse paths are pervasive.** Multiple files point directly into `C:\CHA` (`CHA_CORE`, `WORKING`, `TEST_LAB`, `PHASE2`, `MODELS`). These must not survive into the clean organ API.
2. **EditLane is not backend-neutral in practice.** Although `ArtistJob` is provider-neutral, EditLane imports and calls `run_lama` directly. Organ-002/router separation is therefore incomplete.
3. **Instruction capability mismatch.** `ArtistJob` requires `instruction`, but local LaMa ignores it. Backend capabilities need to be explicit rather than pretending every artist understands text instructions.
4. **Mask semantics have a subtle grey-value seam.** LaMa model input binarizes any mask value >0, while the strict compositor uses the original grayscale mask. Intermediate 1–254 values therefore mean full model authorization but partial blend during composition. The clean organ must define whether masks are binary or intentionally soft.
5. **RGB/RGBA handling is inconsistent.** Main edit/compositor paths normalize to RGB; DRC001 opens source as RGBA. Alpha preservation is not yet proved.
6. **DRC002 is fixture-specific.** It hard-codes mask size `(640,480)` and writes `DRC_REPORT_001.json`; it is not reusable DRC logic.
7. **MaskPainter is UI + validation + subprocess orchestration mixed together.** It hard-codes `C:\CHA`, launches DRC002 via subprocess, and contains duplicate `root.mainloop()` calls. Jerry classified this as a real seam, not cosmetic trivia.
8. **DRC001 source path differs from the normal WORKING specimen path.** It reads `C:\CHA\TEST_LAB\SPECIMEN_001.jpeg`, while the reader/painter/selector use `C:\CHA\WORKING\SPECIMEN_001.jpeg`. Proven path drift.
9. **CompareKeep belongs more naturally to Organ-003 quality/evidence harness**, not the minimal protected-edit envelope. Its strong value is immutable candidate hashes, contact-sheet generation, exact selected-copy hash verification, and receipt generation.
10. **ImageReader and VisualSelector are fixture/test/UI helpers**, not required in the minimal reusable Organ-001 kernel.

## Minimal reusable Organ-001 kernel — current candidate

`validated source + normalized authorization mask + backend callable -> raw candidate -> deterministic strict compositor -> protected-region verifier -> verified output + evidence`

Likely clean interfaces to reconstruct next:
- `validate_edit_request(...)`
- `normalize_mask(...)`
- `strict_composite(source, candidate, mask)`
- `verify_protected_region(source, output, mask)`
- backend callable/protocol injected rather than hard-coded LaMa import

## Crew receipts

- 🏺 **Gertruda:** revalidated current Bridge/Relay lineage and rejected stale Library relay source as rebuild authority.
- 🐭 **Jerry:** found the UTF-8 BOM stage-hash seam, `C:\CHA` path drift, DRC fixture coupling, and duplicate `root.mainloop()`.
- 🧦 **Dobby:** preserved v1.10.4 rollback base, staged Relay23, and maintained the frozen Lab specimen as the only source-audit target.
- 🔬 **NDT Guy:** proved function boundaries, mask polarity, backend coupling, strict-compositor behavior, RGB/RGBA mismatch, and grey-mask semantics.
- 🩺 **Plastic Surgeon:** performed only the bounded nervous-system reconstruction required to expose exact frozen source; no CHA algorithm rewrite yet.
- 😏 **Bone Smuggler:** separated reusable kernel from UI/test/fixture baggage and moved CompareKeep conceptually toward Organ-003.
- 📝 **Marusya:** this checkpoint is the durable 15% state and exact handoff.

## Exact next handoff — 15% -> 20%

Plastic Surgeon reconstructs the **smallest clean Organ-001 kernel** inside the Lab from proven semantics only: no `C:\CHA` hard-coded paths, no Tkinter, no subprocess, no real model dependency. NDT Guy supplies deterministic fake backend tests for empty/full/edge/grey masks, size mismatch, RGB/RGBA, malformed candidate and protected-pixel invariance. Original frozen source remains untouched.

## Bone Watch

🦴 **Candidate Bone:** bounded enumerated source-audit nerve — useful Reanimator pattern for inspecting a frozen specimen without introducing generic remote file-read authority. Not promoted to Gear yet.

🦴 **Candidate Bone:** the real reusable value of Organ-001 is the deterministic protection envelope around a replaceable probabilistic backend, not LaMa itself and not the historical GUI/test shell.
