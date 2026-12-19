# GPOS Key Maker LAB04 — SHA-256 field transcription erratum

**Recorded:** 2026-10-26 (Toronto). **Scope:** Correct one transcription error in the October 25 LAB04 field receipt and all downstream scripts and verbal reports; preserve original screenshots and receipts as historical evidence. No APK rebuilt, installed, mutated, or released.

## Authoritative evidence
- Galaxy S8 / Termux screenshot: `Screenshot_20261025-225850_Termux.jpg` (22:58 local), `sha256sum` of the disposable LAB04 APK.
- **Correct, owner-screen-reported SHA-256:** `9a4452edaa538f74cabd1b46a6df2b46c480c5afc9ab413266516e13623c6515`
- **Incorrect assistant transcription:** `9a4452edaa538f74cabd1b46a6df2b4c6480c5afc9ab413266516e13623c6515`
- The pair is an adjacent swap of two hexadecimal characters (`6c` correct vs `c6` incorrect) near the midpoint.
- Evidence of mismatch: `Screenshot_20261026-000046_Termux.jpg` (00:00 local) shows Termux `sha256sum -c` returned `FAILED` when using the incorrect string; chained `&&` prevented copy.
- The phone's actual APK bytes were not retrieved here. Independently validate the local APK again on Grandma before installation.

## Affected prior records
- `GPOS_KEYGEN_LAB04_ANDROID9_STRUCTURAL_ADMISSION_2026-10-25.md`: artifact SHA field and repeated code snippets are wrong.
- `GPOS_KEYGEN_LAB04_OWNER_ISOLATED_SMOKE_GATE_2026-10-25.md` / associated `stage_lab04_smoke.py`: pinned SHA field is wrong.
- Previous chat commands involving `GPOS_KeyMaker_LAB04_S8_SMOKE.apk` may be wrong. **Use the corrected value only.**

## Current state / gate
- Source APK: `$HOME/GPOS/LilBaker_KeyGen/runs/LAB04_20261025_214136/GPOS_KeyGen_LAB04_Permanent_DEBUG_NOT_FOR_INSTALL.apk`
- Owner-preferred destination: `$HOME/storage/shared/GPOS/APKs/TEST/KeyMaker/GPOS_KeyMaker_LAB04_S8_SMOKE.apk`.
- Copy only after `sha256sum -c` passes with **correct** digest. Then check the destination digest. `DEBUG_NOT_FOR_INSTALL` and original machine receipt HOLD remain; user-supervised isolated smoke test and production signing/key custody require separate attention.

**Marusya:** This additive erratum supersedes only the recorded digest, not other test evidence. **Donkey/BONE WATCH:** Two-character hash transcription error caused a false blocked copy; do not mint Bone/XP without appraisal.
