#!/usr/bin/env python3
"""GPOS / WünderKinder — Lil Dalí Art School Lesson 02: The Gentle Breeze.

Fully original drawing output using the previous WünderKinder geometry engine.
Borrowed reference: Art School's recovered gesture -> pencil -> ink -> proof.
No ImageGen, pretrained image model, borrowed image or external font.
Pillow is used ONLY to decode image outputs and arrange QA contact sheets.

Example:
 python WunderKinder_Lesson_006_ArtSchool_02.py --seed 20261106 --output-dir /mnt/data
"""
from __future__ import annotations
import argparse, hashlib, io, json, math, random, sys
from pathlib import Path
from xml.etree import ElementTree as ET
from typing import Optional

import WunderKinder_Lesson_002 as wk
import WunderKinder_Lesson_004 as wk4

HERE=Path(__file__).resolve().parent
SIZE=512
PAPER=(252,247,239)
P={
  'gesture':(169,137,160),'draft':(187,179,188),'draft_white':(252,247,239),
  'breeze':(137,194,210),'wind_light':(193,221,225),'breeze_darker':(128,177,197),
  'petal_edge':(165,166,184),'white':(255,254,250),
  'sun_rim':(202,143,53),'sun':(251,205,76),'sunlight':(255,228,124),'freckles':(218,153,61),
  'stem':(74,146,92),'leaf_edge':(66,139,83),'leaf':(139,189,115),'leaf_vein':(205,226,157),
  'earth':(180,200,155),
}
FLOWERS=[
  {'id':'big','base':(138.,468.),'calm_head':(142.,176.),'scale':1.0,'petals':12},
  {'id':'small','base':(313.,469.),'calm_head':(345.,235.),'scale':.72,'petals':11},
]
NAMES={
 'calm':'WunderKinder_ArtSchool_02_Calm.png',
 'breeze':'WunderKinder_ArtSchool_02_Breeze.png',
 'gesture':'WunderKinder_ArtSchool_02_Gesture.png',
 'pencil':'WunderKinder_ArtSchool_02_Pencil.png',
 'transparent':'WunderKinder_ArtSchool_02_Transparent.png',
 'svg':'WunderKinder_ArtSchool_02_Breeze.svg',
 'comparison':'WunderKinder_ArtSchool_02_Before_After.png',
 'progress':'WunderKinder_ArtSchool_02_Progress.png',
 'receipt':'WunderKinder_ArtSchool_02_Receipt.json',
}


def sha(data): return hashlib.sha256(data).hexdigest()
def col(name): return '#%02x%02x%02x'%P[name]

def stroke(canvas,parts,pts,colour,width,tag):
    m=canvas.new_ink(P[colour]);canvas.polyline(m,pts,width/2.)
    parts.append(wk4.line_svg(pts,P[colour],width,tag))

def disc(canvas,parts,x,y,r,colour,tag):
    m=canvas.new_ink(P[colour]);canvas.circle(m,x,y,r)
    parts.append(f'<circle id="{tag}" cx="{x:.3f}" cy="{y:.3f}" r="{r:.3f}" fill="{col(colour)}"/>')

def oval(canvas,parts,x,y,a,b,theta,colour,tag):
    m=canvas.new_ink(P[colour]);wk4.ellipse(canvas,m,x,y,a,b,theta)
    parts.append(wk4.oval_svg(x,y,a,b,theta,P[colour],tag))

def bezi(p,c,q,n=34):return wk.quadratic(p,c,q,steps=n)

def specs(f,wind):
    # Plant roots remain fixed; only flexible parts respond to wind.
    base=f['base']; bx,by=base
    calm_x,hy=f['calm_head']
    head=(calm_x+(61. if f['id']=='big' else 46.)*wind,hy+(2 if f['id']=='big' else -6)*wind)
    control=((bx+head[0])/2.+15*wind,by-(by-head[1])*.50)
    stem=bezi((head[0]-2*f['scale'],head[1]+23*f['scale']),control,base,n=48)
    return head,stem

def petal_specs(f,head,wind,rng):
    cx,cy=head;s=f['scale'];n=f['petals'];p=[]
    for i in range(n):
        angle=-math.pi/2 + 2*math.pi*i/n+rng.uniform(-.065,.065)
        # Wind bends petals downstream, subtly altering their directions.
        sweep=(.10*wind) * (1. + .16*math.sin(angle))
        orient=angle+sweep
        radius=(61.+rng.uniform(-3.1,3.1))*s
        x=cx+math.cos(angle)*radius+(5.8*wind*s)
        y=cy+math.sin(angle)*radius+(1.4*wind*s)
        a=(45.+rng.uniform(-4.,4.))*s
        b=(17.+rng.uniform(-1.0,1.3))*s
        p.append((x,y,a,b,orient))
    return p

def wind_strokes(canvas,parts,wind,stage):
    if wind==0:return 0
    # The wind has no visible "body": draw light, childlike air-motion hints.
    # Endpoints are tapered in intent but deliberately soft and imperfect.
    tracks=[
      ((17,105),(56,85),(94,89)),
      ((20,124),(54,111),(78,114)),
      ((272,66),(316,48),(368,64)),
      ((278,86),(309,72),(346,82)),
      ((391,139),(432,129),(489,139)),
      ((411,156),(451,150),(481,158)),
      ((31,324),(66,304),(101,313)),
    ]
    for i,(a,b,c) in enumerate(tracks):
        shade='wind_light' if i%2 else 'breeze'
        width=(2.0 if stage!='gesture' else 2.35)*(0.78+wind*.22)
        stroke(canvas,parts,bezi(a,b,c,26),shade,width,f'wind-stroke-{i+1}')
    # Three short dashes near a floating petal hint at its path.
    if stage=='ink':
        for i,(x,y) in enumerate(((416,96),(427,88),(436,79))):
            stroke(canvas,parts,bezi((x-9,y+4),(x-2,y-2),(x+5,y-2),12),'wind_light',1.5,f'petal-trail-{i}')
    return len(tracks)

def draw_scene(seed=20261106,wind=1.0,stage='ink'):
    assert 0<=wind<=1 and stage in ('gesture','pencil','ink')
    wind=float(wind)  # canonicalize numeric identity for exact SVG replay
    rng=random.Random(f'WK-Art-School-02-geometry/{seed}')
    cfg=[]
    for f in FLOWERS:
        head,st=specs(f,wind)
        petals=petal_specs(f,head,wind,rng)
        cfg.append((f,head,st,petals))
    canvas=wk.Canvas(SIZE,SIZE);parts=[]
    nwind=wind_strokes(canvas,parts,wind,stage)
    if stage=='gesture':
        for f,head,st,petals in cfg:
            s=f['scale'];cx,cy=head
            stroke(canvas,parts,st,'gesture',3.3*s,f'{f["id"]}-gesture-stem')
            ring=[(cx+(66*s)*math.cos(t*2*math.pi/64),cy+(66*s)*math.sin(t*2*math.pi/64)) for t in range(65)]
            stroke(canvas,parts,ring,'draft',1.5,f'{f["id"]}-gesture-mass')
            disc(canvas,parts,cx,cy,4.5*s,'gesture',f'{f["id"]}-gesture-head')
        # Wind direction mark made from strokes, not a generated symbol.
        if wind>0:
            track=bezi((116,386),(186,368),(226,382),25)
            stroke(canvas,parts,track,'breeze_darker',2.0,'breeze-intention-axis')
            stroke(canvas,parts,[(215,374),(226,382),(213,390)],'breeze_darker',2.,'breeze-intention-tip')
    elif stage=='pencil':
        for f,head,st,petals in cfg:
            s=f['scale'];cx,cy=head
            stroke(canvas,parts,st,'draft',3.2*s,f'{f["id"]}-draft-stem')
            for i,(x,y,a,b,angle) in enumerate(petals):
                oval(canvas,parts,x,y,a+1.3,b+1.4,angle,'draft',f'{f["id"]}-sketch-outline-{i}')
                oval(canvas,parts,x,y,a-1.4,b-1.,angle,'draft_white',f'{f["id"]}-sketch-white-{i}')
            disc(canvas,parts,cx,cy,25*s,'draft',f'{f["id"]}-draft-disc-rim')
            disc(canvas,parts,cx,cy,22*s,'draft_white',f'{f["id"]}-draft-disc')
    else:
        # Ground and growing parts behind blooms.
        stroke(canvas,parts,bezi((30,472),(270,478),(483,469),40),'earth',2.1,'earth-line')
        for j,(f,head,st,petals) in enumerate(cfg):
            s=f['scale'];name=f['id']
            # Two asymmetrical leaves. Anchor points are sampled ON stem.
            for k,(ratio,side) in enumerate(((.48,-1 if j==0 else 1),(.72,1 if j==0 else -1))):
                anchor=st[round(ratio*(len(st)-1))]
                dx=side*(47*s if k==0 else 42*s)
                dy=-17*s if k==0 else -13*s
                tip=(anchor[0]+dx+9*wind*s,anchor[1]+dy)
                pos=((anchor[0]+tip[0])/2,(anchor[1]+tip[1])/2)
                angle=math.atan2(tip[1]-anchor[1],tip[0]-anchor[0])
                rx=abs(dx)*.58+9*s;ry=(11.2 if k==0 else 10.2)*s
                oval(canvas,parts,*pos,rx+2*s,ry+1.5*s,angle,'leaf_edge',f'{name}-leaf-{k}-edge')
                oval(canvas,parts,*pos,rx,ry,angle,'leaf',f'{name}-leaf-{k}-fill')
                stroke(canvas,parts,[anchor,tip],'leaf_vein',2.0*s,f'{name}-leaf-{k}-vein')
            stroke(canvas,parts,st,'stem',7.2*s,f'{name}-stem')
        for f,head,st,petals in cfg:
            name=f['id'];s=f['scale'];cx,cy=head
            for i,(x,y,a,b,angle) in enumerate(petals):
                oval(canvas,parts,x,y,a+2.2*s,b+1.9*s,angle,'petal_edge',f'{name}-petal-{i+1}-edge')
                oval(canvas,parts,x,y,a,b,angle,'white',f'{name}-petal-{i+1}-fill')
            disc(canvas,parts,cx,cy,27.4*s,'sun_rim',f'{name}-centre-rim')
            disc(canvas,parts,cx,cy,24.7*s,'sun',f'{name}-centre-yellow')
            disc(canvas,parts,cx-5*s,cy-7*s,10.5*s,'sunlight',f'{name}-centre-light')
            for i in range(10):
                rand=random.Random(f'WK06-speck-{seed}-{name}-{i}')
                theta=2*math.pi*i/10+rand.uniform(-.1,.1)
                r=rand.uniform(11,20)*s
                disc(canvas,parts,cx+math.cos(theta)*r,cy+math.sin(theta)*r,1.7*s,'freckles',f'{name}-pollen-{i}')
        if wind>0:
            # One carried petal demonstrates the scene's direction, not an extra bloom.
            x,y=451.,93.
            oval(canvas,parts,x,y,19.4,8.8,-.44,'petal_edge','floating-petal-edge')
            oval(canvas,parts,x,y,17.3,6.9,-.44,'white','floating-petal-fill')
    elements=[]
    for f,head,st,petals in cfg:
        elements.append({'id':f['id'],'centre':[round(x,2) for x in head],
          'root':[round(x,2) for x in f['base']],'scale':f['scale'],
          'petal_count':len(petals),'stem_points':len(st),
          'stem_begin':[round(x,2) for x in st[0]], 'stem_end':[round(x,2) for x in st[-1]]})
    meta={'seed':seed,'wind_strength':wind,'stage':stage,'canvas':[SIZE,SIZE],
          'wind_direction':'left-to-right' if wind else 'calm',
          'wind_stroke_count':nwind,'floating_petal':stage=='ink' and wind>0,
          'flowers':elements,'petal_sweep_max_radians':round(.116*wind,4),
          'source_engine':'WunderKinder_Lesson_002.Canvas + WunderKinder_Lesson_004.ellipse',
          'methods':'GPOS Art School gesture -> pencil -> ink -> QA',
          'external_image_creator':False,'neural_training':False,
          'teacher':'Adult Art Fairy v004, represented in creative brief; not running as agent'}
    vector=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">'
          f'<title>WünderKinder — Lil Dalí Art School 02: {stage} wind {wind}</title>'
          '<desc>Original procedural shapes; wind changes flower head positions, stem curvature, petal angles.</desc>'
          +''.join(parts)+'</svg>').encode('utf8')
    return canvas,vector,meta


def make_sheet(preview_list, labels, cols=2):
    from PIL import Image,ImageDraw
    side=432;gap=20;top=56;footer=16
    rows=(len(preview_list)+cols-1)//cols
    W=cols*side+(cols+1)*gap
    H=rows*(side+top)+gap+footer
    sheet=Image.new('RGB',(W,H),(250,245,238));d=ImageDraw.Draw(sheet)
    for i,(blob,label) in enumerate(zip(preview_list,labels)):
        row=i//cols;column=i%cols
        x=gap+column*(side+gap);y=gap+row*(side+top)
        img=Image.open(io.BytesIO(blob)).convert('RGB').resize((side,side),Image.Resampling.LANCZOS)
        sheet.paste(img,(x,y+35))
        d.text((x+8,y+11),label,fill=(105,89,130),stroke_width=0)
        d.rectangle((x,y+35,x+side-1,y+side+34),outline=(223,206,206),width=1)
    out=io.BytesIO();sheet.save(out,format='PNG',optimize=True)
    return out.getvalue()


def run(seed:int,out:Path):
    from PIL import Image
    # No writes to previous lesson files. Snapshot the actual prior source/output bytes.
    protect={p.name:sha(p.read_bytes()) for p in HERE.glob('WunderKinder*')
             if p.is_file() and not p.name.startswith('WunderKinder_ArtSchool_02_')
             and p.name!='WunderKinder_Lesson_006_ArtSchool_02.py'}
    out.mkdir(parents=True,exist_ok=True)
    calm=draw_scene(seed,wind=0,stage='ink')
    gesture=draw_scene(seed,wind=1,stage='gesture')
    pencil=draw_scene(seed,wind=1,stage='pencil')
    breeze=draw_scene(seed,wind=1,stage='ink')
    views={'calm':calm[0].png(PAPER), 'gesture':gesture[0].png(PAPER),
           'pencil':pencil[0].png(PAPER), 'breeze':breeze[0].png(PAPER),
           'transparent':breeze[0].png(), 'svg':breeze[1]}
    views['comparison']=make_sheet([views['calm'],views['breeze']],['1   CALM / STILL AIR','2   GENTLE BREEZE / LEFT TO RIGHT'])
    views['progress']=make_sheet([views['gesture'],views['pencil'],views['breeze']],
                               ['1   GESTURE / SHOW MOVEMENT','2   PENCIL / BUILD SHAPES','3   INK / SHOW THE WIND'],cols=3)
    # Avoid making claims of independently executed human visual QA.
    for key,value in views.items():
        (out/NAMES[key]).write_bytes(value)
    # Validate actual decoded pixels/geometry, difference and no remote dependency.
    img=Image.open(io.BytesIO(views['transparent'])).convert('RGBA')
    opaque=Image.open(io.BytesIO(views['breeze'])).convert('RGBA')
    svgroot=ET.fromstring(views['svg'])
    nspace={'s':'http://www.w3.org/2000/svg'}
    rerender=draw_scene(seed,1.,'ink')
    changed=draw_scene(seed+1,1.,'ink')
    changes=[breeze[2]['flowers'][i]['centre'][0]-calm[2]['flowers'][i]['centre'][0] for i in range(2)]
    checks={
      'two_camomiles':len(breeze[2]['flowers'])==2,
      'expected_petal_counts':[f['petal_count'] for f in breeze[2]['flowers']]==[12,11],
      'both_flower_heads_move_downwind':all(dx>35 for dx in changes),
      'roots_stay_in_same_positions':all(breeze[2]['flowers'][i]['root']==calm[2]['flowers'][i]['root'] for i in range(2)),
      'stems_reach_heads_and_roots':all(f['stem_begin'][1]<f['root'][1] and f['stem_end']==f['root'] for f in breeze[2]['flowers']),
      'wind_visual_exists_only_when_breezy':breeze[2]['wind_stroke_count']>0 and calm[2]['wind_stroke_count']==0,
      'floating_petal_only_in_wind':breeze[2]['floating_petal'] and not calm[2]['floating_petal'],
      'three_drawing_stages':len({gesture[2]['stage'],pencil[2]['stage'],breeze[2]['stage']})==3,
      'stages_visibly_distinct':len({views['gesture'],views['pencil'],views['breeze']})==3,
      'calm_and_breeze_visibly_distinct':views['calm']!=views['breeze'],
      'same_seed_png_exact_replay':views['transparent']==rerender[0].png() and views['breeze']==rerender[0].png(PAPER),
      'same_seed_svg_exact_replay':breeze[1]==rerender[1] and breeze[2]==rerender[2],
      'different_seed_changes_art':breeze[0].png(PAPER)!=changed[0].png(PAPER),
      'png_dimensions_512':img.size==(SIZE,SIZE) and opaque.size==(SIZE,SIZE),
      'transparent_corners':img.getpixel((0,0))[3]==0 and img.getpixel((511,511))[3]==0,
      'matte_corners':opaque.getpixel((0,0))==(*PAPER,255) and opaque.getpixel((511,511))==(*PAPER,255),
      'svg_has_two_yellow_centres':sum(e.attrib.get('id','').endswith('-centre-yellow') for e in svgroot.iter())==2,
      'svg_contains_wind_and_detached_petal':sum(e.attrib.get('id','').startswith('wind-stroke-') for e in svgroot.iter())>=6 and any(e.attrib.get('id')=='floating-petal-fill' for e in svgroot.iter()),
      'svg_without_external_images_or_fonts':not svgroot.findall('.//s:image',nspace) and not svgroot.findall('.//s:text',nspace),
      'parent_sources_exist':all((HERE/f'WunderKinder_Lesson_00{n}.py').is_file() for n in [2,4]),
      'previous_assets_protected':protect=={p.name:sha(p.read_bytes()) for p in HERE.glob('WunderKinder*') if p.is_file() and not p.name.startswith('WunderKinder_ArtSchool_02_') and p.name!='WunderKinder_Lesson_006_ArtSchool_02.py'},
    }
    failures=[k for k,v in checks.items() if not v]
    if failures:raise RuntimeError(f'Failed: {failures}')
    receipt={
      'title':'GPOS WünderKinder — Lil Dalí Art School Lesson 02',
      'qualification':'LOCAL PROCEDURAL RENDER / GEOMETRY PASS; VISUAL OWNER GATE OPEN; DEVICE NOT TESTED',
      'curriculum':'Recovered Art School gesture -> pencil -> ink -> prove method',
      'teacher':'Art Fairy v004 conceptual instructor only; no autonomous actor run',
      'source_file':Path(__file__).name,'source_sha256':sha(Path(__file__).read_bytes()),
      'parents_readonly':{p:sha((HERE/p).read_bytes()) for p in ['WunderKinder_Lesson_002.py','WunderKinder_Lesson_004.py','WunderKinder_Lesson_005_ArtSchool_01.py']},
      'parameters':{'seed':seed,'calm_strength':0.,'breeze_strength':1.,'head_shift_x_px':changes,'petal_counts':[12,11]},
      'checks':checks,'pass_count':sum(checks.values()),'check_count':len(checks),
      'protected_previous_file_count':len(protect),
      'files_sha256':{NAMES[k]:sha(v) for k,v in views.items()},
      'external_image_generation':False,'pretrained_model':False,'autonomous_fairy_worker':False,
      'next_recommended_lesson':'Art School 03: petals in motion or a tiny butterfly, after Owner review',
      'hold':['Owner artistic acceptance','no device field test','no source promotion or app integration']}
    (out/NAMES['receipt']).write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'passed':receipt['pass_count'],'total':receipt['check_count'],
                      'head_shift_px':changes,'files':{k:sha(v) for k,v in views.items()},
                      'protected':len(protect)},ensure_ascii=False))
    return receipt

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--seed',type=int,default=20261106)
    cli.add_argument('--output-dir',default=str(HERE))
    a=cli.parse_args()
    run(a.seed,Path(a.output_dir))
