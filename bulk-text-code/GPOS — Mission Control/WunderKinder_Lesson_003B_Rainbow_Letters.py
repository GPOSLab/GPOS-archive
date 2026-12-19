#!/usr/bin/env python3
"""WünderKinder — Lesson 003B: The Rainbow Alphabet.

A continuation of Lessons 001–003, using the actual hand-authored geometry,
anti-aliased strokes and pure Python PNG writer of Lessons 001 and 002.
The child now paints each of its 12 letters independently and assigns a
separate colour to each of its three letter dots and both smiley eyes.

No external image-generation service, neural model, font glyphs, or image
library is used to draw the artwork. SVG is native vectors with no <text>.
Original lessons and earlier logo art remain untouched.

Usage:
    python WunderKinder_Lesson_003B_Rainbow_Letters.py --seed 20261102
    python WunderKinder_Lesson_003B_Rainbow_Letters.py --seed 42 --output-dir /tmp/wk-rainbow
"""
from __future__ import annotations
import argparse
import hashlib
import json
import random
from pathlib import Path
from io import BytesIO
from xml.etree import ElementTree
import WunderKinder_Lesson_002 as wk

HOME = Path(__file__).resolve().parent
# Twelve distinct Crayons. Kept independent of lettering shape; hues are friendly
# but dark enough to be readable on light paper.
CRAYONS = [
    ('Plum', (113, 77, 163)),
    ('Raspberry', (209, 82, 119)),
    ('Ocean', (50, 126, 180)),
    ('Leaf', (50, 148, 116)),
    ('Pumpkin', (201, 111, 55)),
    ('Lilac', (150, 93, 190)),
    ('Berry', (167, 68, 129)),
    ('Lagoon', (30, 153, 160)),
    ('Cocoa', (141, 102, 75)),
    ('Olive', (114, 135, 61)),
    ('Coral', (204, 102, 91)),
    ('Indigo', (93, 92, 177)),
]
# Additional independently assigned round-dot crayons: two umlaut dots, one i
# dot, and two eyes. Every dot has an individual colour.
DOT_CRAYONS = [
    ('Lemon', (193, 147, 31)),
    ('Pink', (233, 109, 160)),
    ('Sky', (49, 155, 204)),
    ('Mint', (29, 170, 127)),
    ('Tangerine', (227, 119, 56)),
]
FACE_NOSE = (129, 91, 167)
FACE_SMILE = (232, 117, 139)
PAPER = (255, 248, 245)
W, H = wk.CANVAS_W, wk.CANVAS_H

PROTECTED = [
    *sorted(HOME.glob('WunderKinder_Lesson_001*')),
    *sorted(HOME.glob('WunderKinder_Lesson_002*')),
    *sorted(HOME.glob('WunderKinder_Lesson_003_*')),
    *sorted(HOME.glob('WunderKinder_Logo_Concept.*')),
    *sorted(HOME.glob('WunderKinder_App_Icon_Concept.*')),
    *sorted(HOME.glob('WunderKinder_First_Smiley*')),
]

def sha(data:bytes)->str: return hashlib.sha256(data).hexdigest()

def to_hex(rgb:tuple[int,int,int])->str:
    return '#%02x%02x%02x' % rgb

def choose(seed:int):
    # Predictably shuffle colour assignments without changing glyph geometry.
    rng = random.Random(int.from_bytes(hashlib.sha256(f'WünderKinder/003B/{seed}'.encode()).digest()[:16], 'big'))
    letters = CRAYONS.copy()
    dots = DOT_CRAYONS.copy()
    rng.shuffle(letters)
    rng.shuffle(dots)
    return letters, dots

def paint(seed:int=20261102, scale:float=1., gap:float=34.):
    assert .75 <= scale <= 1.15 and 16 <= gap <= 74
    letters, dots = choose(seed)
    assert len(wk.WORD) == 12 and len(wk.WORD)==len(letters)
    canvas=wk.Canvas(W,H)
    unit = 15.*scale
    spacing = 17.*scale
    baseline=252.
    cap_top=baseline-7*unit
    name_w=wk.measure_text(unit,spacing)
    face_span=154*scale
    total=name_w+gap+face_span
    assert total<W-80
    left=(W-total)/2
    face_left=left+name_w+gap
    midx=face_left+face_span/2
    stroke_r=4.7*scale
    glyph_svgs=[]
    dot_svgs=[]
    meta_letters=[]
    meta_dots=[]
    x=left
    dot_index=0
    for i,char in enumerate(wk.WORD):
        colour_name, ink=letters[i]
        mask=canvas.new_ink(ink)
        glyph=wk.GLYPHS[char]
        shape=[]
        for stroke in glyph['strokes']:
            points=[(x+gx*unit,cap_top+gy*unit) for gx,gy in stroke]
            canvas.polyline(mask,points,stroke_r)
            pts=' '.join(f'{px:.2f},{py:.2f}' for px,py in points)
            shape.append(f'<polyline points="{pts}" fill="none" stroke="{to_hex(ink)}" stroke-width="{2*stroke_r:.2f}" stroke-linejoin="round" stroke-linecap="round" />')
        glyph_svgs.append(f'<g id="letter-{i+1:02d}" data-char="{char}" data-crayon="{colour_name}">'+''.join(shape)+'</g>')
        meta_letters.append({'index':i+1,'character':char,'color_name':colour_name,'rgb':ink})
        for dx,dy,dr in glyph['dots']:
            dot_name,dot_ink=dots[dot_index]
            dot_mask=canvas.new_ink(dot_ink)
            cx=x+dx*unit;cy=cap_top+dy*unit;r=max(3.6*scale,dr*unit)
            canvas.circle(dot_mask,cx,cy,r)
            dot_svgs.append(f'<circle id="letter-dot-{dot_index+1}" cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{to_hex(dot_ink)}" />')
            meta_dots.append({'kind':'umlaut' if char=='ü' else 'i-dot','color_name':dot_name,'rgb':dot_ink,'center':[cx,cy],'radius':r})
            dot_index+=1
        x+=glyph['w']*unit+spacing
    assert dot_index==3
    word_right=x-spacing

    eye_y=baseline-102*scale
    eye_dx=30*scale
    eye_r=11.4*scale
    eye_centers=[(midx-eye_dx,eye_y),(midx+eye_dx,eye_y)]
    for i,(ex,ey) in enumerate(eye_centers):
        name,col=dots[3+i]
        canvas.circle(canvas.new_ink(col),ex,ey,eye_r)
        dot_svgs.append(f'<circle id="smiley-eye-{i+1}" cx="{ex:.2f}" cy="{ey:.2f}" r="{eye_r:.2f}" fill="{to_hex(col)}" />')
        meta_dots.append({'kind':'smiley-eye','color_name':name,'rgb':col,'center':[ex,ey],'radius':eye_r})
    nose_a=(midx,eye_y+31*scale)
    nose_b=(midx,eye_y+42*scale)
    canvas.polyline(canvas.new_ink(FACE_NOSE),[nose_a,nose_b],4.2*scale)
    smile_start=(midx-62*scale,eye_y+66*scale)
    smile_end=(midx+62*scale,eye_y+66*scale)
    smile_ctrl=(midx,eye_y+146*scale)
    smile_pts=wk.quadratic(smile_start,smile_ctrl,smile_end)
    canvas.polyline(canvas.new_ink(FACE_SMILE),smile_pts,5.4*scale)
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
         '<title>WünderKinder — Rainbow Alphabet, Lesson 003B</title>'
         '<desc>Original hand-drawn wordmark; each of 12 letters and all five round dots have their own colour, with a curved smile.</desc>'
         '<g id="hand-drawn-letters">'+''.join(glyph_svgs)+'</g>'
         '<g id="hand-drawn-dots">'+''.join(dot_svgs)+'</g>'
         f'<path id="little-nose" d="M {nose_a[0]:.2f},{nose_a[1]:.2f} L {nose_b[0]:.2f},{nose_b[1]:.2f}" fill="none" stroke="{to_hex(FACE_NOSE)}" stroke-width="{8.4*scale:.2f}" stroke-linecap="round" />'
         f'<path id="curved-smile" d="M {smile_start[0]:.2f},{smile_start[1]:.2f} Q {smile_ctrl[0]:.2f},{smile_ctrl[1]:.2f} {smile_end[0]:.2f},{smile_end[1]:.2f}" fill="none" stroke="{to_hex(FACE_SMILE)}" stroke-width="{10.8*scale:.2f}" stroke-linecap="round" />'
         '</svg>')
    meta={'seed':seed,'text':wk.WORD,'letters':meta_letters,'round_dots':meta_dots,
          'letter_colors_unique':len({tuple(v['rgb']) for v in meta_letters})==12,
          'dot_colors_unique':len({tuple(v['rgb']) for v in meta_dots})==5,
          'name_face_center_delta_px':((eye_y-eye_r + eye_y+106*scale+5.4*scale)/2)-(cap_top+baseline)/2,
          'word_right_x':word_right,'face_left_x':face_left,'ink_masks':len(canvas.layers),'size':[W,H]}
    return canvas,svg.encode(),meta

def run(seed:int,out:Path):
    before={p.name:sha(p.read_bytes()) for p in PROTECTED}
    c,vector,meta=paint(seed)
    c2,vector2,meta2=paint(seed)
    t=c.png(); p=c.png(PAPER)
    same_seed=(sha(t)==sha(c2.png()) and vector==vector2 and meta==meta2)
    other,_,other_meta=paint(seed+1)
    # Test PNG pixels and alpha with decoder, not just byte-format assertions.
    from PIL import Image
    transparent=Image.open(BytesIO(t))
    background=Image.open(BytesIO(p))
    bbox=transparent.getchannel('A').getbbox()
    root=ElementTree.fromstring(vector)
    svg_ns={'s':'http://www.w3.org/2000/svg'}
    checks={
        'twelve_original_glyphs':len(meta['letters'])==12 and ''.join(v['character'] for v in meta['letters'])==wk.WORD,
        'different_crayon_for_every_letter':meta['letter_colors_unique'],
        'both_umlaut_dots_individual':len([d for d in meta['round_dots'] if d['kind']=='umlaut'])==2,
        'i_dot_individual':len([d for d in meta['round_dots'] if d['kind']=='i-dot'])==1,
        'both_smiley_dots_individual':len([d for d in meta['round_dots'] if d['kind']=='smiley-eye'])==2,
        'five_dot_colours_unique':meta['dot_colors_unique'],
        'all_dots_and_letters_separate':set(tuple(d['rgb']) for d in meta['round_dots']).isdisjoint(set(tuple(ch['rgb']) for ch in meta['letters'])),
        'transparent_png_valid':transparent.mode=='RGBA' and transparent.size==(W,H) and transparent.getpixel((0,0))[3]==0,
        'cream_preview_png_valid':background.mode=='RGBA' and background.size==(W,H) and background.getpixel((0,0))[:3]==PAPER,
        'artwork_visible_and_unclipped':bool(bbox) and bbox[0]>20 and bbox[1]>20 and bbox[2]<W-20 and bbox[3]<H-20,
        'name_and_face_centered':abs(meta['name_face_center_delta_px'])<8 and 16<=meta['face_left_x']-meta['word_right_x']<=74,
        'no_installed_fonts_or_svg_text':b'<text' not in vector and len(root.findall('.//s:polyline',svg_ns))>=12,
        'five_vector_circle_dots':len(root.findall('.//s:circle',svg_ns))==5,
        'same_seed_byte_for_byte_reproducible':same_seed,
        'different_seed_changes_colour_choices':other_meta['letters']!=meta['letters'] and sha(other.png()) != sha(t),
        'protected_sources_unchanged':before=={p.name:sha(p.read_bytes()) for p in PROTECTED},
    }
    if not all(checks.values()):
        raise RuntimeError('Lesson 003B TEST FAILURE: '+repr({k:v for k,v in checks.items() if not v}))
    files={
      'WunderKinder_Lesson_003B_Rainbow_Preview.png':p,
      'WunderKinder_Lesson_003B_Rainbow_Transparent.png':t,
      'WunderKinder_Lesson_003B_Rainbow.svg':vector,
    }
    out.mkdir(parents=True,exist_ok=True)
    for name,payload in files.items(): (out/name).write_bytes(payload)
    receipt={
      'project':'WünderKinder',
      'lesson':'003B — Rainbow Alphabet; individually coloured letters and dots',
      'qualification':'LOCAL SOURCE-ONLY PASS; not an installed/real device test',
      'mode':'Original procedural geometry using earlier WünderKinder sources, no external image creation or neural model',
      'seed':seed,
      'checks':checks,'passed':sum(checks.values()),'total':len(checks),
      'artwork':meta,
      'output_sha256':{n:sha(b) for n,b in files.items()},
      'source_sha256':sha(Path(__file__).read_bytes()),
      'protected_sha256':before,
      'gate':'Owner HOLD: master logo, app integration, releases, naming clearance',
      'next':'004 — First Flower: new recognizable subject, petals, centre, stem, leaves, overlapping shapes',
    }
    (out/'WunderKinder_Lesson_003B_Receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return receipt

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--seed',type=int,default=20261102)
    ap.add_argument('--output-dir',type=Path,default=HOME)
    args=ap.parse_args()
    r=run(args.seed,args.output_dir)
    print(json.dumps({'lesson':r['lesson'],'seed':args.seed,'passed':r['passed'],'total':r['total'],'outputs':r['output_sha256']},indent=2))

if __name__=='__main__': main()
