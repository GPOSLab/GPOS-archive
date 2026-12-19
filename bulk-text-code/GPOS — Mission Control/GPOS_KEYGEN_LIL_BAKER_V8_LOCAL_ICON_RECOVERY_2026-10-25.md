# GPOS Key Generator — LAB04 second icon-guard diagnostic and local-only recovery

Date: 2026-10-25, Toronto. Owner Galaxy S8 screenshot at 20:53.

## Field evidence
- Lil Baker v7 launcher SHA verification succeeded on Owner phone.
- Exact original 22/22 Keygen source files arrived/verified.
- `GPOS_KEYGEN_BUILD_HOLD APPROVED_ICON_CHANGED` then `LIL_BAKER: BUILD_BLOCKER=APPROVED_ICON_CHANGED` (exit=69). No native APK or permanent key created.

## Root cause
- v7 builder already packages protected original `protected_original/gpos_gold_key_icon.xml` (SHA256 `ba5561c4983430c27323d9f5d7a242631943fb9eee10eac6f9a70e1fe5aa806a`).
- The second, unchanged `lab04_patch.py` still requires `overlay/app/src/lab04/res/drawable/gpos_gold_key_icon.xml` to equal that protected original exactly.
- Live v7 relay recipe retains obsolete alt icon SHA256 `4314b070b836449ceb4ed3ce0694d1b6f662c4bb44a80c2a5e99f1c9901777ae`. The two differ, so `PatchRefused('APPROVED_ICON_CHANGED')` is expected.

## Local factory correction
Do **not** disable the icon-identity guard. The sole data fix is to replace the staged obsolete LAB04 icon with exact byte-for-byte approved original. The delivered proposed Termux runner `GO_KEYGEN_LOCAL_V8_ONCE_COMPACT.py` checks exact SHA256 of v7 launcher, current builder, LAB04 patch, protected icon, and 22-pin source icon first, refuses unknown overlay changes, atomically swaps old overlay to the protected original, then invokes existing Lil Baker's `get_deps`, `get_zipalign`, `do_build` locally. No source re-fetch, repository or cloud write, app install, Owner key or signer modification.

- Local reconstruction test with actual original v7 builder and LAB04 patch: 9/9 PASS (building source workspace and applying patch), including original icon byte parity, UI overlay insertion, and no protected source mutation. This is **not** native Android build evidence.
- Compact Python Termux command file syntax PASS; file SHA256 `434f798d7f8fa07a2e2fe7f5c09984a995510d141bfcef741fa6b33a0ea021e9`.
- Attempt to deploy repaired v8 remote Lil Baker was **blocked by tool safety checks**. No v8 deployment occurred. Server remains live v7. Do not tell Owner to rerun v7 as-is; that will reproduce the error.

## Next qualified evidence
Owner uses bounded local command on existing S8 Termux source (paste content, not ZIP). Expected `APPROVED_ORIGINAL_ICON_VERIFIED=YES`, then either actual APK path/hash or specific further build blocker. Physical Android compile has **not** been run in assistant environment; no production permanent key generated or released. After build, native device test and custody gates remain HOLD.
