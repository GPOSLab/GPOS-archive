#!/usr/bin/env python3
"""WünderKinder Art School 023: Orange glider by parts, not a full scene.
Uses ONLY existing original WünderKinder Python geometry, colors and rasterizer.
Output: four intermediate construction teaching images and a contact sheet.
Reference photo is read for integrity checking only, never pasted as pixels.
No external pretrained image generation and no network operations.
"""
from __future__ import annotations
import argparse, hashlib, json, random
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageDraw,ImageFont
import WunderKinder_Lessons_018_to_021_Original_Glider_Study as ref
import WunderKinder_Lessons_011_to_014_Glider_Evolution as geo
import WunderKinder_Lesson_009_ArtSchool_Butterfly as wk9

ROOT=Path(__file__).resolve().parent
PAPER=(253,249,240)
INK=(116,93,87)
PENCIL=(165,151,147)
GHOST=(212,199,193)
OUTNAMES=[
 'WK023_01_Fuselage_Pencil.png',
 'WK023_02_Two_Wings_Separate.png',
 'WK023_03_Attach_The_Wings.png',
 'WK023_04_Tail_Assembly_Practice.png',
]
SVG_NS='http://www.w3.org/2000/svg'

def h(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def bez(*seq):return ref.curve(*seq)

def center(points):
    return (sum(p[0] for p in points)/len(points),sum(p[1] for p in points)/len(points))

def inset(points,amount=.978):
    cx,cy=center(points)
    return [(cx+(x-cx)*amount,cy+(y-cy)*amount) for x,y in points]

def fill(b,pts,name,col='foam_lit'):
    b.poly(pts,'plane_outline',name+'-border')
    b.poly(inset(pts,.98),col,name+'-fill')

# Legacy contour methods used read-only, with our own authored new construction
# marks and staged visibility. Nothing in these scenes uses image references.
def draw_body(b,with_colour=True,with_canopy=True):
    points=ref.BODY
    if with_colour:
        fill(b,points,'fuselage','foam_lit')
        b.stroke(ref.BODY_TOP_GLEAM,'foam_high',2.6,'body-foam-edge')
    else:
        b.stroke(points+[points[0]],'pencil',1.65,'pencil-body-outline')
        b.stroke(bez(((96,280),(211,254),(416,214),(542,189))),'pencil_light',.9,'body-centre-guide')
    if with_canopy:
        fill(b,ref.CANOPY,'canopy','nose')
        b.stroke(ref.CANOPY_GLEAM,'nose_high',1.6,'canopy-highlight')

def draw_wings(b,with_colour=True,isolated=False):
    top=ref.TOP; low=ref.BOTTOM
    if with_colour:
        fill(b,top,'upper-main-wing','foam_main')
        fill(b,low,'lower-main-wing','foam_main')
        b.stroke(bez(((221,86),(239,111),(274,190),(287,224))),'foam_high',2.2,'top-leading-edge')
        b.stroke(ref.opposite(bez(((221,86),(239,111),(274,190),(287,224)))),'foam_high',2.2,'bottom-leading-edge')
    else:
        b.stroke(top+[top[0]],'pencil',1.9,'upper-wing-outline')
        b.stroke(low+[low[0]],'pencil',1.9,'lower-wing-outline')
    if isolated:
        # Root alignment target; both wing outlines remain physically distinct.
        b.circle(307,240,3.6,'construction_red','common-wing-box')
        b.stroke([(283,240),(334,240)],'construction_red',.9,'root-length-guide')

def draw_tail(b):
    for tag,contour,col in [
        ('far-horizontal',ref.TAIL_FAR,'foam_lit'),
        ('upper-v',ref.TAIL_HIGH,'foam_main'),
        ('lower-v',ref.TAIL_LOW,'foam_lit'),
    ]:
        fill(b,contour,tag,col)
    fill(b,ref.TAIL_SADDLE,'tail-join','foam_lit')
    b.stroke(bez(((522,204),(530,201),(541,198),(549,195))),'foam_high',1.5,'tail-join-reflection')

def add_color_palette():
    wk9.C.update(geo.C)
    geo.C['pencil']=PENCIL; wk9.C['pencil']=PENCIL
    geo.C['pencil_light']=GHOST; wk9.C['pencil_light']=GHOST
    geo.C['construction_red']=(188,111,91); wk9.C['construction_red']=(188,111,91)

def render(stage):
    add_color_palette()
    canvas=geo.QuickCanvas(640,440)
    pen=geo.Pen(canvas)
    b=geo.Brush(pen,'wk23-stage-'+str(stage))
    if stage==1:
        # One subject: anatomical backbone and its fitted black cockpit. No wings.
        draw_body(b,with_colour=False,with_canopy=False)
        b.stroke(bez(((126,271),(145,255),(190,247),(213,246))),'pencil_light',1.1,'canopy-guide')
        b.stroke(bez(((126,271),(143,275),(178,268),(206,255))),'pencil_light',1.1,'canopy-lower-guide')
    elif stage==2:
        # Each wing as an independent part on a blank sheet. No body, no tail.
        draw_wings(b,isolated=True)
    elif stage==3:
        # Wing joint visible through one shared root, body overlays the join.
        draw_wings(b)
        draw_body(b)
    elif stage==4:
        # Full aircraft ASSEMBLY CHECK ONLY. No atmospheric scenery.
        # Tail goes behind main wing and fuselage, saddle closes the join.
        draw_tail(b)
        draw_wings(b)
        draw_body(b)
        # Keep tail saddle above fuselage at the exact joint.
        fill(b,ref.TAIL_SADDLE,'tail-final-hub','foam_lit')
    else: raise ValueError(stage)
    svg=(f'<svg xmlns="{SVG_NS}" width="640" height="440" viewBox="0 0 640 440">'
         '<title>WunderKinder original Art School 023 construction stage '+str(stage)+'</title>'
         '<desc>Procedural geometry by WünderKinder only, no generated picture or embedded bitmap.</desc>'
         f'<rect width="640" height="440" fill="#{PAPER[0]:02x}{PAPER[1]:02x}{PAPER[2]:02x}"/>'
         '<g id="wk-original-construction">'+''.join(pen.svg)+'</g></svg>').encode('utf8')
    return canvas.png(PAPER),svg

def build(out):
    out.mkdir(parents=True,exist_ok=False)
    art={}
    for i,fn in enumerate(OUTNAMES,1):
        png,svg=render(i)
        (out/fn).write_bytes(png)
        (out/fn.replace('.png','.svg')).write_bytes(svg)
        art[i]=(png,svg)

    # Side-by-side learning sheet uses only the outputs from our own code.
    # Pillow here simply arranges pre-rendered images and labels, not image generation.
    headers=['01  Body / pencil','02  Left + right wing / separate',
             '03  Connect wings to body','04  Fit tail surfaces / assembly']
    page=Image.new('RGB',(1320,950),PAPER)
    d=ImageDraw.Draw(page)
    for idx,(png,_) in art.items():
        i=idx-1; ox=12+(i%2)*650; oy=24+(i//2)*462
        d.text((ox+14,oy-12),headers[i],fill=(89,74,67))
        im=Image.open(out/OUTNAMES[i]).convert('RGB')
        page.paste(im,(ox,oy+12))
        d.rectangle((ox,oy+12,ox+640,oy+452),outline=(199,185,166),width=1)
    page.save(out/'WK023_Construction_Contact_Sheet.png',optimize=True)
    checks={
      '4_exact_stages':len(art)==4,
      'PNG_and_editable_SVG_generated':all((out/fn.replace('.png','.svg')).is_file() for fn in OUTNAMES),
      'no_embedded_bitmap_in_SVG':all(not any(e.tag.endswith('image') for e in ET.fromstring(art[i][1]).iter()) for i in art),
      'one_body_stage_no_wings':('pencil-body-outline' in art[1][1].decode() and 'main-wing' not in art[1][1].decode()),
      'wings_only_stage_no_fuselage':('upper-main-wing' in art[2][1].decode() and 'fuselage' not in art[2][1].decode()),
      'assembled_body_plus_wings':all(x in art[3][1].decode() for x in ('fuselage','upper-main-wing','lower-main-wing','canopy')),
      'tail_only_added_final_stage':('far-horizontal' not in art[3][1].decode() and 'far-horizontal' in art[4][1].decode()),
      'three_tail_sections':all(x in art[4][1].decode() for x in ('far-horizontal','upper-v','lower-v','tail-final-hub')),
      'no_sky_in_stage_svg':all('sky-' not in art[i][1].decode() and 'cloud' not in art[i][1].decode() for i in art),
      'all_outputs_distinct':len({h(out/fn) for fn in OUTNAMES})==4,
      'same_source_repeat_identical':all(render(i)==art[i] for i in art),
      'contact_sheet_exists':(out/'WK023_Construction_Contact_Sheet.png').is_file(),
    }
    source=Path(__file__)
    receipt={'lesson':'Art School 023 — airplane built from parts',
        'stage':'local Python execution only, Owner acceptance pending',
        'engine':'existing WünderKinder original procedural geometry, no AI image model',
        'source_file':source.name,'source_sha256':h(source),
        'upstream_module_sha256':{x:h(ROOT/x) for x in [
            'WunderKinder_Lessons_018_to_021_Original_Glider_Study.py',
            'WunderKinder_Lessons_011_to_014_Glider_Evolution.py',
            'WunderKinder_Lesson_009_ArtSchool_Butterfly.py']},
        'reference_photo_sha256':h(ROOT/'20261102_232758.jpg'),
        'checks':checks,'passed':sum(checks.values()),'total':len(checks),
        'hashes':{p.name:h(p) for p in sorted(out.iterdir()) if p.suffix in ('.png','.svg')},
        'note':'Drawing is procedural; not trained AI. Contact sheet assembled from same four local outputs. No hidden global image-tool control claimed.'}
    (out/'WK023_Receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    if not all(checks.values()):raise RuntimeError('FAILED: '+str([k for k,v in checks.items() if not v]))
    return receipt

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    result=build(args.out)
    print(json.dumps({'passed':result['passed'],'total':result['total'],'path':str(args.out)}))
