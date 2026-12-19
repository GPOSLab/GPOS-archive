# GPOS Pocket Reader — TEST01 — 2026-11-23

## Proof boundary
Native Java Android source authored in ChatGPT sandbox. NOT compiled on S9, NOT signed, NOT installed, NOT printer-tested. Existing Termux/Lil Baker exact build recipe and test-signing identity must be recovered before native bake. Do not replace working builder or install SDK automatically.

## Function
Android ACTION_OPEN_DOCUMENT, read-only PdfRenderer, page navigation, zoom, Android PrintManager / PrintDocumentAdapter, Android system printer selection. PrintedPdfDocument rasterizes selected pages to print-output PDF according to Android media size. No INTERNET, storage or printer permissions; no ad/cloud dependencies.

## Known TEST01 limitations
- One-page-at-a-time reader (page buttons), not continuous multi-page scrolling. ScrollView supports vertical scrolling within zoomed page, but pinch zoom not yet implemented.
- Rendering happens on UI thread; very complex PDFs may pause the interface.
- Print output rasterizes PDF pages, which may soften fine text and increase spool size; this is not lossless vector printing.
- Copies and printer availability are managed by Android's print service, not app code.
- Print page-range and media/orientation handling require real Android acceptance; output page numbering and page-range negotiation vary by print service.
- Password PDFs are rejected; no password entry UI.

## Existing S9 Bakery integration
Import this `app/src/main` into the existing verified native Android build road, keeping the existing build toolchain, platform JAR discovery, and approved TEST signing identity. If existing Lil Baker uses a different package/manifest convention, reconcile package identity before build. Do not generate a fresh signing key. Compile and sign only through an identified authorized existing test route. Record actual APK SHA-256, signing certificate fingerprint, permissions, package ID, artifact shelf readback, and build log.

## Owner test — after separate install GO
1. Open a known two-page PDF via Android picker; page navigation and zoom; confirm source file unchanged.
2. Print; select installed Wi-Fi print service/printer; check page range, copies, A4/Letter, portrait/landscape.
3. Confirm paper output, orientation and text legibility. Cancel job, disable printer service, open damaged/password-protected PDFs, revoke access and retry.

## Marusya handoff
KEEP: existing GPOS Bakery, signed test identity, working S9 Termux path, protected sources.
NEW: isolated TEST01 native Java candidate source and source-level checks.
HOLD: actual build, signer verification, shelf readback, install, printer output.
NEXT: recover exact current S9 Lil Baker recipe/signing evidence and run one bounded native bake. No new permanent key or release.
