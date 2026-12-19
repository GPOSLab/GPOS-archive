#!/usr/bin/env python3
"""WünderKinder — Drawing Lesson 001, the first original smile.

Pure-Python standard-library vector-geometry and PNG raster output.
No neural network, pretrained model, external image generator or Pillow is
used by the engine. This is a deterministic rendering lesson, NOT AI training.

Protected reference concept art is read-only and is not loaded or overwritten.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import struct
import zlib

OUT = Path(__file__).resolve().parent
WIDTH = HEIGHT = 512
INK = (116, 85, 199)  # soft violet, close to the concept's smiley colour

# Own geometry in a square 512 x 512 coordinate plane. This intentionally
# resembles a 90-degree-clockwise rotated :-) : two round dots at the top,
# short central dash/nose, and the curved ')' as a U-shaped smile below.
EYES = ((172.0, 166.0, 33.0), (340.0, 166.0, 33.0))
NOSE = ((256.0, 233.0), (256.0, 261.0), 8.5)
SMILE_START = (119.0, 322.0)
SMILE_CONTROL = (256.0, 466.0)
SMILE_END = (393.0, 322.0)
SMILE_RADIUS = 12.0


def clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def distance_to_segment(x: float, y: float, a: tuple[float, float], b: tuple[float, float]) -> float:
    ax, ay = a
    bx, by = b
    vx, vy = bx - ax, by - ay
    scale = vx * vx + vy * vy
    if scale == 0:
        return math.hypot(x - ax, y - ay)
    t = max(0.0, min(1.0, ((x - ax) * vx + (y - ay) * vy) / scale))
    return math.hypot(x - (ax + t * vx), y - (ay + t * vy))


def quadratic(t: float) -> tuple[float, float]:
    u = 1.0 - t
    return (u * u * SMILE_START[0] + 2 * u * t * SMILE_CONTROL[0] + t * t * SMILE_END[0],
            u * u * SMILE_START[1] + 2 * u * t * SMILE_CONTROL[1] + t * t * SMILE_END[1])


def paint_circle(mask: bytearray, cx: float, cy: float, r: float) -> None:
    left = max(0, math.floor(cx - r - 2))
    right = min(WIDTH, math.ceil(cx + r + 2))
    top = max(0, math.floor(cy - r - 2))
    bottom = min(HEIGHT, math.ceil(cy + r + 2))
    for y in range(top, bottom):
        for x in range(left, right):
            coverage = clamp01(r + .5 - math.hypot(x + .5 - cx, y + .5 - cy))
            value = int(coverage * 255 + .5)
            idx = y * WIDTH + x
            if value > mask[idx]:
                mask[idx] = value


def paint_segment(mask: bytearray, a: tuple[float, float], b: tuple[float, float], radius: float) -> None:
    left = max(0, math.floor(min(a[0], b[0]) - radius - 2))
    right = min(WIDTH, math.ceil(max(a[0], b[0]) + radius + 2))
    top = max(0, math.floor(min(a[1], b[1]) - radius - 2))
    bottom = min(HEIGHT, math.ceil(max(a[1], b[1]) + radius + 2))
    for y in range(top, bottom):
        for x in range(left, right):
            coverage = clamp01(radius + .5 - distance_to_segment(x+.5, y+.5, a, b))
            value = int(coverage * 255 + .5)
            idx = y * WIDTH + x
            if value > mask[idx]:
                mask[idx] = value


def render_mask() -> bytearray:
    pixels = bytearray(WIDTH * HEIGHT)
    for cx, cy, r in EYES:
        paint_circle(pixels, cx, cy, r)
    paint_segment(pixels, *NOSE)
    points = [quadratic(i / 120.0) for i in range(121)]
    for a, b in zip(points, points[1:]):
        paint_segment(pixels, a, b, SMILE_RADIUS)
    return pixels


def png_chunk(tag: bytes, payload: bytes) -> bytes:
    body = tag + payload
    return struct.pack('>I', len(payload)) + body + struct.pack('>I', zlib.crc32(body) & 0xffffffff)


def png_from_mask(mask: bytearray, background: tuple[int, int, int] | None = None) -> bytes:
    # PNG RGBA, 8-bit, lossless, optionally matted for reliable preview. PNG writer is ours.
    raw = bytearray()
    for y in range(HEIGHT):
        raw.append(0)  # PNG scanline filter type 0
        for alpha in mask[y * WIDTH:(y + 1) * WIDTH]:
            if background is None:
                raw.extend((*INK, alpha))
            else:
                a = alpha / 255.0
                rgb = tuple(int(a * fg + (1.0 - a) * bg + .5) for fg, bg in zip(INK, background))
                raw.extend((*rgb, 255))
    return (b'\x89PNG\r\n\x1a\n' +
            png_chunk(b'IHDR', struct.pack('>IIBBBBB', WIDTH, HEIGHT, 8, 6, 0, 0, 0)) +
            png_chunk(b'IDAT', zlib.compress(bytes(raw), 9)) +
            png_chunk(b'IEND', b''))


def svg_from_geometry() -> str:
    # Companion vector output expresses the same shapes; SVG displays using
    # any compatible browser. The actual PNG is rasterized independently by us.
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
  <title>WünderKinder — First smile, Lesson 001</title>
  <desc>Two round eyes, a small central dash, and a curved smile. Original simple geometry.</desc>
  <g fill="#{INK[0]:02x}{INK[1]:02x}{INK[2]:02x}" stroke="#{INK[0]:02x}{INK[1]:02x}{INK[2]:02x}" stroke-linecap="round">
    <circle cx="{EYES[0][0]}" cy="{EYES[0][1]}" r="{EYES[0][2]}"/>
    <circle cx="{EYES[1][0]}" cy="{EYES[1][1]}" r="{EYES[1][2]}"/>
    <path d="M{NOSE[0][0]} {NOSE[0][1]} L{NOSE[1][0]} {NOSE[1][1]}" fill="none" stroke-width="{2*NOSE[2]}"/>
    <path d="M{SMILE_START[0]} {SMILE_START[1]} Q{SMILE_CONTROL[0]} {SMILE_CONTROL[1]} {SMILE_END[0]} {SMILE_END[1]}" fill="none" stroke-width="{2*SMILE_RADIUS}"/>
  </g>
</svg>
'''


def sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def main() -> None:
    mask = render_mask()
    png = png_from_mask(mask)
    preview = png_from_mask(mask, (255, 249, 246))
    svg = svg_from_geometry().encode('utf-8')
    png_path = OUT / 'WunderKinder_First_Smiley.png'
    svg_path = OUT / 'WunderKinder_First_Smiley.svg'
    preview_path = OUT / 'WunderKinder_First_Smiley_Preview.png'
    png_path.write_bytes(png)
    svg_path.write_bytes(svg)
    preview_path.write_bytes(preview)
    ink_count = sum(a > 128 for a in mask)
    # Local geometry/process tests (not consumer/device qualification).
    assert png.startswith(b'\x89PNG\r\n\x1a\n')
    assert svg.count(b'<circle ') == 2
    assert ink_count > 9000
    assert all(mask[y * WIDTH + x] == 0 for (x, y) in ((0,0), (511,511), (256,0)))
    assert mask[166 * WIDTH + 172] == 255 and mask[166 * WIDTH + 340] == 255
    assert mask[253 * WIDTH + 256] == 255
    assert mask[391 * WIDTH + 256] > 0
    receipt = {
        'project': 'WünderKinder',
        'lesson': '001 — rounded-eye smile',
        'status': 'local source-only first-render prototype; not AI training; no field/device test',
        'rendering': 'original Python standard-library geometry and PNG writer',
        'external_image_generator': False,
        'pretrained_model': False,
        'output_size': [WIDTH, HEIGHT],
        'transparent_background': True,
        'eyes': 2,
        'checks': 'seven source-local assertions passed',
        'solid_ink_pixels_at_alpha_gt_128': ink_count,
        'source_sha256': sha256(Path(__file__).read_bytes()),
        'png_sha256': sha256(png),
        'preview_png_sha256': sha256(preview),
        'svg_sha256': sha256(svg),
        'protected_reference_touched': False,
        'next_owner_gate': 'approve use in logo or next drawing lesson',
    }
    (OUT / 'WunderKinder_Lesson_001_Receipt.json').write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps(receipt, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
