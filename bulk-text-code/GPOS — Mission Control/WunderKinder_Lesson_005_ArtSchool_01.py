#!/usr/bin/env python3
"""WünderKinder / Lil Dalí — Art School Lesson 01 (engine Lesson 005).

Gesture -> pencil -> ink: two camomiles that lean towards each other.
Uses the ORIGINAL protected WünderKinder geometry primitives, by importing
lessons 002 and 004 read-only. All actual artwork pixels and the native SVG
shapes are generated from authored procedural geometry, not image generation.
Pillow is used exclusively in QA to decode PNGs and to assemble a teaching
contact sheet; it does not generate the underlying flower artwork.

Usage: python WunderKinder_Lesson_005_ArtSchool_01.py --seed 20261105 --output-dir /path
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import random
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET

import WunderKinder_Lesson_002 as wk
import WunderKinder_Lesson_004 as wk4

HERE = Path(__file__).resolve().parent
S = 512
PAPER = (252, 247, 240)
COL = {
    'gesture': (169, 132, 159),
    'pencil': (172, 166, 180),
    'pencil_light': (216, 207, 206),
    'ink': (163, 159, 170),
    'petal': (255, 253, 249),
    'gold_border': (205, 143, 51),
    'gold': (248, 203, 72),
    'gold_highlight': (255, 229, 124),
    'gold_speck': (211, 153, 56),
    'stem': (76, 144, 92),
    'leaf_border': (66, 139, 82),
    'leaf': (127, 186, 114),
    'leaf_vein': (208, 228, 154),
    'ground': (186, 201, 156),
}
FLOWERS = [
    {'id':'tall', 'center':(166.0,177.0), 'scale':1.00, 'base':(218.0,466.0),
     'stem_mid':(142.0,331.0),'petals':12, 'lean':'right'},
    {'id':'little', 'center':(353.0,237.0),'scale':.72, 'base':(306.0,466.0),
     'stem_mid':(374.0,361.0),'petals':11, 'lean':'left'},
]
PROTECTED = [p for p in sorted(HERE.glob('WunderKinder*'))
             if p.name!='WunderKinder_Lesson_005_ArtSchool_01.py'
             and not p.name.startswith('WunderKinder_ArtSchool_01_')]


def sha(payload:bytes)->str: return hashlib.sha256(payload).hexdigest()
def hexcolor(key:str)->str: return wk4.hx(COL[key])

def pathline(c:wk.Canvas, parts:list, points:list, color:str, width:float, tag:str):
    mask=c.new_ink(COL[color]); c.polyline(mask,points,width/2)
    parts.append(wk4.line_svg(points,COL[color],width,tag))

def disc(c:wk.Canvas, parts:list, cx:float,cy:float,r:float,color:str,tag:str):
    mask=c.new_ink(COL[color]); c.circle(mask,cx,cy,r)
    parts.append(f'<circle id="{tag}" cx="{cx:.3f}" cy="{cy:.3f}" r="{r:.3f}" fill="{hexcolor(color)}"/>')

def petal(c:wk.Canvas,parts:list,cx:float,cy:float,r1:float,r2:float,angle:float,color:str,tag:str):
    mask=c.new_ink(COL[color]); wk4.ellipse(c,mask,cx,cy,r1,r2,angle)
    parts.append(wk4.oval_svg(cx,cy,r1,r2,angle,COL[color],tag))

def stem_path(f):
    cx,cy=f['center']; mid=f['stem_mid']; end=f['base']
    return wk.quadratic((cx,cy+30*f['scale']),mid,end,steps=32)

def path_at_y(points,y):
    return min(points,key=lambda xy:abs(xy[1]-y))

def petals_for(f,rng):
    cx,cy=f['center']; scale=f['scale']; n=f['petals']; out=[]
    for i in range(n):
        ang=-math.pi/2+2*math.pi*i/n+rng.uniform(-.065,.065)
        rad=(62+rng.uniform(-2.8,2.8))*scale
        major=(45+rng.uniform(-3.8,3.8))*scale
        minor=(16.9+rng.uniform(-1.1,1.6))*scale
        out.append((cx+math.cos(ang)*rad,cy+math.sin(ang)*rad,major,minor,ang))
    return out

def draw_stage(seed:int,stage:str):
    """Returns custom drawing canvas, editable SVG and grounded metadata."""
    assert stage in ('gesture','pencil','ink')
    rng=random.Random(f'WK/ArtSchool01/005/{seed}')
    fpetals={f['id']:petals_for(f,rng) for f in FLOWERS}
    c=wk.Canvas(S,S); parts=[]; components=[]
    # STAGE ONE: Gesture, or visual intention before the details.
    # The tall left flower leans toward the shorter flower on the right.
    for fi,f in enumerate(FLOWERS):
        cx,cy=f['center']; scale=f['scale']; pts=stem_path(f)
        if stage=='gesture':
            pathline(c,parts,pts,'gesture',3.8*scale,f'{f["id"]}-gesture-axis')
            # Suggested flower-mass circles represent structure, not complete petals.
            pts_ring=[(cx+65*scale*math.cos(a*2*math.pi/72),
                      cy+65*scale*math.sin(a*2*math.pi/72)) for a in range(73)]
            pathline(c,parts,pts_ring,'pencil_light',2.0,f'{f["id"]}-gesture-head-ring')
            disc(c,parts,cx,cy,6*scale,'gesture',f'{f["id"]}-gesture-anchor')
        elif stage=='pencil':
            pathline(c,parts,pts,'pencil',4*scale,f'{f["id"]}-construction-stem')
            for i,(px,py,maj,mn,angle) in enumerate(fpetals[f['id']]):
                petal(c,parts,px,py,maj+1,mn+1,angle,'pencil_light',f'{f["id"]}-draft-petal-{i+1}')
                petal(c,parts,px,py,max(1,maj-2),max(1,mn-2),angle,'petal',f'{f["id"]}-draft-petal-cutout-{i+1}')
            disc(c,parts,cx,cy,26*scale,'pencil_light',f'{f["id"]}-draft-disc')
            disc(c,parts,cx,cy,23*scale,'petal',f'{f["id"]}-draft-disc-interior')
        components.append({'id':f['id'],'centre':list(f['center']),'scale':scale,
                           'petal_count':len(fpetals[f['id']]),'stem_start':list(pts[0]),
                           'stem_end':list(pts[-1]),'stem_mid':list(f['stem_mid'])})
    if stage=='ink':
        # The ground and stem/leaf structures are beneath the flower heads.
        ground=wk.quadratic((35.,465.),(267.,477.),(477.,464.),steps=40)
        pathline(c,parts,ground,'ground',2.5,'ground-suggestion')
        for fi,f in enumerate(FLOWERS):
            name=f['id']; scale=f['scale']; pts=stem_path(f)
            # Two gently asymmetrical attached leaves. One faces outward,
            # one inward, making a plausible connected organic object.
            leaf_data=[(.56,(-1 if fi==0 else 1),1.0),(.74,(1 if fi==0 else -1),.81)]
            for j,(t,side,leafscale) in enumerate(leaf_data):
                anchor=pts[round(t*(len(pts)-1))]
                dx=side*(45*scale*leafscale)
                tip=(anchor[0]+dx,anchor[1]-18*scale*leafscale)
                centre=((anchor[0]+tip[0])/2,(anchor[1]+tip[1])/2)
                angle=math.atan2(tip[1]-anchor[1],tip[0]-anchor[0])
                major=abs(dx)*.55+10*scale; minor=10.5*scale*leafscale
                petal(c,parts,*centre,major+2,minor+1.6,angle,'leaf_border',f'{name}-leaf-{j}-edge')
                petal(c,parts,*centre,major,minor,angle,'leaf',f'{name}-leaf-{j}-colour')
                pathline(c,parts,[anchor,tip],'leaf_vein',2.1*scale,f'{name}-leaf-{j}-vein')
            pathline(c,parts,pts,'stem',7*scale,f'{name}-living-stem')
        # Left big flower (background), then right little one. Both remain
        # separate, with a clear readable gap between their yellow centres.
        for f in FLOWERS:
            cx,cy=f['center'];scale=f['scale'];name=f['id']
            for i,(px,py,maj,mn,ang) in enumerate(fpetals[name]):
                petal(c,parts,px,py,maj+2.3*scale,mn+2.0*scale,ang,'ink',f'{name}-petal-{i+1}-edge')
                petal(c,parts,px,py,maj,mn,ang,'petal',f'{name}-petal-{i+1}-white')
            disc(c,parts,cx,cy,28*scale,'gold_border',f'{name}-center-edge')
            disc(c,parts,cx,cy,25.5*scale,'gold',f'{name}-gold-center')
            disc(c,parts,cx-5*scale,cy-6*scale,10*scale,'gold_highlight',f'{name}-highlight')
            rngf=random.Random(f'WK/ArtSchool01/005/speck/{seed}/{name}')
            for k in range(9):
                a=2*math.pi*k/9+rngf.uniform(-.12,.12)
                radius=rngf.uniform(10,20)*scale
                disc(c,parts,cx+math.cos(a)*radius,cy+math.sin(a)*radius,1.7*scale,'gold_speck',f'{name}-centre-dot-{k}')
    meta={'seed':seed,'stage':stage,'canvas':[S,S],'flowers':components,
          'combined_petals':sum(f['petals'] for f in FLOWERS),
          'relationship':'tall and small camomiles leaning toward each other',
          'source_geometry':'WunderKinder_Lesson_002.Canvas + 004.ellipse',
          'external_image_generation':False,'neural_model':False,
          'teacher':'Art Fairy — existing v004 character, conceptual mentor only'}
    title=f'Lil Dalí Art School Lesson 01: {stage}'
    xml=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">'
         f'<title>{title}</title><desc>Two original procedural camomiles drawn with distinct character, not a generated model image.</desc>'
         +''.join(parts)+'</svg>').encode('utf-8')
    return c,xml,meta


def render(seed:int,out:Path):
    from PIL import Image, ImageDraw, ImageFont
    # Guard all earlier lesson sources AND outputs before rendering or writing.
    before={p.name:sha(p.read_bytes()) for p in PROTECTED if p.is_file()}
    out.mkdir(parents=True,exist_ok=True)
    names={
      'gesture':'WunderKinder_ArtSchool_01_Gesture.png',
      'pencil':'WunderKinder_ArtSchool_01_Pencil.png',
      'ink':'WunderKinder_ArtSchool_01_Final.png',
      'transparent':'WunderKinder_ArtSchool_01_Transparent.png',
      'svg':'WunderKinder_ArtSchool_01_Final.svg',
      'sheet':'WunderKinder_ArtSchool_01_Progress.png',
      'receipt':'WunderKinder_ArtSchool_01_Receipt.json'}
    artworks={}
    for stage in ('gesture','pencil','ink'):
        can,xml,meta=draw_stage(seed,stage)
        artworks[stage]=(can.png(PAPER),can.png(),xml,meta)
        (out/names[stage]).write_bytes(artworks[stage][0])
    (out/names['transparent']).write_bytes(artworks['ink'][1])
    (out/names['svg']).write_bytes(artworks['ink'][2])
    # The gallery is only a presentation composite, not used to make art.
    thumb=330; gap=20; top=53; sheet=Image.new('RGB',(3*thumb+4*gap, thumb+top+2*gap),(250,245,237))
    d=ImageDraw.Draw(sheet)
    for i,stage in enumerate(('gesture','pencil','ink')):
        x=gap+i*(thumb+gap)
        item=Image.open(BytesIO(artworks[stage][0])).convert('RGB').resize((thumb,thumb),Image.Resampling.LANCZOS)
        sheet.paste(item,(x,top))
        d.text((x+10,17),f'{i+1}. {stage.upper()}',fill=(107,88,128))
        d.rectangle((x,top,x+thumb-1,top+thumb-1),outline=(229,212,210),width=1)
    import io
    buf=io.BytesIO();sheet.save(buf,format='PNG',optimize=True)
    sheet_bytes=buf.getvalue();(out/names['sheet']).write_bytes(sheet_bytes)
    # Tests check geometry, decoded images, reproducibility, prior protected
    # state and distinct stage meaning; they DO NOT certify visual excellence.
    g=artworks['gesture'];p=artworks['pencil'];ink=artworks['ink']
    a=Image.open(BytesIO(ink[1])).convert('RGBA')
    v=Image.open(BytesIO(ink[0])).convert('RGBA')
    xml=ET.fromstring(ink[2]);ns={'s':'http://www.w3.org/2000/svg'}
    can2,xml2,meta2=draw_stage(seed,'ink')
    diff=draw_stage(seed+1,'ink')[0].png(PAPER)
    checks={
     'stage_gesture_present':g[3]['stage']=='gesture',
     'stage_pencil_present':p[3]['stage']=='pencil',
     'stage_ink_present':ink[3]['stage']=='ink',
     'gesture_differs_from_pencil':g[0]!=p[0],
     'pencil_differs_from_ink':p[0]!=ink[0],
     'two_subjects_exact':len(ink[3]['flowers'])==2,
     'petals_tall_12_small_11':ink[3]['flowers'][0]['petal_count']==12 and ink[3]['flowers'][1]['petal_count']==11,
     'tall_greater_than_small':ink[3]['flowers'][0]['scale']>ink[3]['flowers'][1]['scale'],
     'stems_lean_toward_each_other':FLOWERS[0]['base'][0]>FLOWERS[0]['center'][0] and FLOWERS[1]['base'][0]<FLOWERS[1]['center'][0],
     'same_seed_byte_identical_png':ink[1]==can2.png() and ink[0]==can2.png(PAPER),
     'same_seed_byte_identical_svg':ink[2]==xml2 and ink[3]==meta2,
     'different_seed_varies_petals':diff!=ink[0],
     'pngs_decode_512_rgba':a.size==(S,S) and v.size==(S,S),
     'transparent_canvas_corners':a.getpixel((0,0))[3]==0 and a.getpixel((511,511))[3]==0,
     'opaque_preview_corners':v.getpixel((0,0))==(*PAPER,255) and v.getpixel((511,511))==(*PAPER,255),
     'golden_center_two_places':all(a.getpixel(tuple(int(v) for v in f['center']))[0]>180 for f in FLOWERS),
     'two_yellow_disc_ids':len([e for e in xml.iter() if e.attrib.get('id','').endswith('-gold-center')])==2,
     'svg_has_no_image_or_font':len(xml.findall('.//s:image',ns))==0 and len(xml.findall('.//s:text',ns))==0,
     'source_count_protected':len(before)>=20,
     'previous_files_untouched':before=={p.name:sha(p.read_bytes()) for p in PROTECTED if p.is_file()},
    }
    assert all(checks.values()), {k:v for k,v in checks.items() if not v}
    result={
     'project':'GPOS / WünderKinder / Lil Dalí','lesson':'Art School 01 / engine 005',
     'qualification':'LOCAL GEOMETRY/RENDER PASS ONLY; owner visual gate pending; no Grandpa/Grandma field test',
     'school_method':'gesture -> pencil construction -> ink -> show/prove (Art School Doodle Lesson 01)',
     'teacher':'Art Fairy v004 conceptual story teacher; no autonomous software worker invoked',
     'source':'WunderKinder_Lesson_005_ArtSchool_01.py','source_sha256':sha(Path(__file__).read_bytes()),
     'reused_source_readonly':['WunderKinder_Lesson_002.py','WunderKinder_Lesson_004.py'],
     'parameters':{'seed':seed,'tall_scale':1.0,'little_scale':.72,'petal_counts':[12,11]},
     'test_results':checks,'passed':sum(checks.values()),'tests':len(checks),
     'protected_file_count':len(before),'previous_sources_untouched':checks['previous_files_untouched'],
     'output_sha256':{fn:sha((out/fn).read_bytes()) for key,fn in names.items() if key!='receipt'},
     'external_image_generator':False,'pretrained_model':False,
     'owner_gate':'No integration; artistic acceptance and name lock remain OWNER HOLD.',
     'next_assignment':'Art School 02 — observation/gesture: compare leaning flowers vs stiff geometry; optionally draw one small leaf variation.'}
    (out/names['receipt']).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return result


def main():
    arg=argparse.ArgumentParser()
    arg.add_argument('--seed',type=int,default=20261105)
    arg.add_argument('--output-dir',type=Path,default=HERE)
    opts=arg.parse_args()
    res=render(opts.seed,opts.output_dir)
    print(json.dumps({'passed':res['passed'],'tests':res['tests'],'source_sha256':res['source_sha256'],
                      'output_sha256':res['output_sha256']},indent=2))
if __name__=='__main__': main()
