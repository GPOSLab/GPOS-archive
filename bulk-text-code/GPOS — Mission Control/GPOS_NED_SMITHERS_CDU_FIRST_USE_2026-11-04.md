# GPOS — CDU Bakery / Ned + Smithers first bounded work use

Date: 2026-11-04 (America/Toronto)
Home: existing GPOS Production Department / APK Builder v1-intake, CDU workstream.
Mode: Owner-requested **use now** of previously proposed Ned + Smithers cross-department courier/evidence method. No new department, permanent global auto-hook, new worker, source change, cloud function or phone operation.

## Current source / evidence
- On-phone CDU v5 source shelf: `gpos-s8-cdu-test-bake-v1` version 5, previously independently read back exact source (previous receipt). This note does not claim fresh cloud verification.
- Owner screenshot (2026-11-04 13:53) shows `CDU_TOOL002_PRECOMPILE=PASS`, `CDU_TOOL002_GENERATED_R_GUARD=PASS 103 symbols`, Java compilation moved past earlier missing UI Forge reference; then `ZIPALIGN_HOLD Corrupt extra field 1e00 (size=673)`; no signed TEST APK shown.
- Owner screenshot (2026-11-04 15:03) shows `aapt` package `16.0.0.4-4` installed; 449 kB fetched, one new package, no upgrades/removals. `zipalign` executable itself and its success on CDU unsigned artifact are **NOT YET PROVEN**.
- Inspected retrieved v5 bake recipe `bake_cdu_one_bun_termux_RC09.sh`: creates a private `~/GPOS/LilBaker/CDU_TEST_ONE_BUN_XXXXXXXX/apk/with-dex.apk` immediately before invoking `zipalign -f -p 4`; recipe has no trap deleting that scratch on failure. Therefore an unsigned candidate is *likely*, but continued existence/identity must be verified on-device before testing. Do not claim proven present.

## Actual operational use today
**Ned — Owner friction / permissions check**
- Block needless full CDU rebuild, Termux repository switch, mass upgrade, another download, and duplicate AAPT installation based on current evidence.
- Accept the smallest future Owner-invoked qualification only: verify native `zipalign` exists, locate one existing private `with-dex.apk` without touching original, test alignment in disposable scratch, preserve exact result; never install app.
- If multiple candidate unsigned archives exist, do not silently select by filename; identify a bounded candidate and timestamp/size first.
- Outcome: a **concrete reduced-Owner-effort plan** with zero additional commands required now. No claim of actual phone execution.

**Smithers — cross-department receipt carrier**
- Carry this work card's confirmed results and remaining unknown from CDU APK Builder to Jenny / TOOL002 (package/readiness), QA/Maya (real unsigned alignment then signing verification), Marusya (state and no-supersession), and Hermes/Shaun (repeat packaging diagnosis). This saved shared record is the actual *written handoff*, not proof of autonomous recipients processing it.
- Preserve: original Media Player, existing signer and apps unchanged; TEST-only `com.gpos.mediaplayer.cdu` signer/install HOLD.
- Next return ticket: Owner's first actual native `zipalign` result from *existing* unsigned artifact, with specific PASS/HOLD and resulting source/archive identity; if failed, inspect original ZIP central-directory extra fields instead of retrying heavy build.

## Qualification / traffic lights
- 🟢 Roles recovered, local analysis and written handoff performed.
- 🟡 Automatic cross-department worker delivery not installed/proven; native aligner capability also not yet proven.
- 🟠 Repeated user-facing build attempts reveal existing readiness gap; no global reliability closure.
- 🟣 Owner retains command integration and install/release authority. No production action authorized by this note.

## Bone Watch / Mining
Candidate repeatable method: when a toolchain changes on a device, use Ned to cap owner actions and Smithers to preserve a versioned exact artifact handoff; verify real effects before calling it learned or automatic. Dedupe with Hermes R-014F and TOOL002. No Bone/XP.
