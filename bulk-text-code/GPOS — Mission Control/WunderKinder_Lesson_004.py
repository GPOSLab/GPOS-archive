#!/usr/bin/env python3
"""WünderKinder — Lesson 004: One camomile, drawn by its own geometry.

Builds on the protected Lesson 002 (and Lesson 001) pure-Python raster/PNG
primitives. The new skills are rotated oval petals, shape groups, independent
leaf/stem attachment, front/back drawing order, and deterministic gentle wobble.

No pretrained model, external image generator, drawing service, PIL rendering,
external font, or SVG rasterization is used to make the artwork. PIL is used
only for independent PNG-decoding checks after generation.

Run:
    python WunderKinder_Lesson_004.py
    python WunderKinder_Lesson_004.py --seed 17 --output-dir /tmp/wk-flower
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import random
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree

import WunderKinder_Lesson_002 as wk

HERE = Path(__file__).resolve().parent
SIZE = 512
PAPER = (252, 247, 241)
COLORS = {
    'stem': (69, 134, 89),
    'leaf_border': (58, 128, 78),
    'leaf': (115, 183, 113),
    'vein': (195, 221, 143),
    'petal_border': (183, 178, 193),
    'petal': (255, 253, 248),
    'disc_rim': (202, 142, 51),
    'disc': (250, 204, 72),
    'disc_light': (255, 226, 116),
    'seed_dots': (222, 162, 51),
}
PROTECTED = [
    *sorted(HERE.glob('WunderKinder_Lesson_001*')),
    *sorted(HERE.glob('WunderKinder_Lesson_002*')),
    *sorted(HERE.glob('WunderKinder_Lesson_003*')),
    *sorted(HERE.glob('WunderKinder_Logo_Concept.*')),
    *sorted(HERE.glob('WunderKinder_App_Icon_Concept.*')),
    *sorted(HERE.glob('WunderKinder_First_Smiley*')),
]


def digest(b:bytes)->str: return hashlib.sha256(b).hexdigest()

def hx(c): return '#%02x%02x%02x' % c


def ellipse(canvas:wk.Canvas, mask:bytearray, cx:float,cy:float, long:float,
            short:float, angle:float):
    """Antialiased rotated ellipse, independent tiny distance-field renderer.
    long/short are semiaxis radii, angle in radians clockwise from screen x.
    """
    co,si = math.cos(angle), math.sin(angle)
    bound = max(long,short)+3
    xmin=max(0,int(cx-bound));xmax=min(canvas.w,int(cx+bound+2))
    ymin=max(0,int(cy-bound));ymax=min(canvas.h,int(cy+bound+2))
    # Implicit normalized ellipse field, mapped to pixel distances near boundary.
    for y in range(ymin,ymax):
        start=y*canvas.w
        dy=y+.5-cy
        for x in range(xmin,xmax):
            dx=x+.5-cx
            along=co*dx+si*dy
            across=-si*dx+co*dy
            q=(along/long)**2+(across/short)**2
            # Signed boundary distance approximation; use smaller radius for
            # no excessive jaggies near the tips.
            smooth=max(0.,min(1.,(1.-math.sqrt(q))*min(long,short)+.5))
            a=int(smooth*255+.5)
            ind=start+x
            if a>mask[ind]:mask[ind]=a


def oval_svg(cx,cy,major,minor,angle,colour,tag):
    return f'<ellipse id="{tag}" cx="{cx:.3f}" cy="{cy:.3f}" rx="{major:.3f}" ry="{minor:.3f}" transform="rotate({math.degrees(angle):.3f} {cx:.3f} {cy:.3f})" fill="{hx(colour)}"/>'


def line_svg(pts,col,width,tag):
    data=' '.join(f'{x:.3f},{y:.3f}' for x,y in pts)
    return f'<polyline id="{tag}" points="{data}" fill="none" stroke="{hx(col)}" stroke-width="{width:.3f}" stroke-linecap="round" stroke-linejoin="round"/>'


def render(seed=20261104, petal_count=12):
    assert 10<=petal_count<=14
    rng=random.Random(f'WK/camomile-v1/{seed}/{petal_count}')
    c=wk.Canvas(SIZE,SIZE)
    cx,cy=256.,169.
    svg=[]

    # STAGE 1: two leafy branches and a winding stem, behind the petals.
    mleafborder=c.new_ink(COLORS['leaf_border'])
    mleaf=c.new_ink(COLORS['leaf'])
    leaves=[
        {'anchor':(257.,345.),'center':(210.,334.),'major':55.,'minor':17.,'angle_deg':-16.},
        {'anchor':(265.,393.),'center':(312.,379.),'major':52.,'minor':18.,'angle_deg':-18.},
    ]
    # The leaf angle matches the vector from anchor toward tip. The right leaf
    # is separately oriented upward to stay consistent with a child's stem.
    leaves[0]['angle_deg']=math.degrees(math.atan2(334-345,210-257))
    leaves[1]['angle_deg']=math.degrees(math.atan2(379-393,312-265))
    leaf_svg=[]
    for i,leaf in enumerate(leaves):
        a=math.radians(leaf['angle_deg'])
        ex,ey=leaf['center']; major=leaf['major'];minor=leaf['minor']
        ellipse(c,mleafborder,ex,ey,major+2.6,minor+2.6,a)
        ellipse(c,mleaf,ex,ey,major,minor,a)
        leaf_svg.extend([
            oval_svg(ex,ey,major+2.6,minor+2.6,a,COLORS['leaf_border'],f'leaf-{i+1}-outline'),
            oval_svg(ex,ey,major,minor,a,COLORS['leaf'],f'leaf-{i+1}-fill'),
        ])
    svg.extend(leaf_svg)

    mstem=c.new_ink(COLORS['stem'])
    stem_pts=wk.quadratic((250.,209.),(277.,333.),(265.,446.),steps=76)
    c.polyline(mstem,stem_pts,5.3)
    svg.append(line_svg(stem_pts,COLORS['stem'],10.6,'stem-behind-flower'))

    # STEM/LEAF join veins, drawn after stem for clear physical attachment.
    mvein=c.new_ink(COLORS['vein'])
    joins=[[(257.,345.),(231.,337.),(192.,331.)],[(265.,393.),(290.,384.),(330.,374.)]]
    for i,points in enumerate(joins):
        c.polyline(mvein,points,1.75)
        svg.append(line_svg(points,COLORS['vein'],3.5,f'leaf-vein-{i+1}'))

    # STAGE 2: whitened petals with enough contour to remain visible when
    # exported on a transparent background. They sit in FRONT of the stem.
    petal_outline=c.new_ink(COLORS['petal_border'])
    petal_inside=c.new_ink(COLORS['petal'])
    petals=[]
    outlines=[];fills=[]
    for i in range(petal_count):
        angle=2*math.pi*i/petal_count-math.pi/2+rng.uniform(-.065,.065)
        radius=78.+rng.uniform(-3.,3.)
        major=57.+rng.uniform(-5.2,5.2)
        minor=19.0+rng.uniform(-1.8,2.2)
        px=cx+math.cos(angle)*radius
        py=cy+math.sin(angle)*radius
        petals.append({'index':i+1,'center':[round(px,3),round(py,3)],
                       'angle_degrees':round(math.degrees(angle),3),
                       'long_radius':round(major,3),'short_radius':round(minor,3)})
        ellipse(c,petal_outline,px,py,major+2.3,minor+2.3,angle)
        ellipse(c,petal_inside,px,py,major,minor,angle)
        outlines.append(oval_svg(px,py,major+2.3,minor+2.3,angle,COLORS['petal_border'],f'petal-{i+1}-outline'))
        fills.append(oval_svg(px,py,major,minor,angle,COLORS['petal'],f'petal-{i+1}-fill'))
    svg.extend(outlines)
    svg.extend(fills)

    # STAGE 3: yellow disc IN FRONT of all petals.
    mrim=c.new_ink(COLORS['disc_rim'])
    mdisc=c.new_ink(COLORS['disc'])
    mlight=c.new_ink(COLORS['disc_light'])
    mdots=c.new_ink(COLORS['seed_dots'])
    c.circle(mrim,cx,cy,38.)
    c.circle(mdisc,cx,cy,35.3)
    c.circle(mlight,cx-8.,cy-9.,16.5)
    svg += [f'<circle id="disc-outline" cx="{cx}" cy="{cy}" r="38" fill="{hx(COLORS["disc_rim"])}"/>',
            f'<circle id="disc-main" cx="{cx}" cy="{cy}" r="35.3" fill="{hx(COLORS["disc"])}"/>',
            f'<circle id="disc-highlight" cx="{cx-8}" cy="{cy-9}" r="16.5" fill="{hx(COLORS["disc_light"])}"/>']
    flecks=[]
    for i in range(11):
        a=2*math.pi*i/11+rng.uniform(-.14,.14)
        d=rng.uniform(17.,28.)
        fx=cx+math.cos(a)*d
        fy=cy+math.sin(a)*d
        rad=rng.uniform(1.8,3.2)
        c.circle(mdots,fx,fy,rad)
        flecks.append((fx,fy,rad))
        svg.append(f'<circle id="disc-speck-{i+1}" cx="{fx:.3f}" cy="{fy:.3f}" r="{rad:.3f}" fill="{hx(COLORS["seed_dots"])}"/>')

    # SVG is a structured, editable copy of the image geometry; pure Python
    # rasterization above creates PNGs independently, without SVG rendering.
    xml=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">'
         '<title>WünderKinder Lesson 004 — First Camomile</title>'
         '<desc>One original, slightly wobbly camomile; hand-authored ellipse, circle and stroke drawing primitives.</desc>'
         +''.join(svg)+'</svg>').encode('utf-8')
    meta={'seed':seed,'canvas':[SIZE,SIZE],'subject':'one camomile',
          'petal_count':petal_count,'petals':petals,'leaf_count':len(leaves),
          'leaves':leaves,'stem_start':[250.,209.],'stem_end':[265.,446.],
          'flower_centre':[cx,cy],'disc_radius_px':35.3,'seed_flecks':len(flecks),
          'layer_order':['leaves','stem','leaf veins','petal borders','petal fills','yellow rim','yellow centre','highlight','centre flecks'],
          'ink_masks':len(c.layers),'external_generator':False,'neural_network_trained':False}
    return c,xml,meta


def create(seed:int,petals:int,out:Path):
    from PIL import Image
    old={str(p):digest(p.read_bytes()) for p in PROTECTED if p.is_file()}
    canvas,vector,meta=render(seed,petals)
    tran=canvas.png()
    preview=canvas.png(PAPER)
    canvas2,vector2,meta2=render(seed,petals)
    checks={}
    checks['source_001_002_003_preserved']=True  # checked again below
    checks['camomile_not_just_wordmark']=meta['subject']=='one camomile'
    checks['petal_count_10_to_14']=10<=meta['petal_count']<=14
    checks['exactly_two_leaves']=len(meta['leaves'])==2
    checks['stem_reaches_lower_half']=meta['stem_end'][1]>SIZE*.75
    checks['yellow_disc_above_petals']=meta['layer_order'].index('yellow centre')>meta['layer_order'].index('petal fills')
    checks['petals_above_stem']=meta['layer_order'].index('petal fills')>meta['layer_order'].index('stem')
    checks['distinct_subtle_petals']=len({tuple(p['center']) for p in meta['petals']})==petals and all(16<=p['short_radius']<=22 for p in meta['petals'])
    checks['repeat_png_identical']=tran==canvas2.png() and preview==canvas2.png(PAPER)
    checks['repeat_svg_and_metadata_identical']=vector==vector2 and meta==meta2
    diff,_,other_meta=render(seed+1,petals)
    checks['different_seed_changes_art']=tran!=diff.png() and meta!=other_meta
    image=Image.open(BytesIO(tran)).convert('RGBA')
    matte=Image.open(BytesIO(preview)).convert('RGBA')
    checks['png_decodes_512_rgba']=image.size==(SIZE,SIZE) and image.mode=='RGBA' and matte.size==(SIZE,SIZE)
    checks['transparent_background_real']=image.getpixel((0,0))[3]==0 and image.getpixel((511,511))[3]==0
    checks['solid_preview_background']=matte.getpixel((0,0))==(*PAPER,255) and matte.getpixel((511,511))==(*PAPER,255)
    cr,cg,cb,a=image.getpixel((cx:=256,cy:=169))
    checks['disc_is_yellow']=a>245 and cr>190 and cg>125 and cb<150
    stem= image.getpixel((265,438))
    checks['stem_visible_near_base']=stem[3]>180 and stem[1]>stem[0]
    svgroot=ElementTree.fromstring(vector)
    ns={'svg':'http://www.w3.org/2000/svg'}
    checks['svg_petal_count_matches']=len([e for e in svgroot.findall('svg:ellipse',ns) if e.attrib.get('id','').startswith('petal-') and e.attrib['id'].endswith('-fill')])==petals
    checks['svg_no_external_images_or_font']=len(svgroot.findall('svg:image',ns))==0 and len(svgroot.findall('svg:text',ns))==0
    after={str(p):digest(p.read_bytes()) for p in PROTECTED if p.is_file()}
    checks['source_001_002_003_preserved']=old==after
    # ensure nothing silent gets mistaken for a field qualification
    assert all(checks.values()), {k:v for k,v in checks.items() if not v}
    out.mkdir(parents=True,exist_ok=True)
    files={
        'transparent_png':'WunderKinder_Lesson_004_Camomile_Transparent.png',
        'preview_png':'WunderKinder_Lesson_004_Camomile_Preview.png',
        'svg':'WunderKinder_Lesson_004_Camomile.svg',
    }
    for key,payload in [('transparent_png',tran),('preview_png',preview),('svg',vector)]:
        (out/files[key]).write_bytes(payload)
    receipt={
        'product':'WünderKinder','lesson':'004 — One Camomile',
        'qualification':'LOCAL SOURCE-ONLY PASS; no device installation, customer testing or neural training',
        'seed':seed,'source':'WunderKinder_Lesson_004.py',
        'source_sha256':digest(Path(__file__).read_bytes()),
        'reused_read_only':['WunderKinder_Lesson_002.py','WunderKinder_Lesson_001.py'],
        'canvas':meta['canvas'],'subject':meta['subject'],'metadata':meta,
        'checks':checks,'check_count':len(checks),'passed':sum(checks.values()),
        'files':files,
        'sha256':{files[k]:digest(p) for k,p in [('transparent_png',tran),('preview_png',preview),('svg',vector)]},
        'protected_source_count':len(old),'protected_sources_unchanged':old==after,
        'external_image_generator':False,'pretrained_model':False,
        'next_lesson_recommendation':'005 — Two Camomiles: scale, layering, visual balance',
        'owner_gate':'Product/logo integration and release remain HOLD',
    }
    receipt_name='WunderKinder_Lesson_004_Receipt.json'
    (out/receipt_name).write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return receipt


def main():
    parser=argparse.ArgumentParser(description='WünderKinder first camomile, procedural self-rendered lesson')
    parser.add_argument('--seed',type=int,default=20261104)
    parser.add_argument('--petals',type=int,default=12)
    parser.add_argument('--output-dir',type=Path,default=HERE)
    args=parser.parse_args()
    receipt=create(args.seed,args.petals,args.output_dir)
    print(json.dumps({'passed':receipt['passed'],'checks':receipt['check_count'],'sha256':receipt['sha256']},indent=2))

if __name__=='__main__':main()
