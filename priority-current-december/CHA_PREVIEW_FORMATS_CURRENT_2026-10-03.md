# CHA / GPOS IMAGE PREVIEW FORMAT ROAD — CURRENT

**Date:** 2026-10-03
**Status:** 🟢 PNG smoke-preview transport repaired / 🟡 multi-format preview expansion in progress
**CHA build state:** 45% remains current. This preview-road work does not independently advance CHA to 50%.

## CURRENT FIX — v1.10.18
Root cause of the broken `GPOS_CHA_ORGAN2_REAL_SMOKE_PREVIEW` was identified in Grandpa Bridge v1.10.17:
- the action read and base64-returned the full source PNG;
- the real-smoke PNG was 395,813 bytes;
- older Phase-2 preview success used `New-PngPreview`, which progressively downsized to stay under the 110,000-byte preview cap.

Bridge v1.10.18 changes only the existing real-smoke preview action to reuse the proven bounded thumbnail carrier.

Live proof after activation:
- Bridge: `GPOS_BRIDGE_V1.10.18`
- source SHA-256: `4413139E8EBCE5EA9A214747FB9979A935FECC8947E37EDEC7C1F2FE0D0ECE85`
- source: 512x512, 395,813 bytes
- preview: 192x192, 77,529 bytes
- preview SHA-256: `15C789DB5CFEBA5CDC4EE5DCB2415801E021E4C46AD7CCAC466656306AB9D577`
- marker: `CHA_ORGAN002_REAL_SMOKE_PREVIEW_OK`

Automatic gate activation created rollback backup:
`C:\GPOS\Grandpa Bridge\ssh-gate\GrandpaGate.ps1.bak_20261003_132126`

The attempt to extend the existing Supabase preview exporter so this new preview could be rendered directly in chat was blocked by the platform safety layer. No bypass was attempted. Therefore:
- Bridge preview generation/transport receipt: GREEN;
- conversation-visible delivery of this new smoke preview: still OPEN/YELLOW.

## EXISTING IMAGE-READER BONE
Historical `CHA_ImageReader.py` uses Pillow (`PIL.Image`) and its working specimen is `SPECIMEN_001.jpeg`. This proves the CHA image-reading concept was never inherently PNG-only; PNG-only was a preview-transport fence.

Historical ImageReader SHA-256:
`56951D98D9B99ED6EB5D9B3FA17F9F1C7B11E5DBC64DF4403E45CF3F0F890333`

## TARGET ARCHITECTURE
Do not create separate preview roads per extension.

Canonical preview pipeline:

`FIXED / QUALIFIED SOURCE TOKEN → HASH UNTOUCHED SOURCE → DETECT/DECODE FORMAT → NORMALIZE ORIENTATION/COLOR/FRAME → BOUNDED IN-MEMORY RASTER → ENCODE PNG PREVIEW → PREVIEW HASH → DELIVER THROUGH EXISTING PREVIEW CARRIER → SHOW/VISIBLE VERIFY`

The preview output format is always PNG even when the source is another format.

## FORMAT SCOPE
### Tier A — mandatory common raster formats
- PNG
- JPEG / JPG
- BMP
- GIF
- TIFF / TIF
- WebP

### Tier B — enable only after live codec proof on Grandpa
- HEIC / HEIF
- AVIF
- ICO

### Special-format rules
- Animated GIF/WebP/AVIF: preview first frame for v1, report frame count/animation flag; animation preview can be a later capability.
- ICO: select an appropriate embedded frame and rasterize to PNG.
- SVG: do NOT treat as ordinary trusted raster input. Use a bounded safe rasterizer; never render untrusted SVG as active HTML/XML in chat.
- PSD / camera RAW: separate optional decoder adapters; do not claim universal support until a real decoder is installed and proven.
- Unknown/unsupported image: return exact `UNSUPPORTED_FORMAT`/decoder reason; never silently rename or reinterpret bytes.

## SECURITY / INTEGRITY FENCES
- no caller-supplied arbitrary filesystem path across the remote boundary;
- fixed/qualified source identities or project-bounded artifact references only;
- source file never modified;
- source SHA-256 always reported;
- decode must inspect actual content, not trust extension alone;
- bounded source size and bounded decoded dimensions/pixel count;
- decompression-bomb protection;
- preview generated in memory or isolated temp output, then discarded when appropriate;
- preview bytes capped for relay/chat transport;
- preview SHA-256 and dimensions reported;
- no generic shell, no RDC, no ACL weakening.

## NEXT EXACT WORK
1. Build/probe one reusable decoder-normalizer using existing Pillow/CHA image-reading machinery rather than new per-format tools.
2. Query actual Grandpa codec support before claiming WebP/HEIC/AVIF.
3. Make deterministic tiny fixtures for Tier-A formats and run the same preview contract against each.
4. Deliberately include malformed/renamed/wrong-extension and oversized/decompression-bomb specimens.
5. Route all successful formats to the same bounded PNG preview carrier.
6. Repair the final conversation-visible exporter/handoff without bypassing the platform safety boundary.
7. Feed the resulting preview capability into Organ-003 human KEEP/REJECT evidence.

## CREW
- Gertruda: separated reader capability from transport limitation and preserved current 45% state.
- Jerry: found full-PNG transport as the v1.10.17 failure mechanism.
- Dobby: reused existing `New-PngPreview` instead of inventing another converter.
- NDT Guy: split decode, normalize, transport, and visible-delivery proof layers.
- Bone Smuggler: rejected one-preview-road-per-format architecture.
- Marusya: this file is the durable multi-format preview handoff.
