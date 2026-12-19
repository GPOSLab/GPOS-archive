# Marusya — CDU v5 signed / Android Termux shared storage repair — 2026-11-04

## Exact phone evidence (Owner screenshot 15:29 local)
The owner ran existing authenticated finish-only v6 script on Galaxy S8 Grandma, showed `CDU_V5_CANDIDATES=1` and `CDU_V5_UNSIGNED_SHA256_PIN=PASS`. Official `apksigner verify --min-sdk-version 28 --verbose` completed, showing v3 verification TRUE, v1/v2 FALSE and `Number of signers: 1`. The script then returned `CDU_FINISH_HOLD=missing or unsafe shared folder: /data/data/com.termux/files/home/storage/shared` before staging. This is NOT a signed/staged APK PASS and no installation occurred.

## Root cause / exact delta
`$HOME/storage/shared` is expected to be a Termux symbolic link to Android shared primary storage; prior v6 `for parent...; [ ! -L "$parent" ]` wrongly rejected it. New v7 accepts precisely an existing symlink that Python `pathlib.Path.samefile` verifies against `/storage/emulated/0`. Its canonical resolved path is then used for `GPOS/APKs/TEST/CDUMediaPlayer` and `GPOS/Downloads`. It still requires existing GPOS folder chain, excludes symlink descendants, exclusive copies (`O_EXCL`), and SHA-verified content. No changes to source/carrier, Android compilation or signing, signer identity, repository or original player. Any unexpected alias or missing shared folders fails closed.

## Proof ladder
- v5 device unsigned artifact: 24,480,767 bytes, SHA256 `2998876745c4fbd9a839d99d5fbd1e559e46fb5d1d5b947ab2f83ccee912debd`, real-device owner screenshot confirms.
- Native `zipalign` real-device PASS at 15:14 local. Previous v6 finish script re-aligned, created or reused TEST-only private signer, verified APK signing v3 on Android API28 and then held at staging. Signed temp artifact was in ephemeral `work` directory and removed by EXIT trap when script ended; original pinned unsigned artifact remains the source for v7.
- New finish-only v7 script: 6308 bytes SHA256 `a71fdaec6018737a86269b3a945ada5e726e576120c7e8f50f7cff3e5e36a6c4`.
- v7 Edge source: 128982 bytes SHA256 `edefe33d1910dd9d849d0606ab38fd2e3755d001b56e06a46dccc7f75fa85c51`.
- Bash syntax and one-line bootstrap syntax: PASS locally.
- Read-only storage alias guard simulated tests: 12/12 PASS including expected symlink accepted, wrong target, missing, dangling, direct-folder and nested symlink rejected; these are *synthetic*, not an Android phone staging proof.
- Supabase `gpos-s8-cdu-test-bake-v1` existing function ACTIVE version **7**, deployed code readback exact match to saved source (128,982 chars); backend sha `c5ebd7b040a6e7a7e6a5939db8407fef26fd236ccdf85a23c56bfc732c57aa98`.
- Other functions unchanged: Hands v5, Media Source v4, KeyGen LilBaker v16, Micrathene LilBaker v3.
- Native TEST APK staged: **NOT YET**, v7 actual phone invocation pending.

## Commands / specialist effects
HOLD YOUR HORSES: no new compiler/build/repository work. WRONG DOOR, MATE: storage delivery (not Android SDK or `zipalign`). PAWS OFF: original Media Player & signer, production package, original source/carrier, installed apps unaffected. Jerry identified incorrect symlink denial; Ned prevented redundant rebake; Smithers carried exact v5 SHA/signer/status; Jenny isolated staging change; Marusya records scoped supersession; Hermes/Bone Mining note false rejection of legitimate Termux storage symlink as candidate reuse, not automatically connected learning or XP.

## Owner next step
ONE authenticated, SHA-gated finish-only v7 Termux command from `CDU_V7_ONE_FINISH_COMMAND.txt`. On `CDU_TEST_NATIVE_APK=PASS`, verify newly staged artifact and request Owner install GO separately; on `CDU_FINISH_HOLD`, preserve screenshot, no blind retry. Note native v3-only signer is verified for Android 9 API28 but is not proof of compatibility with Android 23–27. Original player installation stays untouched.
