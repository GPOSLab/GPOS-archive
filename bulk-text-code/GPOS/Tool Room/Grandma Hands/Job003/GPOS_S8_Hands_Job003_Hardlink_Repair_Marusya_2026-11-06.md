# GPOS — Grandma Hands Job003 hard-link permission-denied repair / Marusya checkpoint

**Date:** 2026-11-06 Toronto (Owner screenshot 23:57); **Home:** `/GPOS/Tool Room/Grandma Hands/Job003/`; **Status:** 🟢 isolated corrective test; 🟠 native repaired setup not yet rerun; 🟣 no unrelated protected change permitted.

## Actual user phone evidence
Owner ran original, SHA-pinned FIX01 bootstrap (`0fb274c23eaf963d715071b413639b0a5cb77cf1c2e0598b2514d6ce50fb3739`) in Galaxy S8 / Android 9 Termux. It exited `JOB003_HOLD=INSTALL_COLLISION_client_v1.sh`. Follow-up diagnostic on the phone confirmed `client_v1.sh=MISSING` and `worker_v1.sh=MISSING` in `~/GPOS/Hands/Auto`, and a disposable same-directory `ln` hard-link test returned `Permission denied` (HARDLINK=FAIL). The original message was misleading: actual failure was hard-link creation, not an occupied destination.

## Existing source protected / additive repair
Recovered canonical `GPOS_S8_Hands_Job003_Bootstrap_v1_FIX01.sh` (3,683 bytes; SHA above), unchanged original client `gpos_s8_hands_client_v1.sh` (1,493 bytes; SHA `30193d979fb5de5ca3e337bbb1f2fc0f5a61a16a55a56979c6d4566143d26bc7`), and original worker `GPOS_S8_Hands_Job003_Worker_v1.sh` (2,556 bytes; SHA `f35404e43af282f4a0b3fb932d35a4819ea74e4c645e56332fa776fa65b3cb08`). No original replaced.

One surgical change to a **disposable verified copy** of FIX01 only:

- Replace `if ! ln "$tmp" "$path" 2>/dev/null; then rm -f "$tmp"; fail "INSTALL_COLLISION_$spec"; fi` with a Bash `noclobber` (`set -C`) subshell that writes `$tmp` to `$path` using `cat`, then independently recomputes destination SHA against existing `$pin`, rejecting write mismatches. Existing path/symlink checks, source pins, original PING/TOOLS allowlist, STOP, no new auth, boot gate and native worker launch kept unchanged.
- Candidate `bootstrap_repair_disposable.sh`: **3,794 bytes**, SHA-256 **`e395e408b00c7b20c5f2125d41e5e715b173931f9f3c483c6208e05a18122621`**.
- Intended Owner command fetches **same authorized original v5 `/auto-v1/bootstrap`**, verifies original hash, patches that exact one line in a private temp file using Python3, verifies repaired candidate SHA and bash syntax, and executes it. The cloud provider/endpoint itself is not modified. The original authorized client/worker downloads still occur inside verified bootstrap.

## Actual offline tests (not native phone test)
Executed `test_local_patch.py` in an isolated Linux tempfile with original client and worker bytes and fake download/boot commands: `bash -n` PASS; original fails as expected when `ln` reports Permission denied; repaired candidate copies both exact protected originals and reports `JOB003_LOCAL_SETUP=PASS` and `JOB003_WORKER=START_REQUESTED`; repeated run accepts matching files; intentionally tampered client stays unchanged and triggers `EXISTING_COLLISION`; symlink client triggers `SYMLINK` and remains intact. **5/5 focused cases PASS**. No cloud or S8 runtime proof from these synthetic tests.

## Next verification and HOLD
One Owner paste of hash-guarded in-memory correction; read exact S8 output. Expected `JOB003_PIN_OK=client_v1.sh`, `JOB003_PIN_OK=worker_v1.sh`, `JOB003_LOCAL_SETUP=PASS`. `JOB003_WORKER=START_REQUESTED` only proves launch request; check existing queued PING `9d1c28fd-ac55-4175-a7f0-32c71d841b03` and device last_seen independently after field run before claiming automatic worker contact. Do not enqueue duplicate, install Froggy, change signer, deploy cloud code, or bypass previous cloud safety restrictions. A failed create-only copy may leave a partial file to diagnose; no unsafe automatic deletion of an occupied target.

## Jerry / Bone Watch
Installer `INSTALL_COLLISION` conflated destination collision and Android denied hard links. Candidate reusable lesson: classify actual filesystem failures and use no-overwrite create-only method with postwrite SHA on Android. Deduplicate against existing Job003 bootstrap tests and R-014F; no new Bone ID or XP.
