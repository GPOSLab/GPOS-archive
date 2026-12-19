# GPOS Original Personal Media Player — Recovery Batch 02
**Date:** 2026-10-22, America/Toronto. **Status:** source archaeology PASS / full source restoration HOLD / fresh Android build HOLD.  
**Stage:** **2 / 5 — original Android source restoration IN PROGRESS.** This is a stage position, **not** 40% product completion.

## What was actually recovered and verified
- Original personal Android code-16 package identity `com.gpos.mediaplayer` maintained, separate from commercial `com.gpos.rcplayer` and Retro Grand Console.
- **Two more original source files** recovered as exact historical source-write bytes: `AndroidManifest.xml` (3,328 bytes) and `GposMediaSessionCallback.java` (1,265 bytes). Their SHA-256 fingerprints match independent server-side digests. The manifest identifies package `com.gpos.mediaplayer`, version 1.0/code 16, and parses as XML offline.
- Seven total original source specimens now available locally: previous five plus these two. Every ZIP entry individually re-hashed, fresh extracted and checked.
- Latest successful write receipts have 65 original source paths. **64/65** base64 strings are syntactically valid; one historic `.webp` is truncated and quarantined. **16** distinct Java class paths are identified, but only **two** Java source specimens are presently copied into the deliverable.
- Historical XML: **32/32** latest successful write XML payloads were confirmed well-formed **in a read-only database computation**; this does not establish an Android resources compile.

## Readback differences investigated rather than ignored
Of 18 source paths with readback timestamps *after* the latest recorded successful write:
- **4/18** are byte-for-byte identical.
- **13/18** differ only by trailing whitespace, usually the final newline; semantically identical as plain text, but forensic originals and reads remain distinct.
- **1/18** is genuinely different: `res/layout/activity_main.xml`. Historic WRITE is 31,075 bytes, SHA-256 `f4ea0c6b8f5a8bf2bd1b6ad62c093f9d8066f94dd82dd0e08b0176e0cddf897e`; later historic READ is 32,013 bytes, SHA-256 `6a4f22927ed5bfd6bdd85e0e8149daabcfb2fe8b809aeeb258368890da20df7f`. The later layout contains additional/altered player controls and retro visual elements; both parse as XML, and neither is silently substituted into an alleged final checkout.
- Additional 9 readbacks exist but predate the last recorded successful write for that path. These do not validate the later written bytes.

## Known dependency and release blockers
- Source assembly incomplete (seven local exact files vs 65 recorded write paths; historical original protection receipt counted 102 files in a different source tree snapshot, so no dishonest 7/102 or 65/102 completion percentage).
- Original `deps/libvlc-all-3.7.6.aar` is **not recovered / not hash-qualified**. From the saved build script the AAR supplied Java classes and ARM64 native libraries (`libvlc.so`, `libvlcjni.so`, `libc++_shared.so`).
- Original `gpos-apk-build.sh`, compatible Android toolchain, actual original APK bytes, debug signer and code-16 fresh playback runtime are not recovered or proven here. No installation or signing attempted.
- September 30 Grandpa rollback was historically verified but predates October 2 repair; no Grandpa or protected backup was opened.

## Donkey Lab / independent checks
- 7/7 original historic source file SHA-256 checks PASS, verified in this container.
- XML parse and code-16 package/version contract for recovered manifest PASS.
- ZIP CRC plus fresh extract/byte equality PASS.
- Offline importer previous 9-test suite re-run separately; direct full 65-file export HOLD since historical SQL data cannot be transferred to local container automatically through the present read-only connector route. The saved SQL is an exact SELECT-only export recipe; it has not itself materialized missing bytes.
- A manually transcribed attempted extra file was independently **rejected by SHA-256** before acceptance; the rejected candidate was not included. This is a successful tamper/incorrect-transcription guard, not a new source file.

## Decision and next stage
**GPOS:** recover original source and libVLC dependency before touching build or design. **DM:** agree; 13 whitespace-only conflicts are now closed as substantive blockers, but the actual layout variant and missing dependency bytes remain real HOLD.

**NEXT:** Transfer latest valid successful write/read source rows through a qualified, user-approved export path to the disposable offline importer; preserve source-path hashes and both versions of `activity_main.xml`. Verify libVLC AAR identity, native libs and builder separately. Only after full source integrity proof proceed to stage 3: disposable signed **lab** APK build, followed by real audible Android QA under separate Owner gate.

**GPOS WILL DO:** no automatic/background work; work continues in this chat only when tasked. **YOUR ACTION RIGHT NOW: NOTHING.** KeyGen and production untouched. No new Bone/XP.
