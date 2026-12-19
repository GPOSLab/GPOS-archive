# GPOS Keygen Lil Baker — ZIPALIGN blocker root cause

Date: 2026-10-25 Toronto. Mission: original UI, LAB04 permanent-key test, local UPDATE. Status: fix independently diagnosed, local patch prepared; phone APK still HOLD.

## Owner screenshot, 21:10
Owner's Galaxy S8 Termux LAB04 run stopped at `LIL_BAKER: BUILD_BLOCKER=COMMAND_FAIL_69: /data/data/com.termux/files/home/GPOS/LilBaker_KeyGen/bin/zipalign`. Pacemaker: `~/GPOS/LilBaker_KeyGen/runs/LAB04_20261025_210803/PACEMAKER_KEYGEN_LAB04.json`. This is after overcoming source + approved-icon gate and reaching `zipalign` invocation. The APK has not been signed or installed.

## Genuine source inspection, no Github
Recovered `gpos-s8-media-source-v1` deployed Supabase function v4, embedded `ALIGN_GZ` payload; decompressed 3,389-byte original `zipalign_compat.py` source. Exact helper SHA256: `3712f3e2e12a0fb4b02a4e6ffa73a2b860e3dbacc10c46fcaba053ab4d4d06eb`. The tool requires exactly `['-f','-p','4']` before input/output. The live KeyGen v7 builder calls `['-f','4']`.

## Independent bounded QA
On disposable synthetic ZIP/APK-like archive, calling the recovered helper with `-f 4` exits 69 with `ZIPALIGN_HOLD supported usage: zipalign -f -p 4 INPUT OUTPUT`; calling `-f -p 4` exits 0 with `GPOS_ZIP_ALIGN_DEBUG_PASS`. This is not Android physical QA or official Android SDK zipalign conformance.

Surgically patched builder source once: original v7 SHA256 `8a36f8fdb705633b68e05bfa40798455a50b6c0d9591944e06fecc4bf2f61f9e` -> local repaired v9 `5d919ed22495b8655aa3a7877935721f03873c135e8bc31a263ebdf2c369fe66`. Exactly one argument added (`'-p'`), Python parsing passes, other sources and original icon unchanged.

Preexisting lil-baker launcher SHA256 `d8bfe50d42d29192fac191c9bf9a0f670b87b05553c92488dd02335b7ed319e1`. A hash-gated local Termux patch+`do_build` command is ready for Owner execution. Does not fetch source ZIP or invoke GitHub or install APK. Cloud Lil Baker remains version 7; prior attempted cloud v8 deployment was blocked by safety controls and not retried. No future cloud modifications planned.

## GPOS crew evidence
Chef: used existing Bakery route, no competing builder. Luigi/Mario: isolated compatibility contract. Donkey: confirmed exact CLI mismatch and positive/negative synthetic runs. Marusya: this bounded receipt. Farnsworth: source/function comparison. These labels do not imply independently executed agents.

## Strict limits
No Android v9 build yet; next allowed action is Owner running local hash-gated patch and exactly one native build. Disposable debug signing is not a permanent production signing key. Preserve BETA, the original icon and full Owner key custody/production release HOLD.
