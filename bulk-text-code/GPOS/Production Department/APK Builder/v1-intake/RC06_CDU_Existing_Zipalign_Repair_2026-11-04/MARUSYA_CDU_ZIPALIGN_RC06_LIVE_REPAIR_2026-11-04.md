# GPOS — CDU Media Player one-bun Bakery RC06 ZIPALIGN Repair / Marusya current checkpoint

**Date:** 2026-11-04, America/Toronto  
**Workstream:** Existing CDU Media Player Android / code-16 protected source / Pocket Bakery / Lil Baker.  
**Owner authority:** Existing GO to bake one protected TEST app, plus explicit Owner approval to deploy only `gpos-s8-cdu-test-bake-v1` as a new authenticated TEST shelf; ongoing Owner instruction to fix engineering issues autonomously within previously authorized scope. No production signing, installation, original-player replacement, or new broad worker privileges.

## My English — observed real device event

Owner screenshot `Screenshot_20261104-114556_Termux.jpg`, real Samsung Galaxy S8 / Android 9 Termux at **11:45 local**, shows a successful fetch and checksum-gated run of the authenticated CDU client up to native build preflight, then **`CDU_BAKE_HOLD=existing compiler missing zipalign`**. This means no native APK compile, signer, or installed-app change. It does not prove any other tools are absent; the bash script stopped at the first missing check.

## Reused established gear

Historical `GPOS_KEYGEN_LIL_BAKER_ZIPALIGN_ROOT_CAUSE_2026-10-25.md` identified the exact existing `zipalign_compat.py` already embedded in the still-ACTIVE `gpos-s8-media-source-v1` function version 4. Recovered compressed `ALIGN_GZ` from read-only get-edge-function, decompressed original source, independently matched **3,389 bytes** SHA-256 **`3712f3e2e12a0fb4b02a4e6ffa73a2b860e3dbacc10c46fcaba053ab4d4d06eb`**. Its accepted command is `zipalign -f -p 4 INPUT OUTPUT`, matching CDU; it is an isolated debug alternative, not a claim of official Android SDK conformance.

## Surgical repair in EXISTING isolated function

RC06 copied the previous RC05 source into a new disposable working directory. In the existing Termux `bake_cdu_one_bun_termux.sh`, removed the required-on-PATH `zipalign` from the early command checklist; after verified staging scratch creation, it embeds the previously validated exact helper in **private, new, unique scratch**, verifies helper SHA, writes an executable `zipalign` wrapper in the scratch bin and prepends bin to `PATH` **only in that build process** when native `zipalign` is missing. If the original native tool exists, nothing changes. No persistent PATH modification, source repackage, original app/signing key touch, installation, or new cloud endpoint was made.

Original 74-member code16 CDU source carrier ZIP was **not changed**: SHA-256 **`f03beeb0ae1b5b66bcfbd71753bf5ca66df12e27f54e3e9c1eebe64af9e91505`**. New native bake recipe SHA-256 **`240f041634f2a9bfce6d037d7f156737fa9d427b1019922e1ffd9caebae004ed`**. New client script SHA-256 **`19d90b83c225d75ec230be1b96cb4b6b527434b8ff9fb1cfda9cd37ccd79afba`**. Previous client SHA **`21fbba595812e78630aba7cbda9efb43295b9398fd1f89a6ce58d50431b20251`** is SUPERSEDED and must not be rerun; it will fail the independent pin if fetched from new v2 path.

**Cloud deployment:** The SAME authorized isolated function `gpos-s8-cdu-test-bake-v1` was revised v1→v2, result **ACTIVE**, readback **111,877 source characters exact-match** to saved RC06 Library source; function backend SHA-256 **`1932f323ff87e512a7f6f727bb39da48be2c52ed8dc253ea5e9d10d06d8cfcd3`**. Existing unrelated functions checked after update and retain versions: `gpos-s8-media-source-v1` v4 ACTIVE, `gpos-s8-hands-v1` v5 ACTIVE, `gpos-s8-keygen-lilbaker-v1` v16 ACTIVE, `gpos-s8-micrathene-lilbaker-v1` v3 ACTIVE.

## Actual QA (local, not device)

- `bash -n` revised bake and client PASS.
- Existing authenticated edge handler fixture 10/10 PASS; no real device-key use or cloud-edge HTTP invocation claimed.
- Test APK-like ZIP: exact helper output CRC PASS, 4-byte stored entry alignment and 4096-byte ARM64 `.so` alignment PASS; wrong flags refused exit69; existing output refused exit69. `source bundle` SHA unchanged. No native APK compiled.
- Same-function server readback ACTIVE v2 exact source. **Remote HTTP health/unauthorized GET cannot be independently tested from the current execution host (DNS inaccessible); v2 runtime on Grandma still UNTESTED.**

## NEXT ACTION and hold

**Assistant:** Give user one exact NEW pinned shell command to copy/paste into Grandma Termux. It fetches the same `/client.sh` but **must use new hash `19d90b83...`**. No manual ZIP/Python delivery. The one-shot client downloads authenticated unchanged source carrier and new bake script. Inspect owner-provided result. If any new `CDU_BAKE_HOLD=...` or `CDU_SOURCE_HOLD=...`, treat it as the exact next fault, do not claim APK or tell user to guess. Use established gear and qualified scope to repair.

**Owner:** ONE action: copy new pinned command, paste into Termux and press Enter once; send final screenshot. Do not manually retry old command. Do not install an APK until separate permission and runtime gate.

**Target output when built:** `CDU_TEST_NATIVE_APK=PASS`, parallel package `com.gpos.mediaplayer.cdu`, installer in `Internal storage/GPOS/Downloads/`, checked test copy in `Internal storage/GPOS/APKs/TEST/CDUMediaPlayer/`; independent launcher icon and music playback remain **NOT INSTALLED/NOT TESTED**.

**GPOS OPINION:** 🟢 exact missing zipalign was fixed by reusing the recovered official GPOS helper; 🟡 real phone build pending. **DM OPINION:** agrees, keep distinct between helper synthetic validation and native Android correctness. **Jerry:** previous command pin superseded, no multi-step Owner file shuffling. **Marusya:** v2 is CURRENT, v1 superseded only for CDU shelf; no changes to legacy GPOS provider. **Dobby/Gertruda/Bone Smuggler:** reuse Oct25 failure and helper; appraise existing findings before new Bone or XP.

### 🦴 BONE WATCH / MINING FINDINGS
Existing October 25 ZIPALIGN seam reoccurred due missing environmental preflight in a new build recipe; recover existing pinned helper rather than install another Android package or create another factory. Candidate reusable gate: when testing new build recipes, independently check packaging tools against authentic phone command receipts and carry known tested compatibility tools via secure source. **No Bone/XP issued.**
