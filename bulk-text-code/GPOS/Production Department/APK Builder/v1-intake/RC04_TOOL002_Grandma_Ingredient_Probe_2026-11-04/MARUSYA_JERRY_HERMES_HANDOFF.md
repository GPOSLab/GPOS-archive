# GPOS Bakery RC04 — Jerry Last Call + Hermes learning handoff

Date: 2026-11-04 (Toronto). Existing job: CDU Media Player Android code16, TOOL002 T2-A03/04/05, Grandma one-shot ingredient check.

## My English
**Jerry found a real slip**: the previous RC04 probe said `SYMLINK_REFUSED` on libVLC file but still opened that symlink as a ZIP. An isolated negative test reproduced it. This updated single-file probe returns before reading that AAR and refuses a linked Android manifest as well. It also adds `--brief` to reduce the Owner's screenshot burden. No new app, builder, factory, remote service or cartridge.

## Receipt
- Original RC04 SHA256: `260e05d9bc30e8c199c0a87166ff9c2d694e5eaefb4aa1250c3731528d516894` (preserved unchanged).
- Jerry-checked RC04 SHA256: `d55914c555b7f730b84ff6131e26b109cc1d1552d42738cc31e4a08a7f618fc3`.
- Local QA: **12/12 PASS**, nine inherited + three focused checks after one erroneous test assertion was corrected.
- Local missing-root invocation: **HOLD**, exit 3 by design; no claim of Grandma execution.
- Target remains `com.gpos.mediaplayer`, code16; expected source hashes represent historical WRITE pins, **not guaranteed current LKG bytes**.
- Script uses Python read-only filesystem APIs, hashes, XML/ZIP metadata; no shell subprocess, deletion, SDK execution, build, signing, API calls, installer or phone command in this ChatGPT turn.

## Hermes learning candidate — not promoted
- **Original work:** `/GPOS/Production Department/APK Builder/v1-intake/RC04_TOOL002_Grandma_Ingredient_Probe_2026-11-04/`.
- **Finding:** Refusal status did not prevent a second inspector from following a symlink; apparent hold-with-read violated its own safety boundary.
- **Observable evidence:** before-fix negative specimen returned `SYMLINK_REFUSED` **and** `arm64_components_present=True`; after-fix negative asserts no ZIP entries inspected. The corrected unit test is preserved alongside source.
- **Dedupe target:** existing TOOL002 fail-closed principles, Jerry/Farnsworth checker-checking, original GPOS Learning Runtime v0.5 and TOOL006 Hermes ingestion boundary; **not Pit Stop**.
- **Appraisal route:** Hermes → Gertruda/Dobby/Bone Smuggler → approved GPOS Learning Runtime (only after actual authorized ingestion) → return to original Bakery job. No Bone ID, XP, automatic global lesson, native Hermes worker or independent character invocation claimed.

## Marusya CURRENT
KEEP original RC04 and RC01/02/03 receipts, historical code16 and signer HOLDs. NEW: tested local Jerry patch, single-file brief mode, evidence-linked Hermes candidate. SUPERSEDED for execution: earlier RC04 Python file (keep as history; use patched one). HOLD: direct phone access, full original source, libVLC and SDK toolchain, new CDU APK, signing and installation. NEXT: one owner-supervised `python -B ... --brief` from Termux on Grandma; exit 3 normal. Do not repeat local tests unless changed seam or failure.

**GPOS OPINION — YELLOW:** safe local probe admission after Jerry repair, Grandma field result still HOLD.
**DM OPINION — AGREE:** run one real ingredient check, not another synthetic test campaign.

**BONE WATCH:** Candidate only; no XP/Bone.
