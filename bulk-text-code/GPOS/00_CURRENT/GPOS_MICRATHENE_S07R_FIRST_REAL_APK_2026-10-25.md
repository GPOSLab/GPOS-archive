# GPOS Micrathene Browser — S07 RECOVERY FIRST REAL APK / Grandma evidence

**Date:** 2026-10-25 (America/Toronto). **Classification:** Owner phone build evidence, isolated reconstruction QA. **Release:** HOLD.

## Observable proof from owner's 09:19 Termux screenshot

- Archived reconstruction **ingredient archive SHA-256:** `bf884c4f94ee222067bedcfb128fc0d825f89b4dd5bba84730c88eef9876d9b9` (21 file entries). This is NOT original lost S07 archive (`d47bc1a5...`).
- Termux baker printed `S07R RECOVERY TEST APK BUILT AND DEBUG-SIGNED; NOT INSTALLED`.
- APK observed location: `/data/data/com.termux/files/home/GPOS/Micrathene/LocalBuilds/S07R-R01.Zr83DX91/Micrathene-Local-S07R-R01-DEBUG.apk`.
- APK SHA-256 in owner's phone screenshot: `575be56bc576b5616a5dba8a6596215e92aa6901b84e772863b0cd9ff6763c89`.
- Script printed `LINE A: APK signature verified; Android 9 device interaction remains OWNER HOLD`. The original script executes `apksigner verify` and `aapt2/aapt dump badging` with a test package-name assertion before these success lines.
- The wrapping source-intake client then returned **`HOLD=NO_EXACT_DEBUG_APK_AFTER_BUILD`**. This is a **launcher artifact-search defect after successful native build**, not proof of a failed compilation.
- Separate test identity in source manifest: `com.gpos.micrathene.s07test`, `android:allowBackup=false`, app label `Micrathene S07 TEST`; does not update installed S02 package.

## Diagnosed root cause and repair

- Phone builder puts APK in `$HOME/GPOS/Micrathene/LocalBuilds/S07R-R01.<random>/`.
- Original intake searched recursively under `$HOME/GPOS/Micrathene/LilBaker/Runs/S07R-<random>/` and necessarily reported file missing.
- Repaired **existing separate S07R relay** `gpos-s8-micrathene-s07r-lilbaker-v1` to **version 3**; script now parses `LOCAL BUILD FOLDER:` from its exact per-run log, checks it is a direct child of the known protected test build base and validates the one expected APK path. Source archive and S02 endpoint unchanged. Relay readback version 3 ACTIVE with source pin and test package identity preserved.
- **No need to rerun bakery or recompile existing APK.** Owner may execute a read-only post-build verification command on exact existing file if another independent receipt is needed.

## Remaining evidence gates

- Only screenshot/signed-build script output is available in this chat; APK bytes have NOT been independently uploaded/read from the phone by a distinct verifier, and real app launch/behavior has NOT been observed.
- Original S07 code remains unavailable: this is explicitly an S07 reconstruction candidate, **not original byte-for-byte S07**.
- No installation, release signing, performance, Ad Shield real-site test, screen-off audio endurance, premium icon approval, Marge Final Cut or live Stage13 authentic approvals.
- Spike **HOLD** and R-014F **OPEN**; working installed S02 protected, separate test APK does not authorize overwrite.

### Bone Watch
The final launcher must discover outputs using the actual baker's reported path, not assume output is under intake staging. No Bone or XP awarded.
