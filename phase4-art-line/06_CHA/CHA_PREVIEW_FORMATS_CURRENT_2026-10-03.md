# CHA / GPOS IMAGE PREVIEW FORMAT ROAD — CURRENT

**Date:** 2026-10-03  
**Status:** 🟢 Tier-A common raster preview 6/6 live-proven / 🟡 Tier-B AVIF+ICO live proof interrupted by transient Grandpa SSH loss / 🟡 chat-visible smoke preview delivery still open  
**CHA build state:** 45% remains current. This preview-road work does not independently advance CHA to 50%.

## CURRENT LIVE STACK
- Grandma Relay: **V43**, marker `GPOS_GRANDMA_RELAY_CLIENT_V43_CHA_PREVIEW_FORMATS`.
- Relay43 SHA-256: `1CB0E5131D448833EDED0341F3E4A42B5697C2997CBFFFF92D24824F9F828FEF`.
- Relay42 remains preserved rollback.
- Grandpa Bridge: **v1.10.19**.
- Bridge v1.10.19 staged SHA-256: `E9E638570DB31A608609CA0293AAE99F94F7580706286383B83BF72507DF2C7E`.
- Bridge delegates to pinned base SHA-256 `7B90C806AD263AAA7EC57E445508AE85473CDC52501640EE00E7C5BB3CEE61BA`.
- RDC was not used.

## PNG SMOKE PREVIEW REPAIR — GREEN
Bridge v1.10.18 fixed the real-smoke preview by reusing the proven bounded thumbnail carrier instead of base64-returning the full 395,813-byte PNG.

Live proof:
- source: 512x512, 395,813 bytes;
- source SHA-256: `4413139E8EBCE5EA9A214747FB9979A935FECC8947E37EDEC7C1F2FE0D0ECE85`;
- preview: 192x192, 77,529 bytes;
- preview SHA-256: `15C789DB5CFEBA5CDC4EE5DCB2415801E021E4C46AD7CCAC466656306AB9D577`;
- marker: `CHA_ORGAN002_REAL_SMOKE_PREVIEW_OK`.

The final conversation-visible exporter/handoff for this new smoke preview remains open because the attempted cloud-exporter modification was blocked by the platform safety layer. No bypass was attempted.

## ORGAN-003 PREVIEW FORMAT PROBE v1 — EXACT SPECIMEN
Path:
`C:\GPOS\Projects\STANDALONE\Crooked Hand Artist\REANIMATOR_LAB\ORGAN_003\TESTS\cha_preview_format_probe_v1.py`

Bytes: 3,062  
SHA-256: `C87DB77B1C63C13BEE74EF386583102B1AFDC0EE72A70B310800C46193AD1FEF`

Artifact Bridge RESET → 4 chunks → COMMIT → bounded COPY → independent destination HASH all completed GREEN.

## TIER A — COMMON RASTER FORMATS — 6/6 GREEN
All six formats were generated as deterministic in-memory fixtures on Grandpa, decoded by Pillow from their actual bytes, normalized through the same first-frame/RGB path, and re-encoded as PNG previews.

1. PNG — GREEN / detected PNG.
2. JPEG/JPG — GREEN / detected JPEG.
3. BMP — GREEN / detected BMP.
4. GIF — GREEN / detected GIF; two-frame animated fixture; first frame normalized; animation flag true.
5. TIFF/TIF — GREEN / detected TIFF.
6. WebP — GREEN / detected WEBP.

Final marker: `CHA_PREVIEW_FORMATS_GREEN COUNT=6`.

Additional negative/integrity proof:
- content sniffing: GREEN — JPEG identified from bytes, not extension;
- malformed bytes rejection: GREEN;
- oversized/pixel guard policy: GREEN;
- Pillow features: JPEG=true, zlib=true, libtiff=true, WebP=true.

## TIER B — CURRENT CODEC DISCOVERY
Grandpa/Pillow registration probe returned:
- AVIF: registered=true;
- ICO: registered=true;
- HEIC: registered=false;
- HEIF: registered=false.

Registration is NOT treated as runtime proof. AVIF/ICO require actual encode/decode/normalize proof before promotion. HEIC/HEIF are currently unsupported on this Grandpa Pillow environment unless a separately qualified decoder is added later.

## TIER-B v2 PROBE — CURRENT HOLD / PRESERVE GREEN
A v2 probe was prepared to run actual AVIF and ICO encode→decode→normalize tests while preserving the 6/6 Tier-A regression set.

Candidate v2 artifact:
- bytes: 3,874;
- SHA-256: `5C783382BC6BC07C806633AE959CCA4D7135D8E01696646EC3435B07DBD615A4`;
- intended artifact name: `cha-preview-format-probe-v2-20261003.txt`.

The first v2 Artifact Bridge RESET hit a fresh transient SSH timeout to Grandpa (`100.86.40.101:22`, exit 255). The next two queued chunks also timed out before any valid RESET receipt existed; later queued tail commands were still draining when this checkpoint was written.

Therefore:
- Tier-A 6/6 GREEN is preserved and not rerun/revoked;
- no claim is made that the v2 artifact was committed;
- no claim is made that AVIF or ICO is live-proven;
- do not replay the whole transfer blindly;
- requalify Grandma→Tailscale→SSH→Grandpa first, then restart the unique v2 artifact at RESET because no RESET receipt was earned.

## CANONICAL PREVIEW ARCHITECTURE
`FIXED / QUALIFIED SOURCE IDENTITY → HASH UNTOUCHED SOURCE → DETECT/DECODE ACTUAL CONTENT → NORMALIZE ORIENTATION/COLOR/FIRST FRAME → BOUNDED IN-MEMORY RASTER → ENCODE PNG PREVIEW → PREVIEW HASH → EXISTING PREVIEW CARRIER → SHOW / VISIBLE VERIFY`

Rules:
- source file never modified;
- extension is not trusted as format proof;
- bounded source size and decoded pixel count;
- decompression-bomb protection;
- animated formats use first frame for preview v1 and report animation/frame count;
- all preview carriers are PNG;
- no caller-supplied arbitrary Grandpa path;
- no generic shell;
- no RDC;
- no ACL weakening;
- unsupported codecs return an explicit reason rather than silently renaming/reinterpreting bytes.

## NEXT EXACT WORK
1. Let the failed/stale v2 queue drain; do not count failed chunks as progress.
2. Re-prove the real Grandma→Grandpa mission path.
3. Retry v2 from RESET because RESET did not succeed; then transfer only the v2 artifact once.
4. Copy/hash the v2 probe to the fixed Organ-003 TESTS shelf.
5. Update the existing `GPOS_CHA_PREVIEW_FORMAT_TEST` fixed action to the v2 hash/path without adding another Relay verb.
6. Run actual AVIF and ICO encode→decode→PNG-normalization proof.
7. Keep HEIC/HEIF unsupported unless a real decoder is installed and independently qualified.
8. Later handle SVG through a bounded rasterizer (never active HTML/XML), and PSD/RAW through optional decoder adapters.
9. Repair the final chat-visible delivery seam before visual Owner KEEP/REJECT is required for Organ-003 / 50%.

## CREW RECEIPT
- Gertruda: preserved 45% CHA state and separated codec registration from runtime proof.
- Jerry: found the v1.10.17 full-PNG transport failure, then identified the phone Relay allowlist seam for the new test action.
- Dobby: reused the bounded PNG preview carrier and the proven Artifact Bridge instead of inventing per-format roads.
- NDT Guy: kept decode, normalize, transport, visible delivery, and human visual acceptance as separate proof layers.
- Plastic Surgeon/Reanimator: transplanted only the fixed format-probe specimen into Organ-003 after exact hash verification.
- Bone Smuggler: rejected one-tool-per-extension architecture and rejected claiming AVIF/ICO from registry presence alone.
- Marusya: this file is the durable current preview-format handoff.
