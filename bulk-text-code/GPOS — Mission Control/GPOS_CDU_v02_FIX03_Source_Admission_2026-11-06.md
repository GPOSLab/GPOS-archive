# GPOS CDU/Froggy v0.2 — FIX03 source-admission and pipe contract checkpoint

**Date:** 2026-11-06, Toronto. **Scope:** existing GPOS Production / APK Builder / Froggy RC15; source-only and read-only service review. Does not replace CURRENT or constitute a deployment.

## In My English
The exact approved 153,279-byte source **was verified** from the indexed GPOS Library source in memory using an independently checked SHA-256 implementation. Its embedded 94,634-byte source bundle independently matched its approved SHA-256. All eight adaptation anchors identified from the original build script occurred exactly once. This removes uncertainty about whether FIX03 is pointed at a different source version. It does **not** mean that an approved raw source file has been transferred to the container or Grandma.

## Source identity — newly verified this turn
- Approved original recipe length **153,279 bytes**, SHA-256 **9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51**: **MATCH**.
- Original embedded v0.2 ZIP length **94,634 bytes**, SHA-256 **0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73f6ea56**: **MATCH**.
- Unique ZIP begin/end markers **PASS**; eight key adapter anchors exactly one each **PASS**.
- This byte verification occurred inside the read-only Files data context, not on Grandma. The raw source is **not staged as a file** in the current container due to the earlier explicit raw materialization refusal.

## FIX03 actual local code change
- Preserved FIX02 original at `/mnt/data/gpos_v02_pipe_adapter_FIX02.py`.
- Wrote guarded successor `/mnt/data/gpos_v02_pipe_adapter_FIX03.py`.
- Corrected misleading local SDK35 scratch qualification label: the checks prove structural ZIP CRC/resource classes, **not** a pinned SHA of the SDK jar. No fabricated cryptographic proof.
- Independently validates every embedded-source member against the source receipt's per-file size and SHA-256; rejects ZIP duplicate names, absolute paths, Windows backslashes, traversal, symlinks, oversize members.
- Every production transformation now runs `bash -n` on both generated bake and client scripts **before** staging outputs. These are syntax checks, not execution.
- Retains existing S8 Hands authentication/header contract, versioned `/v02` proposed paths, original v0.1 routes unchanged, old v0.1 APK hash/signer lineage guard, local dependency reuse/no public fetch, canonical Termux shared-storage symlink fix, TEST-only staging/no install.

## Executed checks and limitations
- `python -m py_compile`: **PASS**.
- `test_v02_adapter_FIX03.py`: **26/26 local synthetic checks PASS**, including eight additional security and syntax-contract checks. The test's fake APK source is **not** the signed-off 78-file original.
- No native Android build, real v0.2 module packaging, authenticated HTTP GET, phone command, cloud deployment, installation or release.
- Connected `get_edge_function` on current Supabase service this turn confirmed the existing service ACTIVE **v8** with the old `/bundle`, `/bake.sh`, `/client.sh`, `/finish-v5.sh` contract. It is not proof of a v0.2 endpoint.
- Earlier cloud deploy tool-safety block remains binding; no retry or alternative path used.

## Current handoff
**GPOS verdict:** 🟢 authentic source fingerprint and improved local adapter integrity; 🟡 local repair candidate, not a qualified native APK; 🟠 authenticated v0.2 delivery absent; 🟣 original, signer, install and release stay protected.

**DM verdict:** Agrees. No further synthetic polish should be represented as the actual solution. The next productive operational step needs authorized source materialization **and** an authorized supported update of the existing source-serving pipe. Neither has been obtained. Do not tell Owner to download, courier or repeat phone diagnostics as a substitute.

**Jerry:** Keep visible distinction between exact source integrity, local generator tests, deployed HTTP route and Grandma native build.
**Marusya:** Local FIX03 receipt only; external CURRENT durable home not updated by this chat.
**Bone Watch:** Candidate: archive member receipt hashes should be verified independently; avoid misleading 'pinned' terminology when only structure+CRC checked. No new Bone or XP granted.
