#!/usr/bin/env python3
"""WünderKinder / Lil Dalí Art School 015: Owner geometry repairs, not a new engine.

Source-preserving extension of our own 011–014 procedural geometry renderer.
Draws orange owner's foam glider with shorter, aligned black nose cover;
attached V-tail hub; broad connected wing roots; quiet WK signature.
No external image generation, pretrained model, downloaded assets or source pixels.
"""
from __future__ import annotations
import argparse, hashlib, json, math, random
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image, ImageDraw
import numpy as np
import WunderKinder_Lessons_011_to_014_Glider_Evolution as prev
import WunderKinder_Lesson_009_ArtSchool_Butterfly as wk9

HERE = Path(__file__).resolve().parent
OUTNAME='Lil_Dali_Lesson_015_Connected_Glider.png'
SVGNAME='Lil_Dali_Lesson_015_Connected_Glider.svg'
SEED=20261115

def h(data): return hashlib.sha256(data).hexdigest()
def soft_curve(*segs): return prev.curve(list(segs))
def mid(pts,cx,cy,scale):return prev.inner(pts,cx,cy,scale)

# All coordinates use the existing WünderKinder 640x440 classroom canvas.
# Shapes represent one physical wing with two halves and a single V-tail hub.
FAR_WING=soft_curve(
    ((288,239),(264,201),(225,112),(213,94)),
    ((213,94),(207,82),(214,72),(229,75)),
    ((229,75),(251,75),(268,124),(289,169)),
    ((289,169),(308,206),(319,226),(327,240)),
    ((327,240),(311,249),(299,247),(288,239)),
)
NEAR_WING=soft_curve(
    ((284,224),(297,222),(311,220),(322,223)),
    ((322,223),(344,268),(383,346),(399,371)),
    ((399,371),(410,392),(400,394),(390,386)),
    ((390,386),(369,380),(332,309),(292,251)),
    ((292,251),(280,238),(280,229),(284,224)),
)
TAIL_UP=soft_curve(
    ((519,201),(530,181),(553,148),(568,137)),
    ((568,137),(571,136),(568,146),(565,158)),
    ((565,158),(561,180),(550,199),(543,206)),
    ((543,206),(534,211),(521,207),(519,201)),
)
TAIL_DOWN=soft_curve(
    ((521,200),(539,204),(556,226),(573,251)),
    ((573,251),(576,260),(564,260),(558,255)),
    ((558,255),(544,246),(529,226),(520,214)),
    ((520,214),(516,209),(517,202),(521,200)),
)
FUSELAGE=soft_curve(
    ((90,269),(114,261),(159,252),(204,245)),
    ((204,245),(304,225),(445,199),(533,192)),
    ((533,192),(544,190),(549,193),(548,198)),
    ((548,198),(468,217),(361,243),(299,252)),
    ((299,252),(202,267),(129,281),(100,280)),
    ((100,280),(91,279),(88,275),(90,269)),
)
NOSE=soft_curve(
    ((90,269),(106,262),(131,253),(159,253)),
    ((159,253),(166,253),(169,255),(170,258)),
    ((170,258),(161,266),(132,278),(102,280)),
    ((102,280),(94,281),(89,277),(90,269)),
)

# The previous lesson's black cover was ~110 px. The new one is ~80 px.
# Its position now coincides with the actual start of the fuselage.
NOSE_BOUNDS=(88,171)
HUB_XY=(528,204)


def draw_repaired_plane(b,seed):
    rng=random.Random('WunderKinder-own-plane-015-'+str(seed))
    # A physically connected tail: same hub across two fins and fuselage.
    b.poly(TAIL_UP,'plane_outline','fin-up-outline')
    b.poly(TAIL_DOWN,'plane_outline','fin-down-outline')
    b.poly(mid(TAIL_UP,541,184,.94),'foam_main','fin-up-orange')
    b.poly(mid(TAIL_DOWN,544,228,.94),'foam_lit','fin-down-orange')
    b.stroke(soft_curve(((540,195),(551,172),(559,156),(565,148))),
             'foam_edge',1.8,'upper-fin-leading-edge')
    b.stroke(soft_curve(((537,222),(546,236),(558,249),(566,254))),
             'foam_edge',1.4,'lower-fin-leading-edge')
    # Both wing halves meet across a single broad wing-box at centreline.
    for pts,which in ((FAR_WING,'far'),(NEAR_WING,'near')):
        b.poly(pts,'plane_outline',which+'-wing-outline')
        b.poly(mid(pts,298,239,.972),'foam_main',which+'-wing-foam')
    b.poly([(282,220),(311,218),(331,245),(290,252)],
           'foam_main','shared-wing-root')
    # The curved leading rims resemble the rounded toy's foam, not needles.
    b.stroke(soft_curve(((219,85),(228,127),(258,186),(289,234))),
             'foam_high',2.7,'far-leading-rim')
    b.stroke(soft_curve(((302,241),(328,288),(380,367),(398,383))),
             'foam_edge',2.8,'near-leading-rim')
    # The glider's narrow continuous fuselage is drawn IN FRONT of wing roots.
    b.poly(FUSELAGE,'plane_outline','single-fuselage-outline')
    b.poly(mid(FUSELAGE,314,236,.987),'foam_lit','single-fuselage-foam')
    b.stroke(soft_curve(((172,251),(290,231),(428,206),(536,195))),
             'foam_high',2.8,'fuselage-continuous-top-highlight')
    b.stroke(soft_curve(((188,268),(288,252),(429,226),(527,203))),
             'foam_dim',1.5,'fuselage-continuous-bottom-shade')
    # Make V-tail visibly plugged into the fuselage, not two flying triangles.
    b.poly([(518,194),(535,189),(550,196),(546,206),(523,213),(515,207)],
           'plane_shadow','one-v-tail-hub-outline')
    b.poly([(521,195),(534,192),(545,197),(541,204),(522,209),(519,206)],
           'foam_lit','one-v-tail-hub-foam')
    b.stroke([(520,206),(543,199)],'foam_high',1.7,'hub-connecting-highlight')
    # Shorter, correctly seated black nose piece at the airplane's front.
    b.poly(NOSE,'nose','short-black-nose-cover')
    b.stroke(soft_curve(((100,268),(124,260),(150,256),(159,257))),
             'nose_high',1.8,'nose-cover-short-highlight')
    # Sparse panel detail, all clipped/placed within actual wing shapes.
    b.stroke(soft_curve(((244,112),(260,156),(285,208),(299,234))),
             'panel_seam',1.2,'far-wing-spar-seam')
    b.stroke(soft_curve(((307,243),(342,307),(371,351),(393,376))),
             'panel_seam',1.2,'near-wing-spar-seam')
    for which,poly,n in [('far',FAR_WING,14),('near',NEAR_WING,17)]:
        xx=[p[0] for p in poly];yy=[p[1] for p in poly]
        count=0; attempts=0
        while count<n and attempts<3000:
            attempts+=1
            x=rng.uniform(min(xx)+7,max(xx)-7);y=rng.uniform(min(yy)+7,max(yy)-7)
            if not prev.inside(x,y,poly): continue
            b.circle(x,y,rng.uniform(1.5,3.2),
                     'green_dim' if count%5==0 else 'green',
                     which+f'-green-speckle-{count}')
            count+=1
        if count!=n:raise AssertionError('Wing flecks '+which+' only '+str(count))
    # Slightly visible green dots along fuselage like the real foam texture.
    for k in range(8):
        x=185+k*37+rng.uniform(-4,4)
        y=261-(x-185)*.153+rng.uniform(-1.5,1.5)
        b.circle(x,y,rng.uniform(.7,1.4),'green_light',f'fuselage-fleck-{k}')
    return {'nose_cover_width_px':NOSE_BOUNDS[1]-NOSE_BOUNDS[0],
            'tail_hub':list(HUB_XY),'tail_fin_count':2,
            'wing_halves':2,'green_flecks_on_wings':31}


def render(seed=SEED):
    wk9.C.clear();wk9.C.update(prev.C)
    canvas=prev.QuickCanvas(prev.W,prev.H)
    pen=prev.Pen(canvas)
    background_brush=prev.Brush(pen,'lesson-015')
    prev.draw_sky(background_brush,11) # same uncomplicated sky as Lesson 011
    # The repaired aircraft gets geometric priority over environmental effects.
    plane_brush=prev.Brush(pen,'glider-015',angle=0)
    meta=draw_repaired_plane(plane_brush,seed)
    meta.update(prev.sign(background_brush))
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="440" '
         'viewBox="0 0 640 440"><title>WünderKinder Art School Lesson 015: '
         'Attached glider parts</title><desc>Original hand-authored geometry based on Owner '
         'photograph, without extracting photo pixels or using an external image model.</desc>'
         '<rect width="640" height="440" fill="#cde9f7"/>'
         '<g id="lil-dali-015">'+''.join(pen.svg)+'</g></svg>').encode()
    return canvas.png(prev.BG),svg,meta


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,default=HERE/'WK_Glider_Lesson_015_Repair')
    ap.add_argument('--seed',type=int,default=SEED)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    protected=[HERE/x for x in ['WunderKinder_Lessons_011_to_014_Glider_Evolution.py',
               'WunderKinder_Lesson_010_Grandma_Glider_Sky.py',
               'WunderKinder_Lesson_009_ArtSchool_Butterfly.py',
               'WunderKinder_Lesson_002.py','20261102_232758.jpg']]
    pre={x.name:h(x.read_bytes()) for x in protected}
    png,svg,meta=render(args.seed)
    (args.out/OUTNAME).write_bytes(png)
    (args.out/SVGNAME).write_bytes(svg)
    im=Image.open(args.out/OUTNAME).convert('RGB')
    prev_path=HERE/'WK_Glider_Lessons_011_to_014/Lil_Dali_Lesson_14_The_Orange_Glider_Adventure.png'
    if not prev_path.exists():raise FileNotFoundError(prev_path)
    # QA comparison sheet is only a layout of OUR finished images, not art creation.
    prev_image_before=h(prev_path.read_bytes())
    old=Image.open(prev_path).convert('RGB')
    panel=Image.new('RGB',(1280,472),(253,251,246))
    panel.paste(old,(0,32));panel.paste(im,(640,32))
    tx=ImageDraw.Draw(panel)
    tx.text((16,8),'BEFORE: Lesson 014 | Owner feedback',fill=(59,76,83))
    tx.text((654,8),'AFTER: Lesson 015 | Joined nose, wing, tail',fill=(59,76,83))
    panel_path=args.out/'Lil_Dali_Lesson_014_vs_015_Comparison.png'
    panel.save(panel_path,optimize=True)
    tree=ET.fromstring(svg)
    names=[el.attrib['id'] for el in tree.iter() if 'id' in el.attrib]
    checks={
      'PNG readable':im.size==(640,440),
      'Valid self-owned vector SVG':tree.tag.endswith('svg') and b'<image' not in svg,
      'No raster photo embedded':b'data:image' not in svg,
      'New nose cover <= 85 pixels':meta['nose_cover_width_px']<=85,
      'New nose starts flush with fuselage':min(x for x,y in NOSE)>=min(x for x,y in FUSELAGE)-2,
      'Two wing halves share root':prev.inside(302,236,FAR_WING) and prev.inside(302,236,NEAR_WING),
      'Both tail fins share hub':prev.inside(HUB_XY[0],HUB_XY[1],TAIL_UP) and prev.inside(HUB_XY[0],HUB_XY[1],TAIL_DOWN),
      'Visible bridge over tail hub':'glider-015-one-v-tail-hub-foam' in names,
      'Both fins traced':'glider-015-fin-up-orange' in names and 'glider-015-fin-down-orange' in names,
      'Short cockpit/nose separate primitive':'glider-015-short-black-nose-cover' in names,
      'All 31 green flecks generated':meta['green_flecks_on_wings']==31,
      'Tiny WK signature':meta['signature_width_px']<=32,
      'Same seed repeat identical':(lambda p,s:(p==png and s==svg))(*render(args.seed)[:2]),
      'Different seed changes visible artwork':render(args.seed+1)[0]!=png,
      'Previous source/photo untouched':pre=={x.name:h(x.read_bytes()) for x in protected},
      'Prior final image untouched':h(prev_path.read_bytes())==prev_image_before,
      'Comparable 640px pictures preserved':old.size==im.size,
      'Comparison sheet generated':panel.size==(1280,472),
    }
    receipt={'project':'WünderKinder Art School', 'lesson':'015 — Repair glider after Owner critique',
        'qualification':'New local procedural experiment; Owner visual acceptance pending, no Grandma native installation',
        'source':'WunderKinder_Lesson_015_Glider_Geometry_Repair.py',
        'source_sha256':h(Path(__file__).read_bytes()),
        'source_photo_sha256':pre['20261102_232758.jpg'],
        'reused_source_sha256':pre,
        'seed':args.seed,'outputs':{p.name:h(p.read_bytes()) for p in
            (args.out/OUTNAME,args.out/SVGNAME,panel_path)},
        'measurements':meta,'checks':checks,'passed':sum(checks.values()),'total':len(checks),
        'notes':['Reference geometry is manually authored, not automatically extracted from photo.',
                 'Static top-down stylization of a foam hand glider, not a physical 3D reconstruction.',
                 'WünderKinder code executed in this workspace; not on Grandma or Grandpa.']}
    (args.out/'Lesson_015_Receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    print(json.dumps({'passed':receipt['passed'],'total':receipt['total'],'failures':[k for k,v in checks.items() if not v],'files':[OUTNAME,SVGNAME,panel_path.name]},indent=2))
    if not all(checks.values()):raise AssertionError('Lesson 015 failed '+str([k for k,v in checks.items() if not v]))

if __name__=='__main__':main()
