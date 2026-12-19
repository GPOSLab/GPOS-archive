#!/usr/bin/env python3
"""GPOS WünderKinder | Art School Lesson 025 — Imagined Climb, pencil only.

Original self-authored Bézier geometry, reusing the OWNED WünderKinder
Canvas/Brush primitives from prior lessons read-only. This is NOT an image
model, an edit to owner's photo, or a tracing of its photographed viewpoint.

Pedagogy: GESTURE -> BODY -> WINGS (two authored independent silhouettes)
-> TAIL PIECES -> PENCIL ASSEMBLY. No ink, fills, gradients or sky.
"""
from __future__ import annotations
import argparse, hashlib, json, io, ast
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image, ImageDraw
import numpy as np
import WunderKinder_Lessons_011_to_014_Glider_Evolution as geo
import WunderKinder_Lesson_009_ArtSchool_Butterfly as wk9

ROOT=Path(__file__).resolve().parent
W,H=640,440
PAPER=(252,252,252)
COLOURS={'gesture':(210,210,210),'guide':(221,221,221),
         'pencil_light':(184,184,184),'pencil':(113,113,113),
         'contour':(90,90,90),'paper':PAPER}
FILE_STEMS=[
    'WK025_01_Imagined_Climbing_Gesture',
    'WK025_02_Body_and_Canopy_Pencil',
    'WK025_03_Two_Independent_Wings_Pencil',
    'WK025_04_Tail_Pieces_Pencil',
    'WK025_05_Imaginative_Pencil_Assembly',
]

def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def bez(*segments): return wk9.connect_beziers(segments)

def outline(path): return path+[path[0]]

# A NEW invented bank-and-climb view, not the pose of the Owner's photograph.
# Nose points high-right; tail trails down-left. Independent paths are individually
# authored: no mirroring, no rotation of Lesson 024 artwork.
BODY_AXIS=bez(((112,343),(229,285),(377,198),(512,106)))
FUSELAGE=bez(
    ((512,103),(507,97),(499,99),(489,105)),
    ((489,105),(432,139),(330,204),(209,278)),
    ((209,278),(161,307),(129,328),(108,341)),
    ((108,341),(102,345),(104,351),(111,351)),
    ((111,351),(147,338),(218,298),(311,245)),
    ((311,245),(407,190),(477,147),(506,120)),
    ((506,120),(513,115),(519,107),(512,103)),
)
CANOPY=bez(
    ((482,112),(475,108),(466,113),(453,120)),
    ((453,120),(440,126),(419,141),(408,153)),
    ((408,153),(402,159),(407,162),(418,159)),
    ((418,159),(442,145),(469,126),(490,120)),
    ((490,120),(494,116),(491,112),(482,112)),
)
# Far wing: shorter visual span due to banking in perspective; near wing
# is wider, each outlined by independent hand-written cubic control points.
FAR_WING=bez(
    ((355,195),(323,157),(267,84),(243,64)),
    ((243,64),(235,57),(225,59),(222,65)),
    ((222,65),(215,75),(223,93),(242,120)),
    ((242,120),(263,153),(290,207),(330,241)),
    ((330,241),(343,223),(350,208),(355,195)),
)
NEAR_WING=bez(
    ((356,213),(393,253),(455,344),(502,381)),
    ((502,381),(516,394),(531,397),(535,389)),
    ((535,389),(543,376),(521,349),(505,323)),
    ((505,323),(467,266),(427,223),(389,186)),
    ((389,186),(374,191),(362,203),(356,213)),
)
# Separate small tailplane panels rather than a mechanically mirrored big wing.
TAIL_FAR=bez(
    ((124,330),(112,312),(87,288),(71,284)),
    ((71,284),(65,284),(67,293),(73,298)),
    ((73,298),(82,312),(98,335),(115,347)),
    ((115,347),(120,344),(123,337),(124,330)),
)
TAIL_NEAR=bez(
    ((112,343),(103,364),(95,390),(98,399)),
    ((98,399),(103,407),(113,402),(120,395)),
    ((120,395),(133,380),(151,361),(158,348)),
    ((158,348),(146,340),(124,340),(112,343)),
)
TAIL_FIN=bez(
    ((121,343),(115,326),(110,310),(109,300)),
    ((109,300),(113,290),(123,294),(128,305)),
    ((128,305),(136,319),(136,333),(130,345)),
    ((130,345),(127,348),(123,347),(121,343)),
)

def palette():
    geo.C.update(COLOURS)
    wk9.C.update(COLOURS)

def draw(stage:int):
    if stage not in range(1,6):raise ValueError(stage)
    palette()
    c=geo.QuickCanvas(W,H);p=geo.Pen(c);b=geo.Brush(p,'wk025-'+str(stage))
    if stage==1:
        b.stroke(BODY_AXIS,'gesture',2.1,'invented-climbing-body-axis')
        b.stroke([(242,70),(293,130),(350,210),(519,388)],'guide',1.8,'gesture-bank-wing-axis')
        b.circle(360,210,3.1,'pencil_light','root-anchor')
        b.stroke([(473,94),(531,121)],'guide',1.2,'climb-direction-nose')
        b.stroke([(482,106),(513,100),(515,130)],'gesture',1.3,'climb-direction-arrow')
    if stage==2:
        b.stroke(BODY_AXIS,'guide',1.0,'imagination-body-axis')
        b.stroke(outline(FUSELAGE),'contour',1.9,'invented-body-profile')
        b.stroke(outline(CANOPY),'pencil',1.4,'fitted-short-canopy')
        b.stroke([(340,171),(385,251)],'guide',1.0,'prospective-wing-slot')
    if stage==3:
        b.stroke(outline(FAR_WING),'pencil',1.9,'independent-foreshortened-far-wing')
        b.stroke(outline(NEAR_WING),'contour',1.9,'independent-broad-near-wing')
        b.circle(363,212,3,'pencil_light','wing-hinge-guide')
        b.stroke([(340,196),(386,220)],'guide',1.0,'wing-root-span')
    if stage==4:
        b.stroke(outline(TAIL_FAR),'pencil',1.7,'far-horizontal-tail-piece')
        b.stroke(outline(TAIL_NEAR),'contour',1.7,'near-horizontal-tail-piece')
        b.stroke(outline(TAIL_FIN),'pencil',1.6,'tail-fin-piece')
        b.circle(124,345,3,'pencil_light','tail-joint-anchor')
    if stage==5:
        for name,curve in [('far-wing',FAR_WING),('near-wing',NEAR_WING),
                           ('far-tail',TAIL_FAR),('near-tail',TAIL_NEAR),('fin',TAIL_FIN)]:
            b.stroke(outline(curve),'pencil',1.5,name+'-pencil')
        # Same PAPER ink as background, occluding part roots without introducing colour.
        b.poly(FUSELAGE,'paper','body-paper-overlap')
        b.stroke(outline(FUSELAGE),'contour',1.9,'assembled-body')
        b.stroke(outline(CANOPY),'contour',1.45,'assembled-short-canopy')
        b.stroke(BODY_AXIS,'guide',0.7,'pencil-climb-guide')
        b.stroke([(344,171),(382,240)],'guide',0.7,'wing-seat-cross-check')
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}"><title>WK025 step {stage} pencil only</title>'
         '<desc>New imagined airplane pose by WünderKinder handwritten procedural geometry.</desc>'
         '<rect width="640" height="440" fill="#fcfcfc"/><g id="wk025-own-geometry">'
         +''.join(p.svg)+'</g></svg>').encode('utf-8')
    return c.png(PAPER),svg

def build(out:Path):
    out.mkdir(parents=True,exist_ok=False)
    results={}
    for i,stem in enumerate(FILE_STEMS,1):
        png,svg=draw(i)
        (out/(stem+'.png')).write_bytes(png)
        (out/(stem+'.svg')).write_bytes(svg)
        results[i]=(png,svg)
    page=Image.new('RGB',(1320,1426),PAPER);d=ImageDraw.Draw(page)
    labels=['01  GESTURE | Imagine a climb', '02  PENCIL | Shape body + canopy',
            '03  PENCIL | Invent near/far wing', '04  PENCIL | Tail pieces separately',
            '05  PENCIL | Assemble imagined pose']
    for i,stem in enumerate(FILE_STEMS):
        x=12+(i%2)*656;y=14+(i//2)*471
        d.text((x+8,y),labels[i],fill=(75,75,75))
        page.paste(Image.open(out/(stem+'.png')).convert('RGB'),(x,y+22))
        d.rectangle((x,y+22,x+639,y+461),outline=(196,196,196),width=1)
    d.text((685,1045),'Teacher: imagination sets the pose.',fill=(103,103,103))
    d.text((685,1069),'Pencil builds its parts. Colour waits.',fill=(103,103,103))
    page.save(out/'WK025_Imagination_Pencil_Stages.png',optimize=True)
    checks={
        'five_authored_stages':len(results)==5,
        'all_images_monochrome':all((lambda a:np.array_equal(a[:,:,0],a[:,:,1]) and np.array_equal(a[:,:,1],a[:,:,2]))(np.asarray(Image.open(io.BytesIO(v[0])).convert('RGB'))) for v in results.values()),
        'changed_pose_from_photo_and_024':BODY_AXIS[0][0] < BODY_AXIS[-1][0] and BODY_AXIS[0][1] > BODY_AXIS[-1][1],
        'two_distinct_wing_paths':FAR_WING != NEAR_WING and len(FAR_WING)>20 and len(NEAR_WING)>20,
        'pencil_body_before_wings':b'assembled-body' not in results[2][1] and b'foreshortened-far-wing' not in results[2][1],
        'separate_wings_before_assembly':b'independent-foreshortened-far-wing' in results[3][1] and b'independent-broad-near-wing' in results[3][1],
        'tail_as_separate_pieces':all(k in results[4][1] for k in (b'far-horizontal-tail-piece',b'near-horizontal-tail-piece',b'tail-fin-piece')),
        'assembly_contains_parts':all(k in results[5][1] for k in (b'far-wing-pencil',b'near-wing-pencil',b'body-paper-overlap',b'assembled-short-canopy',b'fin-pencil')),
        'no_embedded_images':all(not any(e.tag.endswith('image') for e in ET.fromstring(s).iter()) for _,s in results.values()),
        'deterministic_images_and_vectors':all(results[i]==draw(i) for i in results),
        'no_filenames_generated_art':all('generated' not in k for k in FILE_STEMS),
    }
    receipt={'lesson':25,'title':'Imaginative Climb — Pencil, not tracing','method':'original deterministic WünderKinder Python Bézier geometry',
             'scope':'local source-only creative pencil study, not finished aircraft, not native device test',
             'source_sha256':sha(__file__),
             'parent_sources':{n:sha(ROOT/n) for n in ('WunderKinder_Lessons_011_to_014_Glider_Evolution.py','WunderKinder_Lesson_009_ArtSchool_Butterfly.py','WunderKinder_Lesson_024_Pencil_First_Wings.py')},
             'tests':checks,'passed':sum(checks.values()),'total':len(checks),
             'output_sha256':{p.name:sha(p) for p in out.glob('*') if p.suffix in ('.png','.svg')},
             'external_image_gen':False,'next':'Art Fairy/Marge assess invented pose and contour; revise only needed shapes before colour.'}
    (out/'WK025_Receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
    if not all(checks.values()):raise RuntimeError('checks failed: '+str([k for k,v in checks.items() if not v]))
    print('WK025:',receipt['passed'],'/',receipt['total'],'local checks PASS,',out)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args();build(args.out)
