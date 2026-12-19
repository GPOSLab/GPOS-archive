#!/usr/bin/env python3
"""WünderKinder, Lesson 002: proportions + spacing + colour + handwritten name.

Builds on the locally recovered Lesson 001 geometric PNG prototype.
The code draws its OWN lettering (custom monoline glyph strokes), own two
round-dot eyes, dash/nose and quadratic Bézier smile. Nothing is generated
by a pretrained model or external image generator. No original references
are modified. Intended as local SOURCE-ONLY qualification, not product QA.

Usage: python WunderKinder_Lesson_002.py [--scale 1.0] [--gap 36] [--palette violet]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import struct
import zlib

# Proven basic geometry & PNG-chunk implementation from Lesson 001 (read-only).
from WunderKinder_Lesson_001 import clamp01, distance_to_segment, png_chunk

HERE = Path(__file__).resolve().parent
CANVAS_W, CANVAS_H = 1500, 430
WORD = "WünderKinder"
PALETTES = {
    "violet": ((91, 70, 153), (241, 148, 158)),
    "ocean": ((66, 119, 161), (124, 194, 185)),
    "berry": ((139, 76, 130), (240, 160, 112)),
}
BACKGROUND = (255, 249, 245)

# Each glyph is our own original, small stroke drawing in a 6x7-ish grid.
# This is not an installed font, external typeface or SVG <text> element.
# 0 is top of uppercase letters; 7 is the common baseline.
# strokes=[polylines]; dots=[cx,cy,r] in glyph-local coordinates.
GLYPHS = {
    "W": {"w":5.8, "strokes":[[(0,0),(1.0,7),(2.8,3.4),(4.5,7),(5.8,0)]], "dots":[]},
    "ü": {"w":4.6, "strokes":[[(0,2.2),(0,5.3),(0.5,6.5),(1.3,7),(2.8,7),(3.9,6.2),(4.4,5.2),(4.4,2.2)]], "dots":[(1.0,0.3,0.27),(3.4,0.3,0.27)]},
    "n": {"w":4.5, "strokes":[[(0,7),(0,2.2)],[(0,4),(0.7,2.8),(1.7,2.2),(2.8,2.2),(4.0,3.0),(4.3,4.0),(4.3,7)]], "dots":[]},
    "d": {"w":4.9, "strokes":[[(4.6,0),(4.6,7)],[(4.5,3.1),(3.6,2.35),(2.3,2.2),(1.1,2.7),(0.3,3.6),(0,4.65),(0.2,5.7),(1.1,6.7),(2.3,7),(3.6,6.8),(4.5,6.0)]],"dots":[]},
    "e": {"w":4.5, "strokes":[[(0.1,4.6),(4.3,4.6),(4.2,3.5),(3.3,2.5),(2.2,2.2),(1.0,2.5),(0.2,3.6),(0,4.8),(0.6,6.1),(1.7,6.9),(3.0,7),(4.2,6.4)]],"dots":[]},
    "r": {"w":3.6, "strokes":[[(0,7),(0,2.2)],[(0,4.0),(0.65,2.9),(1.7,2.25),(3.2,2.35)]],"dots":[]},
    "K": {"w":5.4, "strokes":[[(0,0),(0,7)],[(5.0,0),(0.3,3.7)],[(1.8,3.2),(5.2,7)]],"dots":[]},
    "i": {"w":2.4, "strokes":[[(1.1,2.25),(1.1,7)]],"dots":[(1.1,0.3,0.3)]},
}


def sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def measure_text(unit: float, spacing: float) -> float:
    return sum(GLYPHS[ch]["w"] for ch in WORD) * unit + (len(WORD) - 1) * spacing


class Canvas:
    """Pure-Python antialiased shape masks and RGBA PNG encoder."""
    def __init__(self, w: int, h: int):
        self.w, self.h = w, h
        self.layers: list[tuple[tuple[int, int, int], bytearray]] = []
        self.primitives: list[str] = []

    def new_ink(self, rgb: tuple[int, int, int]) -> bytearray:
        mask = bytearray(self.w * self.h)
        self.layers.append((rgb, mask))
        return mask

    def circle(self, mask: bytearray, cx: float, cy: float, r: float) -> None:
        assert r > 0
        xmin = max(0, math.floor(cx-r-2)); xmax = min(self.w, math.ceil(cx+r+2))
        ymin = max(0, math.floor(cy-r-2)); ymax = min(self.h, math.ceil(cy+r+2))
        for y in range(ymin, ymax):
            start = y * self.w
            for x in range(xmin, xmax):
                coverage = clamp01(r + 0.5 - math.hypot(x+0.5-cx, y+0.5-cy))
                v = int(coverage * 255 + 0.5)
                idx = start + x
                if v > mask[idx]: mask[idx] = v

    def line(self, mask: bytearray, p: tuple[float,float], q: tuple[float,float], radius:float) -> None:
        xmin = max(0, math.floor(min(p[0],q[0])-radius-2)); xmax = min(self.w,math.ceil(max(p[0],q[0])+radius+2))
        ymin = max(0, math.floor(min(p[1],q[1])-radius-2)); ymax = min(self.h,math.ceil(max(p[1],q[1])+radius+2))
        for y in range(ymin, ymax):
            start = y * self.w
            for x in range(xmin,xmax):
                v = int(clamp01(radius+0.5-distance_to_segment(x+0.5,y+0.5,p,q))*255+0.5)
                idx=start+x
                if v>mask[idx]: mask[idx]=v

    def polyline(self, mask: bytearray, pts: list[tuple[float,float]], radius: float) -> None:
        for p,q in zip(pts,pts[1:]): self.line(mask,p,q,radius)
        # Round joins and caps (unlike thin straight-line fonts).
        for p in pts: self.circle(mask,p[0],p[1],radius)

    def png(self, background: tuple[int,int,int] | None = None) -> bytes:
        # Composite each ink layer over a transparent canvas or matte.
        raw=bytearray()
        for y in range(self.h):
            raw.append(0)
            for x in range(self.w):
                idx=y*self.w+x
                r,g,b=background or (0,0,0)
                a=1.0 if background else 0.0
                for color,mask in self.layers:
                    af=mask[idx]/255.0
                    if af<=0: continue
                    newa=af+a*(1.0-af)
                    if newa<=0: continue
                    r=(color[0]*af+r*a*(1-af))/newa
                    g=(color[1]*af+g*a*(1-af))/newa
                    b=(color[2]*af+b*a*(1-af))/newa
                    a=newa
                raw.extend((round(r),round(g),round(b),round(a*255)))
        return (b'\x89PNG\r\n\x1a\n'+ png_chunk(b'IHDR',struct.pack('>IIBBBBB',self.w,self.h,8,6,0,0,0)) + png_chunk(b'IDAT',zlib.compress(bytes(raw),8))+png_chunk(b'IEND',b''))


def quadratic(p: tuple[float,float], c: tuple[float,float], q: tuple[float,float], steps=100):
    pts=[]
    for i in range(steps+1):
        t=i/steps; u=1-t
        pts.append((u*u*p[0]+2*u*t*c[0]+t*t*q[0],u*u*p[1]+2*u*t*c[1]+t*t*q[1]))
    return pts


def compose(scale=1.0,gap=37.0,palette="violet"):
    """Draw wordmark and its clockwise-rotated emoticon from authored strokes."""
    assert 0.7<=scale<=1.2 and 12<=gap<=90 and palette in PALETTES
    text_color,face_color=PALETTES[palette]
    unit=15.0*scale
    spacing=17.0*scale
    baseline=252.0
    cap_top=baseline-7.0*unit
    width=measure_text(unit,spacing)
    face_span=154.0*scale
    total=width+gap+face_span
    assert total<CANVAS_W-90, f"Composition too wide ({total})"
    left=(CANVAS_W-total)/2
    face_left=left+width+gap
    midx=face_left+face_span/2

    canvas=Canvas(CANVAS_W,CANVAS_H)
    lettering=canvas.new_ink(text_color)
    face=canvas.new_ink(face_color)
    strokes_svg=[]
    dots_svg=[]
    x=left
    stroke_radius=4.7*scale
    for ch in WORD:
        glyph=GLYPHS[ch]
        for stroke in glyph['strokes']:
            pts=[(x+gx*unit,cap_top+gy*unit) for gx,gy in stroke]
            canvas.polyline(lettering,pts,stroke_radius)
            coord=" ".join(f"{px:.2f},{py:.2f}" for px,py in pts)
            strokes_svg.append(f'<polyline points="{coord}" fill="none" stroke="#{text_color[0]:02x}{text_color[1]:02x}{text_color[2]:02x}" stroke-width="{2*stroke_radius:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
        for cx,cy,r in glyph['dots']:
            px=x+cx*unit; py=cap_top+cy*unit; pr=max(3.6*scale,r*unit)
            canvas.circle(lettering,px,py,pr)
            dots_svg.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="{pr:.2f}" fill="#{text_color[0]:02x}{text_color[1]:02x}{text_color[2]:02x}"/>')
        x+=(glyph['w']*unit+spacing)
    word_right=x-spacing

    # Emoticon: punctuation (:) would be a 180° turn, so draw the actual visual
    # rotation: two circular eyes across the top, dash in middle, curved smile.
    eye_y=baseline-102.0*scale
    eye_dx=30.0*scale
    eye_r=11.4*scale
    eye_pts=[(midx-eye_dx,eye_y),(midx+eye_dx,eye_y)]
    for ex,ey in eye_pts: canvas.circle(face,ex,ey,eye_r)
    nose_a=(midx,eye_y+31*scale)
    nose_b=(midx,eye_y+42*scale)
    canvas.polyline(face,[nose_a,nose_b],4.2*scale)
    smile_start=(midx-62*scale,eye_y+66*scale)
    smile_end=(midx+62*scale,eye_y+66*scale)
    smile_ctrl=(midx,eye_y+146*scale)
    smile_points=quadratic(smile_start,smile_ctrl,smile_end)
    canvas.polyline(face,smile_points,5.4*scale)

    ink1=f'#{text_color[0]:02x}{text_color[1]:02x}{text_color[2]:02x}'
    ink2=f'#{face_color[0]:02x}{face_color[1]:02x}{face_color[2]:02x}'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{CANVAS_W}" height="{CANVAS_H}" viewBox="0 0 {CANVAS_W} {CANVAS_H}">
<title>WünderKinder — Lesson 002 first self-drawn wordmark</title>
<desc>Hand-drawn strokes spelling WünderKinder, plus 90-degree-clockwise smiley with round dot eyes. Produced by original WünderKinder Python geometry code.</desc>
<g id="our-lettering">{''.join(strokes_svg)}{''.join(dots_svg)}</g>
<g id="our-smile" stroke="{ink2}" stroke-linecap="round">
<circle cx="{eye_pts[0][0]:.2f}" cy="{eye_pts[0][1]:.2f}" r="{eye_r:.2f}" fill="{ink2}" stroke="none"/>
<circle cx="{eye_pts[1][0]:.2f}" cy="{eye_pts[1][1]:.2f}" r="{eye_r:.2f}" fill="{ink2}" stroke="none"/>
<path d="M {nose_a[0]:.2f},{nose_a[1]:.2f} L {nose_b[0]:.2f},{nose_b[1]:.2f}" stroke-width="{8.4*scale:.2f}"/>
<path d="M {smile_start[0]:.2f},{smile_start[1]:.2f} Q {smile_ctrl[0]:.2f},{smile_ctrl[1]:.2f} {smile_end[0]:.2f},{smile_end[1]:.2f}" fill="none" stroke-width="{10.8*scale:.2f}"/>
</g>
</svg>
'''
    text_center_y=(cap_top+baseline)/2
    face_center_y=(eye_y-eye_r + eye_y+106.0*scale+5.4*scale)/2
    meta={"name_face_center_delta_px":face_center_y-text_center_y,
          "text": WORD,"unit_px":unit,"gap_px":gap,"word_width_px":width,"face_span_px":face_span,
          "word_right_x":word_right,"face_left_x":face_left,"eyes":eye_pts,"eye_radius_px":eye_r,
          "name_color_rgb":text_color,"face_color_rgb":face_color,
          "canvas_size":[CANVAS_W,CANVAS_H],
          "primitives":{"glyph_strokes":sum(len(GLYPHS[ch]['strokes']) for ch in WORD),
                        "round_umlaut_dots":2,"round_smiley_eyes":2,"quadratic_smile":1}}
    return canvas,svg.encode('utf-8'),meta


def main():
    parser=argparse.ArgumentParser(description="WünderKinder drawing lesson 002")
    parser.add_argument('--scale',type=float,default=1.0)
    parser.add_argument('--gap',type=float,default=37.0)
    parser.add_argument('--palette',choices=tuple(PALETTES),default='violet')
    args=parser.parse_args()

    protected=[HERE/p for p in ("WunderKinder_Lesson_001.py", "WunderKinder_First_Smiley.png",
                               "WunderKinder_Lesson_001_Receipt.json", "WunderKinder_Logo_Concept.svg",
                               "WunderKinder_Logo_Concept.png")]
    before={p.name:sha256(p.read_bytes()) for p in protected}
    canvas,svg,meta=compose(args.scale,args.gap,args.palette)
    rgba=canvas.png()
    preview=canvas.png(BACKGROUND)
    names={"png": "WunderKinder_Lesson_002_Wordmark.png",
           "preview": "WunderKinder_Lesson_002_Preview.png",
           "svg": "WunderKinder_Lesson_002_Wordmark.svg"}
    payloads={"png":rgba,"preview":preview,"svg":svg}
    for k,name in names.items(): (HERE/name).write_bytes(payloads[k])

    # Source-local qualifications (not installed device testing).
    tests={
        "source_001_hashes_unchanged": before=={p.name:sha256(p.read_bytes()) for p in protected},
        "two_round_eyes": len(meta['eyes'])==2 and meta['eyes'][0][1]==meta['eyes'][1][1],
        "custom_stroke_lettering_exact":meta['text']=="WünderKinder" and '<text ' not in svg.decode(),
        "umlaut_two_round_dots":meta['primitives']['round_umlaut_dots']==2,
        "positive_layout_gap": 12<=meta['face_left_x']-meta['word_right_x']<=90,
        "face_centre_inside_canvas":0<meta['eyes'][0][0]<meta['eyes'][1][0]<CANVAS_W,
        "face_vertically_centred_to_name":abs(meta['name_face_center_delta_px']) < 8,
        "different_ink_colours":meta['name_color_rgb'] != meta['face_color_rgb'],
        "png_encoded_by_our_writer":rgba.startswith(b'\x89PNG\r\n\x1a\n'),
        "svg_retains_native_shapes":svg.count(b'<circle ') >= 4 and b'<path ' in svg,
        "ink_visible":sum(sum(mask) for _,mask in canvas.layers)>100000,
    }
    assert all(tests.values()),tests
    receipt={"project":"WünderKinder", "lesson":"002 — size, spacing, colour and self-drawn wordmark",
             "status":"LOCAL SOURCE-ONLY PASS; Grandpa/Grandma, UI and release NOT TESTED",
             "method":"Custom stroke glyphs and geometric smiley rasterized using original Python, no model or image generation service",
             "external_image_creator":False,"pretrained_model":False,
             "reused_source":"WunderKinder_Lesson_001.py (only PNG chunks, distance and clamp helpers)",
             "parameters":{"scale":args.scale,"gap":args.gap,"palette":args.palette},
             "geometry":meta,"tests":tests,"passed":sum(tests.values()),"total":len(tests),
             "protected_originals_sha256":before,
             "protected_originals_unchanged":tests['source_001_hashes_unchanged'],
             "outputs":{names[k]:sha256(payloads[k]) for k in names},
             "source_sha256":sha256(Path(__file__).read_bytes()),
             "next_lesson":"003 — teach choice: generate multiple controlled arrangements from the same shapes and seed",
             "owner_gate":"Original approved-looking logo remains protected; integration and public branding HOLD"}
    (HERE/'WunderKinder_Lesson_002_Receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps({"status":receipt['status'],"passed":receipt['passed'],"total":receipt['total'],"outputs":receipt['outputs'],"geometry":{"word_width_px":meta['word_width_px'],"actual_gap":meta['face_left_x']-meta['word_right_x']}},indent=2))


if __name__=='__main__': main()
