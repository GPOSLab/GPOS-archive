# GPOS Mission Control — CDU Android FirstBun TEST oven handoff

**Date:** November 3, 2026. **Existing workstream:** CDU Media Player / Pocket Bakery. **Stage:** Engineering to Lil Baker Production; actual Grandma compilation pending. Not a release.

## Owner's job
Use the existing RC03 skin/qualified test observations to bake a genuine Android test APK on Grandma without disrupting the working code-16 player, without creating production keys and without repeating source discovery. Keep Settings/Update and future Radio/Internet Music/Video on the later integration sheet; do not claim implementation.

## Output prepared, evidence and scope
- Single self-contained 23,438-byte Python script: `GPOS_CDU_ANDROID_FIRSTBUN_TEST_OVEN_2026-11-03.py`, SHA-256 `7f17be636fe97665021fc7cfaad877bd284723ac7e89e96398f67078ac63ba38`.
- Includes **19 original RC03 XML assets** losslessly (warm phosphor palette, transport vectors, frames/keys, playlist treatments) and the narrowly scoped RC03 presentation patch (MainActivity title, three row colors/two row backgrounds/typeface, six visualizer colors and layout styling). `view.getContext().getColor()` replaces RC03's less-grounded `context.getColor()` to make the TextView receiver's Context explicit.
- Hard-pins five Owner-screenshot hashes for FirstBun `AndroidManifest.xml`, `res/layout/activity_main.xml`, `MainActivity.java`, `QueueAdapter.java`, `RetroActivityView.java`; aborts if any differ. Expects **package `com.gpos.mediaplayer.firstbun`, versionCode `1`**, not the historical `com.gpos.mediaplayer`, versionCode `16`.
- Copies the original `~/GPOS/FirstRealBun_Source_20261023/candidate/player` into a protected new home `~/GPOS/CDU_ANDROID_FIRSTBUN_TEST_20261103/player` using RC03's tested safety guard. Copies the existing `build_first_bun.py` into that test home, invoking its existing `--sdk`, `--aar`, `--out` pathway and previously recovered phone-local Android SDK and libVLC 3.7.6 AAR.
- On success, checks Android test APK with `apksigner verify --verbose --print-certs`, records APK hash and public signer fingerprint in `CDU_TEST_BAKE_RECEIPT.json`, and prints the APK path. Logs build output to `lil_baker_build.log`. No install, key export, update of code16 app, cloud or private credential operation. Temporary test signing remains isolated; KeyGen permanent key route stays separate.
- Local tests on assistant sandbox: unchanged source RC03 suite **25/25 PASS** and qualifier **58/58 PASS**; adapted standalone source transplant tested against a synthetic FirstBun v1 fixture with all 19 assets, invariance proof and correct package. Python `py_compile` passed. Negative absence-of-phone test fails closed with exit 2 before writing. **NOT an actual Android compile** and fixture does not prove device compatibility.

## Next actual instruction
Download the standalone `.py` file to Grandma Downloads (one file, not ZIP) and run `python3 "$HOME/storage/downloads/GPOS_CDU_ANDROID_FIRSTBUN_TEST_OVEN_2026-11-03.py"` in Termux (or the actual Download path). Return final terminal log/receipt. If builder fails, inspect emitted 24-line tail and stored `lil_baker_build.log`, repair the concrete failure; no new inventories.

## Roles and gates
- **Jenny:** owns branch-scoped engineering adaptation; this is a FirstBun TEST only, not original v16 upgrade.
- **Lil Baker:** existing native build; **Marge:** approved RC03 appearance/identity preserved; no new art.
- **Mayya/Donkey/Farnsworth:** actual AAPT/Javac/D8/build/sign and Android 9 regression QA remain pending.
- **Spike:** release, signing identity, installed original package and in-place update all PURPLE HOLD; the working installed player remains untouched.
- **Barrymore:** check that the next handoff produces a genuine compile attempt rather than another inspection loop; **Moe:** live cross-department conversation and later Michelin Guest visual taste, not chief operations watchkeeper.
- **Jerry:** do not conflate original code16 vs FirstBun test identity, static vs native success, source-only vs APK.
- **Marusya:** do not supersede original, any signer custody or RC03 protected sources.
- **Hermes/Dobby/Gertruda/Bone Smuggler:** candidate learning: use an adapted test branch to reach a real native compile without silently claiming original-package release capability. No Bone or XP minted.
