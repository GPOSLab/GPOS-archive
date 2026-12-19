# GPOS — Marusya CDU v8: safe resumption of existing TEST shelf copy

**Date:** November 4, 2026 (America/Toronto).
**Current home:** Existing Production Department / APK Builder / v1-intake / RC12 CDU duplicate staging.
**Owner authority:** Continue the already-authorized isolated CDU TEST bake/finish only, do not install, release, alter original media player, original signer, protected sources, KeyGen or other Supabase functions.

## Actual user-observed result
At 17:04 local Grandma's Termux v7 finish script verified Android APK v3 signing (`true`, one signer) and canonical shared storage alias, then `FileExistsError [Errno 17] File exists` for `/storage/emulated/0/GPOS/APKs/TEST/CDUMediaPlayer/CDU-Media-Player-v0.1-TEST-7ec5c0bf238b.apk`. Script exited `CDU_FINISH_HOLD=verified TEST shelf copies failed`. This does **not** yet prove whether pre-existing file has exact expected content; it proves at least the named destination was occupied. `CDU_TEST_NATIVE_APK=PASS` was **not** printed. On-script temporary signed APK is removed via EXIT trap; protected v5 unsigned source remains in private build workspace.

## Root cause / narrowly changed behavior
Prior v7 Python stage always used `os.open(..., O_CREAT|O_EXCL|O_WRONLY)` and failed whenever a destination already existed even if bytes were identical. Source and signing worked. Changed **only** stage duplicate handling inside `finish-v5.sh`: preflight both destination paths using `lstat`, allow reuse *only* if regular file, exact signed size, exact SHA256. If file absent, create with `O_EXCL` + `O_NOFOLLOW` where available. Fail closed for mismatched content, symlinks, directories and unexpected states. On write error remove only newly created files, never pre-existing files. Final full hash verifies both copies. Track `CDU_TEST_SHELVES_REUSED=0/1/2`. No overwrite or rename of pre-existing APKs.

## Evidence
- v5 original unsigned `with-dex.apk` observed on Grandma: 24,480,767 bytes; SHA256 `2998876745c4fbd9a839d99d5fbd1e559e46fb5d1d5b947ab2f83ccee912debd`.
- Native zipalign actual v5 APK: PASS, user screenshot 15:14.
- Android v3 signed package on Grandma: verified true / signer count 1, screenshot 17:04; signed/staged PASS still unproven.
- v7 finish script: SHA `a71fdaec6018737a86269b3a945ada5e726e576120c7e8f50f7cff3e5e36a6c4`.
- v8 finish script: SHA `59b6c1380c29c06ddb7307d76c72f9410f624de1abfaafa42dfb55cb21259548`, 7147 bytes.
- v8 Edge source: SHA `996d488398b13b822e6b1941d70e49efcd23b4e056678b145b2844be1f6e3fdf`, 129837 bytes.
- 9 independent, synthetic staging scenarios PASS: initial both missing, both identical, first reused, second reused, first/second mismatches, symlink, directory, changed input. Bash finish and one-liner `bash -n` PASS.
- Existing Supabase `gpos-s8-cdu-test-bake-v1` deployed ACTIVE **v8** (`ezbr_sha256` `0c0cbdd730115edc2a6aa328e62d26b56f080cdef372569252d6987e886e24e8`), independent source readback exact (129837 chars). All other Edge function versions preserved: Media Source v4, Hands v5, KeyGen Lil Baker v16, Micrathene Lil Baker v3.
- Real phone v8 staging test: **NOT YET RUN**. No APK installation.

## Crew and rules with real effects
- 🐎 HOLD YOUR HORSES: no rebuild or new dependency downloads.
- 🚪 WRONG DOOR, MATE: failure at staging idempotency, not SDK or compiler.
- 🐾 PAWS OFF: no original player/source/signer, no overwrites of unknown files.
- 🐭 Jerry: located exclusive-create vs existing-file seam.
- 👓 Ned: eliminated further Owner rebake and bounded finish-only retry.
- 👔 Smithers: preserved exact hash, stage and return address.
- 🔧 Jenny / TOOL002: guarded existing/missing staging logic tested in disposable fixtures.
- 📝 Marusya: current version and truth boundary, previous v7 source retained.
- 📋 Hermes / Shaun / Bone Miners: candidate reusable idempotent safe staging lesson; not deployed to global learning runtime. No Bone or XP awarded.

## NEXT ACTION
One authenticated hash-pinned finish-only v8 command from `GPOS_CDU_v8_ONE_FINISH_COMMAND.txt` on Grandma. If `CDU_TEST_NATIVE_APK=PASS`, confirm both TEST shelf copies; install still requires separate Owner GO. If `EXISTING_TEST_OUTPUT_HASH_MISMATCH` or other HOLD appears, preserve paths/evidence and stop, no further blind retries.
