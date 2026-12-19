# GPOS Key Maker — Lil Baker v7 original-icon safety-gate repair

**Date:** 2026-10-25 Toronto. **Scope:** Existing Key Maker LAB04 original-UI Android builder and existing authenticated S8 Lil Baker relay; no new app design, no production signing key, no install or production release.

## Actual Grandma evidence
Owner's real Samsung Galaxy S8 Termux screenshot showed:
- Existing launcher checksum **OK**.
- `LIL_BAKER: SOURCE_ORIGINAL_FILES_VERIFIED=22`.
- Existing Media Player zipalign compatibility helper reused.
- `GPOS_KEYGEN_BUILD_HOLD APPROVED_ICON_CHANGED_OR_MISSING` and `LIL_BAKER: BUILD_BLOCKER=APPROVED_ICON_CHANGED_OR_MISSING`.
- Original receipt path `~/GPOS/LilBaker_KeyGen/runs/LAB04_20261025_203645/PACEMAKER_KEYGEN_LAB04.json`; exit=69; no APK.

## Root cause (current live recipe readback)
- `protected_original/gpos_gold_key_icon.xml` original: SHA256 `ba5561c4983430c27323d9f5d7a242631943fb9eee10eac6f9a70e1fe5aa806a` (2,201 bytes).
- Historical `overlay/app/src/lab04/res/drawable/gpos_gold_key_icon.xml` design alternative: SHA256 `4314b070b836449ceb4ed3ce0694d1b6f662c4bb44a80c2a5e99f1c9901777ae` (2,704 bytes).
- v6 builder required both files to be byte-identical while trying to use the alternate overlay, even though the Owner froze the original icon. Thus the existing v6 recipe was contradictory; safeguard correctly refused its own alternate ingredient. This was not an Owner error or a modified phone-source file.

## Executed narrow repair
- v7 builder copies `protected_original/gpos_gold_key_icon.xml` **directly**, checks its bytes against the source-pinned original `app/src/lab03/res/drawable/gpos_gold_key_icon.xml`, parses it as valid vector XML, then verifies output bytes identical. Old alternate overlay is unused; no bypass of the original-source pin or missing/corrupt artwork refusal.
- Only `build_keygen_lab04.py` changed: v6 SHA256 `5134029416d3de810d14882d48291633773e17a11c9c3c379ba8ae9539c01ab8` → v7 SHA256 `8a36f8fdb705633b68e05bfa40798455a50b6c0d9591944e06fecc4bf2f61f9e` (22,940 bytes). Checked exact one-anchor replacement and Python AST. All protected original sources untouched.
- Existing live function `gpos-s8-keygen-lilbaker-v1` deployed as **version 7 ACTIVE**, with a **byte-pinned, only-that-file** v6→v7 migration in public Termux launcher. Existing four authenticated source Edge Functions remain ACTIVE v1; `allowed(req)` original device secret-hash verification preserved; original source commit `d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3` unchanged.
- v7 launcher readback ASCII bytes `12,878`, SHA256 `d8bfe50d42d29192fac191c9bf9a0f670b87b05553c92488dd02335b7ed319e1` (separately computed from deployed client contents and SHA256 fixture test).

## QA
- 10/10 isolated real builder `source_workspace` checks PASS: alternate icon ignored, original exported unchanged, alternative intact, missing alternative safe, tampered source rejected, tampered protected original rejected, missing original rejected, correct manifest identity, valid original XML and source immutability.
- Exact v6 builder → v7 builder surgical diff match PASS before deployment; deployed v7 recipe manifest hash matches independently recomputed builder hash; preserved device authentication and original 4 part endpoints readback PASS.
- **Native Android compile after this repair NOT EXECUTED.** Phone APK, install, first Owner permanent signer and future same-signer UPDATE remain HOLD. The user must explicitly run the new checksum-gated phone command; no background phone shell access.

## Owner phone resume

```sh
mkdir -p "$HOME/GPOS" && curl -fsSL --retry 2 --max-time 45 'https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-lilbaker-v1/client.py' -o "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py" && printf '%s  %s\n' 'd8bfe50d42d29192fac191c9bf9a0f670b87b05553c92488dd02335b7ed319e1' "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py" | sha256sum -c - && python3 "$HOME/GPOS/GO_KEYGEN_LIL_BAKER.py"
```

Expected: `LIL_BAKER: SOURCE_ORIGINAL_FILES_VERIFIED=22` followed by either `APK_READY`/`APK_SHA256` or one new exact blocker. Do not install or create a real permanent key from an unverified test candidate.

## CREW FIRED / FACTORY
- **Chef/Mission Control:** isolated and stopped at one existing builder mismatch instead of design/rebuild loops.
- **Jenny/Plastic Surgeon method:** exact source-pinned icon-copy surgery, only on guarded builder.
- **Mario/Luigi:** byte-pinned migration and v7 authenticated relay deployment.
- **Donkey:** real synthetic-workspace builder invocation with negative tamper and missing-file cases, 10/10.
- **Farnsworth:** SHA comparison of deployed recipe and client, protected four source endpoints status.
- **Tom/Spike:** Owner release, signing key and phone install HOLD retained.
- **Marusya:** this evidence and command. No independent character executable/autonomous actor claimed.

**BONE WATCH:** Never require byte equality between an Owner-frozen original asset and an intentionally different archived design candidate. Build from exact protected originals by hash, rather than weakening the integrity gate.
