# GPOS Photo Organizer — Sacrificial Lamb v0.1 — Build Status

## Current verdict

**🟡 90% — CODE/TEST CHECKPOINT GREEN; REAL WINDOWS + REAL OWNER PHOTO LIBRARY PROOF PENDING**

## Proven in this build environment

- Recursive mixed-folder scanning works.
- Screenshot / Camera / Downloaded / Received-Shared / Other classification works on the test corpus.
- Exact duplicate detection uses SHA-256 and found all 5 planted exact duplicate groups.
- Near-duplicate detection uses independent dHash + aHash checks and found all 8 planted near-photo variants after tightening.
- The first permissive near-duplicate pass over-grouped the synthetic corpus; the detector was repaired before packaging.
- Screenshot near-duplicate grouping is intentionally disabled in v0.1; exact screenshot duplicates still work.
- Non-destructive review labels exist: KEEP / REVIEW / DUPLICATE CANDIDATE / JUNK CANDIDATE.
- Organization preview proposes category/date destinations while HOLDING duplicate-risk files for Owner review.
- JSON inventory, CSV inventory, review-plan JSON, and organization-preview JSON exports are implemented.
- Source scanning is read-only. No move, rename, overwrite, or delete execution path exists in v0.1.
- 4/4 automated unit tests pass.
- Synthetic mixed-library proof: 131 files seen / 130 images / 1 non-image skipped / 0 errors / 5 exact groups / 8 near groups.
- Optimization pass reduced the same synthetic scan from approximately 2.9 s to approximately 1.9 s in this environment.

## Not yet proven

- Windows 10 GUI runtime on Grandpa.
- Performance on the Owner's real large photo/screenshot corpus.
- HEIC/HEIF decoding on the eventual Windows installation.
- False-positive / false-negative behavior on real camera bursts and recovered files.
- Screenshot semantic similarity / OCR/content grouping.
- Reversible move/rename execution and rollback. Those are deliberately excluded until read-only proof passes on real data.

## Next gate

Run v0.1 against a **copied or otherwise non-critical real mixed folder** first. Inspect categories, exact groups, and near groups. If those results are trustworthy, v0.2 can add a dry-run/reversible executor with a journal and Owner approval gate.
