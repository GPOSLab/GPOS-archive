# GPOS Calculator v1.3 CDU Light — S9 signed TEST APK field PASS

**Date:** 2026-11-20, 11:44 America/Toronto (Owner screenshot).  
**Existing authoritative home:** `/GPOS/Production Department/APK Builder/v1-intake/Calculator_CDU/`.  
**Evidence:** genuine Owner-supplied Samsung S9 Termux screenshot `Screenshot_20261120-114407_Termux.jpg` (screenshot SHA-256 `3a6476c80003a7d7aa5aa3583676cb086759239082b4413332676a7f0a19e8ad`).

## Owner-visible result / proof boundary
The one-shot local Termux signing recipe used `USING_EXISTING_LILBAKER_ORIGINAL`, the previously native-baked/hash-pinned calculator unsigned APK, rather than the unavailable shared unsigned copy. It signed a disposable TEST candidate, executed signature/package verification and destination comparison, and produced the following actual output:

```
USING_EXISTING_LILBAKER_ORIGINAL
GPOS_CALCULATOR_SIGNED_APK_PASS
LOCATION=Internal storage/GPOS/APKs/GPOS_Calculator_v1_3_TEST_SIGNED.apk
72af4634813548b788f7b40f4e2e2e2406714ff9e95a9cabfe316242b61177f8  /data/data/com.termux/files/home/storage/shared/GPOS/APKs/GPOS_Calculator_v1_3_TEST_SIGNED.apk
TEMP_KEY_REMOVED=YES
INSTALL=MANUAL_TEST_NEXT
```

**VERIFIED within command/screenshot scope:** genuine S9 signed APK generated; SHA-256 of signed destination printed as above; source identity pinned and matched before signing by recipe; apksigner verification passed; temporary key was removed; exact output is directly under **already-existing** `Internal storage/GPOS/APKs/`. No new phone folders, cloud transport, permanent signer, or source rebake. Prior original unsigned APK and frozen calculator source preserved.

**NOT VERIFIED:** package installer acceptance, Android installed package, launcher/UI/function display, actual `2 × 2 = 4` on Grandma. `INSTALL=MANUAL_TEST_NEXT` is not install proof. No further signing/key setup or future-upgrade work is requested by Owner. Disposable key cannot support later same-signer APK update; Owner explicitly accepts no future-update requirement for this small app. No release promotion or retrospective claims.

**NEXT smallest step:** Owner uses My Files → Internal storage → GPOS → APKs → `GPOS_Calculator_v1_3_TEST_SIGNED.apk` → Install → Open → test `2 × 2 =`. Do NOT choose `UNSIGNED.apk`; if installation reports a conflict/failure, capture exact message without uninstalling other packages by default.

**Marusya:** supersedes previous calculator `SIGNING=NOT_RUN` for this exact candidate only; signed and staged is now real FIELD PASS. Installation/runtime remain pending. One factory, same product, same existing folder.

**Jerry / FLYPAPER:** preserve Owner's five established visible GPOS root folders; no new phone directories; do not repeat tool inventories, native baking, upgrade planning or signing now that actual signed TEST APK exists.

**🦴 BONE WATCH / MINING FINDINGS:** fixed source-path handoff successfully used the preserved authentic unsigned build to reach a signed candidate. Existing candidate finding reinforced, no minted Bone or XP.
