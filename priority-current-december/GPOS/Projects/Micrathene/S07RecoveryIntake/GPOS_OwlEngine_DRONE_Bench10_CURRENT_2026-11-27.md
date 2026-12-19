# Owl Engine DRONE Bench10 CURRENT — 2026-11-27 Toronto
Archive SHA256 0c799e74c907cc61f2ee220114b82f92aa3fbc3d91b8e430351f0ff3e262037b, 15 members, 2727299 bytes; CRC PASS. Exact B09, B05 and CDU archives preserved, verified SHA and byte equality. B09 CURRENT file_00000000903881f5bb8043a9dc655bc7; B05 file_0000000088f081f58a36236642d53386; shared conversion file_0000000077d481f5827851ad77467501; Grand Review file_00000000a91c81f5ac813c3ef5a307c6; campaign file_00000000404c81f5a05ead88e9089b0f. Game lesson source file_00000000dc2081f59758e8fc777d77b0 and expedition final file_00000000c4fc81f5af72b069a33a5cdf.

# DRONE Bench10 — specialized excerpt raster rendering / 2026-11-27 Toronto
Owner GO: explore applicable game cards; rendering machine first, then Visual Doctor, Adaptive Cockpit and Converter, preserve all. Existing Owl Engine/DRONE campaign only. No APK, native integration, full website renderer, engine swap, spending or protected modification. B remains deferred. BENDER parallel; Reminder/email parked.

Replay `bash replay.sh` in a disposable extracted copy (Java 8 target on installed JDK, Python, Pillow 12.3, NumPy, OpenCV, Playwright, existing `/usr/bin/chromium`, installed DejaVu fonts). No dependency downloads. First launch used default missing Playwright executable and failed; corrected to previously used system Chromium 144.0.7559.96. The final run uses original B05 librarian.js on authored accessible article fixture; excludes known aside/hidden text; no live site or original Actor code. Original B09 precomputed Material Factory/Chameleon surface and Blue Dragon checkmark geometry reused as assets, not rerun generators. Original WK033 Artificial Eye actually executed on known green marker pixels from the rendered output, and rejected deliberately disconnected mask at each profile. Original CDU SharedConversion.Axis used via Java to scale width, margin, text sizes and tile dimensions. Scale is supplied fixture value, not measured Android density. Python draws with Pillow/FreeType, no HTML/CSS rendering for output. No original game code, algorithms or assets reused. Game cards inspire precompute/static layers, bounded tile reuse and modular composition. The final header static layer is precomputed for all three comparison modes, excluding setup from measured time. Direct visible painting is the comparison, not whole-page redraw. 6 tile LRU keyed by scene object identity; cache resets on new scene. Fonts and images are treated immutable by controlled caller, not deeply enforced; tile/header sizes assumed stable for same scene; no concurrency. Plain ASCII excerpt only, text lines and word split; no Unicode, rich HTML, selection/copy, hyperlinks, images from page, accessibility, video, web forms or script execution. Long-token splitting is visual only, not certified exact reconstruction. Document bounds limited, full command list scanned for every paint. No host CPU, peak RSS, native RAM/battery or scrolling FPS measurement. Cache RGB payload alone excludes Pillow overhead and viewport/header/other allocations. Same author, no independent QA. Initial 568-assertion run retained; final 574, including 78 direct vs tiled cached and uncached frame pairs pixel-identical, bounds, cache cap, new scene reset, 3 known marker checks plus 3 negative masks. No general Visual Doctor or actual Adaptive Cockpit extension yet. Timing medians 5 sequences per mode/profile, fixed mode order, no randomized runs; no extrapolation to Android. See results.json. Preserve original archives, initial code/results and final replay.

KEEP bounded renderer hypothesis and real measured cache tradeoff. YELLOW rendering candidate, ORANGE native seams; OBS008 RED unchanged. Campaign 11/24 investigated; partial S01/S03/F11 (coordinate-scale recipient proof in excerpt raster, not on-demand browser calculation), no new slot/Gold/Purple/XP/Bone. Next: Visual Doctor + actual viewport scale/origin/identity + UI Forge, then Adaptive Cockpit and Converter on-demand browser task, independently compare and test. Ad Forge exact source remains to recover; Simpsons abilities as functional design ingredients still proposed, not autonomous agents. Preserve Silver Owl and working radio/DetiOnline, installed signer and data; native gates unchanged.

## Exact results
```json
{
  "assertions": 574,
  "chromium_extractor": "144.0.7559.96",
  "pillow": "12.3.0",
  "extracted_text_sha256": "2ca0e9c5d853fdc5c78e382f38aa03be392c105c3ea457ed3a9c5b0eb6207f95",
  "profiles": [
    {
      "css_width": 280,
      "scale": "2",
      "raster_width": 560,
      "height": 7544,
      "viewport_height": 600,
      "frames": 26,
      "direct_draws": 292,
      "uncached_tile_draws": 496,
      "uncached_tiles": 54,
      "cached_tile_draws": 83,
      "cache_hits": 45,
      "cache_misses": 9,
      "cache_peak_rgb_bytes": 5160960,
      "median_ms": {
        "direct": 493.52,
        "uncached_tiles": 970.55,
        "cached_tiles": 165.43
      },
      "marker_iou": 0.9937888198757764
    },
    {
      "css_width": 360,
      "scale": "1.5",
      "raster_width": 540,
      "height": 4890,
      "viewport_height": 450,
      "frames": 26,
      "direct_draws": 293,
      "uncached_tile_draws": 524,
      "uncached_tiles": 54,
      "cached_tile_draws": 85,
      "cache_hits": 45,
      "cache_misses": 9,
      "cache_peak_rgb_bytes": 3732480,
      "median_ms": {
        "direct": 484.02,
        "uncached_tiles": 960.02,
        "cached_tiles": 161.39
      },
      "marker_iou": 0.9980952380952381
    },
    {
      "css_width": 740,
      "scale": "1",
      "raster_width": 740,
      "height": 1820,
      "viewport_height": 300,
      "frames": 26,
      "direct_draws": 277,
      "uncached_tile_draws": 510,
      "uncached_tiles": 57,
      "cached_tile_draws": 100,
      "cache_hits": 44,
      "cache_misses": 13,
      "cache_peak_rgb_bytes": 3409920,
      "median_ms": {
        "direct": 576.64,
        "uncached_tiles": 1091.33,
        "cached_tiles": 237.83
      },
      "marker_iou": 1.0
    }
  ],
  "scope": "ASCII plain text fixture, desktop software rasterization, no live browser or Android integration"
}
```
