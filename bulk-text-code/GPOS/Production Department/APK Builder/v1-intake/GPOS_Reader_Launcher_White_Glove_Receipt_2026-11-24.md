# Pocket Reader — Barrymore launcher reinspection, 2026-11-24 Toronto
Owner GO: refine launcher and compare before bake. FIX06 source and recipe remain HOLD; no integration, installation, release, menu redesign or Image Creator.
Parent archive SHA256 1a2fd03c7b8b745ba15fdf404732c7ba9bf6865d78eb285b24a26f34d12c243c unchanged. Original 160px launcher extracted from exact parent archive. Existing vector master not recovered; manually traced document/fold/ink geometry from original raster and used genuine Blue Dragon family-system polygon/line and model.pathData (8 paths). Rounded casing/recess/ticks are authored SVG primitives, not a full Blue Dragon family export. Actual recovered Gecko/Chameleon v0.2.0 generated four 512px material maps with recorded recipes. Custom compositing uses scale-limited relief, lighting, reduced grain, and exact original alpha on final 160px asset. Color/line weights/inner geometry adjusted by assistant to make difference visible; approximate identity, not identical internal geometry. Master512 is preview/export source, not original. No full Blue Dragon QA, native launcher masking or Owner artistic approval yet.
Actual comparison viewed locally. Original alpha exact at 160px. Sizes 160/96/48/32 inspected in comparison; 96px approximates earlier Samsung screenshot, not a live Android result. Pixel difference is evidence of magnitude, not aesthetics. Metrics:
```json
{
  "160": {
    "mean_abs_rgb_delta": 31.18,
    "percent_pixels_delta_gt_12": 41.2
  },
  "96": {
    "mean_abs_rgb_delta": 30.42,
    "percent_pixels_delta_gt_12": 43.6
  },
  "48": {
    "mean_abs_rgb_delta": 27.52,
    "percent_pixels_delta_gt_12": 49.2
  },
  "32": {
    "mean_abs_rgb_delta": 23.03,
    "percent_pixels_delta_gt_12": 52.9
  }
}
```
Candidate 160px SHA256 a03a372785c9522600a0f92bcda03671d50bd619607d006e9cfa6031598446ea
Next: Owner compare/approve or reject; then integrate approved asset into new isolated source, reconcile unresolved menu glyphs, and run matching requirements QA before bake. FIX06 previously prepared source is protected. Barrymore White Glove manual inspection only; no autonomous run. Bone candidate: target-size comparison before approval, dedupe pending.
