# GPOS Froggy RC15 — Grandma five authentic v0.1 source ZIPs, 2026-11-07

**CURRENT receiving home:** `/GPOS/Production Department/APK Builder/v1-intake/RC15_Froggy_v02_Authenticated_Shelf_2026-11-04/`

## Verified on actual Grandma / Termux via Owner screenshot at ~02:18 local
Command `sha256sum "$HOME"/GPOS/LilBaker/CDU_SOURCE_*/source.zip 2>/dev/null` returned five file paths, all with the **exact approved v0.1 source ZIP SHA-256** `f03beeb0ae1b5b66bcfbd71753bf5ca66df12e27f54e3e9c1eebe64af9e91505`:

- `CDU_SOURCE_2NNTp6mM/source.zip`
- `CDU_SOURCE_9JDfVJ63/source.zip`
- `CDU_SOURCE_KCXPGVPh/source.zip`
- `CDU_SOURCE_PIVdjsXo/source.zip`
- `CDU_SOURCE_RLzEZSk1/source.zip`

This confirms all five original source **archives**, not merely main Java files or manifests, are byte-exact with the known 68,560-byte original. Previous field evidence also confirmed five original versionCode=1 manifests and MainActivity.java checks. No evidence any of these archives contain v0.2 code; don't conflate verified old source with delivered upgrades.

## Planned next smallest local step
Owner may create one isolated `~/GPOS/LilBaker/FROGGY_V02_CLEAN/` from the proven `CDU_SOURCE_9JDfVJ63/source.zip`, using a read-only hash gate and `mkdir` create-only followed by `unzip` into the new directory. Preserve all five original `CDU_SOURCE_*` workspaces, TEST signer and staged old APK. Do not install or sign yet. The new workspace initially contains **v0.1**, and still needs seven approved feature-file modifications for v0.2; those deltas are **not established on Grandma**. Avoid cloud route, manual SH/ZIP/PY handoffs, false claim of v0.2 bake.

**GPOS:** GREEN original archive identity; YELLOW new local isolated workspace until phone execution. **DM:** agree, local-first is a real alternative to the cloud route but code delta delivery must be addressed honestly. **Jerry:** one small bounded paste, no inspection loop. **Marusya:** source evidence anchored to actual screenshot, work card unchanged elsewhere. **Bone watch:** candidate "retain verified source archive in successful build workspaces" for dedupe; no invented Bone/XP.
