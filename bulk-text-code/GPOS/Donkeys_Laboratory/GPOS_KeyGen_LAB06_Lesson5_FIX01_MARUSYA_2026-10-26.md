# GPOS KeyGen LAB06 Lesson5 — FIX01 native handoff checkpoint

**Date:** October 26, 2026 Toronto. **Mission:** repair cross-environment source QA while retaining original KeyGen LAB05 and LAB06.

## Owner phone proof
Termux independently verified SHA256 `e681dd2370ebfc758424dfb8b2db84664a11924a97e5425e4962d7a2d6336d00` for prior `GPOS_KeyMaker_LAB06_Lesson5_Gated_Baker_2026-10-26.py`. It then returned `LAB06_HOLD LESSON5_SOURCE_QA_HOLD: SOURCE_TEST_EXECUTION_HOLD` **before native compilation**. No LAB06 APK has been proved built.

## Surgical causes and changes
1. Previous embedded `test_lab06_shared_form.py` demanded `/mnt/data/GPOS_KeyMaker_LAB05_Compact_Temp_S8_Baker_2026-10-26.py` (assistant-container-only); valid S8 Termux runner file is in shared `GPOS/Downloads/`. FIX01 passes the exact authenticated script path via local pinned environment variable, using the existing hash-validation on that file. The source test stays fail closed.
2. Previous native build precheck incorrectly inspected shared-form UI before running `apply_shared_form(src)`. FIX01 moves the same safety check **after** applying the shared UI patch and **before** Android resource compilation.
3. Prior unsuccessful `LAB06_Shared_Form_Lesson5_Source` preserved; new clone `LAB06_Shared_Form_Lesson5_Source_FIX01` avoids overwriting it. Original LAB05 source, its TEST APK, old LAB06 runner and existing phone app not modified.

## Evidence / limits
- Original prior runner preserved exact SHA as above.
- FIX01 self-contained builder: `GPOS_KeyMaker_LAB06_Lesson5_Gated_Baker_FIX01_2026-10-26.py`; bytes `28500`; SHA256 `a4c54b3b9844a9293acec77cf314bf5554ffaf37be12790155cc0b46728b9b9a`.
- Actual fixture execution: **18/18 source tests**, **16/16 compiled Java event stub checks**, real Lesson5 source handoff replay PASS, cloned native safety check order PASS, isolated wrapper first-prepare PASS, exact same-byte replay PASS, missing SDK correctly HOLD, altered child collision correctly HOLD. Synthetic wrapper setup used a stand-in icon pin **inside the test only**; actual phone still rechecks genuine approved icon pin. No Android SDK/native compilation or actual Android9 UI run in host; no signed TEST APK or install claimed.
- Source builder remains scoped to test-package `com.gpos.keymakerlab.sharedtrial`, versionCode 6. Permanent signer creation remains hard-coded HOLD. Independent APK verifier required before TEST-shelf copy.

## Next exact turn
OWNER: download this distinct FIX01 `.py` into existing `Internal storage/GPOS/Downloads/`, SHA-check the exact file, run one scoped `--bake-once` only if exact SHA matches, send first HOLD or success receipt. No ZIP, RDC, installed-app replacement, or permanent key. GPOS then independently inspects evidence, updates checkmark cards, and separately requests any actual TEST install approval.

## GPOS / DM opinions
- **GPOS YELLOW:** source-entry portability defect repaired and tests passed in isolated workspace; Android native and field proof remain pending.
- **DM YELLOW:** verification must be exercised on Grandma and must not be upgraded based on host-only success.

**MARUSYA:** Keep prior artifacts as historical failed handoff; this additive FIX01 supersedes only which LAB06 executable to use. No automatic source-sync claim beyond this written checkpoint.

**BONE WATCH:** Candidate: source-based QA fixtures must never depend on a development-only absolute path; the packaging checker correctly failed but lacked actionable error output. No promotion / XP.
