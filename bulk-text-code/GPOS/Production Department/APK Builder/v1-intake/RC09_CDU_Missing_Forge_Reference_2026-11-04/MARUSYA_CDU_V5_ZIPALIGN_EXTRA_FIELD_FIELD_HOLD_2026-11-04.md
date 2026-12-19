# GPOS — CDU v5 ZIP alignment extra-field HOLD / Marusya checkpoint

Date: 2026-11-04 America/Toronto. Original work: CODE16-derived parallel CDU Media Player Android9 TEST, existing Pocket Bakery/Lil Baker / APK Builder v1-intake. Source/UI/signers/original app/installation protected.

## Real screenshot and stage achieved
Owner screenshot `/mnt/data/Screenshot_20261104-135341_Termux.jpg` (1:53 local) captures one real native v5 client invocation with exact pinned client SHA `ff465e21a7a95e877035e3404080f33ac06089f9e2b1156af5e5e92860353750`.
Phone printed: source admission 73 PASS; KeyGen Android35 reuse; pinned VideoLAN 3.7.6 private AAR SHA/ZIP PASS; existing zipalign Python compatibility helper SHA PIN PASS; TOOL002 PRECOMPILE PASS; private UI Forge TEST-only resource alias; 103 generated R symbol guard PASS. Java javac and D8 advanced to zipalign. Warnings: Java deprecated API usage and D8 missing androidx.lifecycle.Observer when desugaring Videolan DisplayManager$1 (not reported fatal at this stage; runtime compatibility unverified). Terminal stopped at `ZIPALIGN_HOLD Corrupt extra field 1e00 (size=673)`. No signed TEST APK, installer, update, release or original-player modification proved.

## Current source inspection
Materialized actual saved v5 native bake script from existing Library (`bake_cdu_one_bun_termux_RC09.sh`, 23,597 bytes) and inspected exact flow: `aapt2 link` -> `javac` -> `d8` -> `jar uf` adds dex/native to unsigned `with-dex.apk` -> fallback `zipalign -f -p 4` Python helper -> NEW private test signing. The helper (`zipalign_compat.py` original pinned SHA 3712f3e2...) uses `zipfile.ZipFile` and raises `ZIPALIGN_HOLD` on Python ZIP extra-field parse exception. It is a debug compatibility adapter, never officially qualified native zipalign.

Synthetic, local isolated reproduction: created a disposable ZIP with a malformed central-directory extra block `0x1e00` declaring 673 bytes but containing only 250; Python ZipFile raised exact `BadZipFile('Corrupt extra field 1e00 (size=673)')`; `unzip -t` and Java jar also rejected this malformed block. This reproduces the ERROR CLASS ONLY. It does not prove which entry/tool emitted malformed metadata on Grandma, or whether the whole APK is invalid versus the fallback reader's intolerance. Do not silently strip fields or forge success.

## Recommended gate, no unauthorized execution
Recover/qualify **native official Termux `zipalign` package** (`pkg install zipalign` on Grandma, by explicit Owner action only) before rerunning the exact pinned v5 source shelf. Official Android Developer docs require zipalign BEFORE `apksigner`; Termux community documentation confirms a dedicated `zipalign` package (external evidence; phone installation and device behavior NOT yet tested). No random third-party binary/curl-pipe install. If native zipalign also rejects the staged file, STOP, inspect the specific original `with-dex.apk` central extra headers read-only rather than another build/retry loop. Do not claim native `zipalign` guarantees acceptance of corrupted ZIP headers; signing/installation remain Owner-gated. Avoid modifying existing cloud v5 function or player merely to mask parser error.

## Roles and commands on actual work card
- HOLD YOUR HORSES: stop new heavy phone attempts after this failed v5 run; no auto continuation.
- WRONG DOOR, MATE: failure is ZIP packaging/compatibility, not Android35, source refs or the original player.
- PAWS OFF EVERYTHING ELSE: original protected source/signer/personal music/install untouched; any future toolchain install is a new explicit Owner action.
- Jerry: local exact source read and scoped tool-vs-task diagnostic effect (not an autonomous listener); Shaun: recurring zipalign reliability fault open; TOOL002: checked actual phone staged precompile receipt; Hermes: reuse established October 25/28 issue and add current failure as learning candidate; Marusya: this exact handoff.

## Current decision and next action
GPOS: ORANGE narrow ZIPALGIN packaging failure, GREEN precompile evidence, PURPLE installer/release HOLD. DM: recommend one trusted native Termux zipalign path rather than repeated Python patching, pending owner authorization; possibility of malformed staged APK remains unproven.
Current cloud `gpos-s8-cdu-test-bake-v1` v5 ACTIVE, unchanged by this inspection. No device action, installation, cloud edit, compilation, or signed APK created here. Next: Owner can authorize native Termux zipalign installation (a real package change) and perform one resumed v5 test; if rejected, inspect the specific unsigned APK from existing scratch *read-only* before any further modifications.

## BONE WATCH / MINING FINDINGS
Dedupe candidate: 'debug-compatible ZIP aligner passed synthetic tests but rejected full native AAPT2/JAR APK's malformed ZIP extra field'. Prior known zipalign recurrence and premature green preflight claims are existing R-014F/TOOL002/Hermes material. No new Bone/XP.
