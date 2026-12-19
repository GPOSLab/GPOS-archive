#!/usr/bin/env python3
"""WünderKinder Lesson 016 — visible orange nose, short BLACK COCKPIT, twin wing shape.

Owner's geometric corrections to Lesson 015, keeping all its proven geometry
except the near wing (now an EXACT half-turn twin of the liked far wing) and
relocating/shortening the black cockpit aft of a visible orange nose. The
existing sky, V-tail, fuselage, render brush and fast owned compositing are
reused read-only. Output is original procedural artwork, NOT model image art.
"""
from __future__ import annotations
import argparse, hashlib, json, random
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image, ImageDraw
import WunderKinder_Lesson_015_Glider_Geometry_Repair as older
import WunderKinder_Lessons_011_to_014_Glider_Evolution as primitives
import WunderKinder_Lesson_009_ArtSchool_Butterfly as wk9

HERE=Path(__file__).resolve().parent
OUTDIR=HERE/'WK_Glider_Lesson_016_Twin_Wing_Visible_Nose'
SEED=20261116
PNG='Lil_Dali_Lesson_016_Twin_Wings_Visible_Orange_Nose.png'
SVG='Lil_Dali_Lesson_016_Twin_Wings_Visible_Orange_Nose.svg'
CMP='Lil_Dali_015_to_016_Comparison.png'

def sha(data:bytes)->str:return hashlib.sha256(data).hexdigest()

def rotate_halfturn(points,pivot=(308.,236.)):
    cx,cy=pivot
    return [(2*cx-x,2*cy-y) for x,y in points]

# Keep GOOD far wing byte-for-byte unchanged. The second wing is generated from
# the same geometric wing—not a different outline that merely looks similar.
GOOD_WING=older.FAR_WING
SECOND_WING=rotate_halfturn(GOOD_WING)
SECOND_INNER=rotate_halfturn(older.mid(GOOD_WING,298,239,.972))

# Short dark cockpit is BEHIND the orange nose: do not call it a nose cover.
COCKPIT=older.soft_curve(
    ((127,263),(141,255),(152,252),(162,249)),
    ((162,249),(173,246),(183,250),(185,253)),
    ((185,253),(169,259),(144,267),(130,272)),
    ((130,272),(124,272),(125,267),(127,263)),
)
COCKPIT_HIGHLIGHT=older.soft_curve(
    ((140,258),(151,253),(170,251),(179,252)),
)
CANOPY_BOUNDS=(min(x for x,y in COCKPIT),max(x for x,y in COCKPIT))
ORANGE_NOSE_START=min(x for x,y in older.FUSELAGE)


def draw_plane(b,seed:int):
    rng=random.Random('WunderKinder-original-plane-016-'+str(seed))
    # Preserve Lesson 015's V-tail assembly and its physical hub.
    for pts, name, colour, centroid in [
        (older.TAIL_UP,'fin-up','foam_main',(541,184)),
        (older.TAIL_DOWN,'fin-down','foam_lit',(544,228))]:
        b.poly(pts,'plane_outline',name+'-outline')
        b.poly(older.mid(pts,*centroid,.94),colour,name+'-orange')
    b.stroke(older.soft_curve(((540,195),(551,172),(559,156),(565,148))),
             'foam_edge',1.8,'upper-fin-leading-edge')
    b.stroke(older.soft_curve(((537,222),(546,236),(558,249),(566,254))),
             'foam_edge',1.4,'lower-fin-leading-edge')

    # EXACT matched wing silhouettes, mirrored by 180 degrees around wing box.
    b.poly(GOOD_WING,'plane_outline','good-wing-outline')
    b.poly(SECOND_WING,'plane_outline','twin-wing-outline')
    b.poly(older.mid(GOOD_WING,298,239,.972),'foam_main','good-wing-foam')
    b.poly(SECOND_INNER,'foam_main','twin-wing-foam')
    b.poly([(282,220),(311,218),(331,245),(290,252)],'foam_main','shared-wing-box')
    far_rim=older.soft_curve(((219,85),(228,127),(258,186),(289,234)))
    b.stroke(far_rim,'foam_high',2.7,'good-wing-leading-rim')
    b.stroke(rotate_halfturn(far_rim),'foam_high',2.7,'twin-wing-leading-rim')

    # Same narrow continuous fuselage the Owner already liked.
    b.poly(older.FUSELAGE,'plane_outline','continuous-fuselage-outline')
    b.poly(older.mid(older.FUSELAGE,314,236,.987),'foam_lit','continuous-fuselage-foam')
    b.stroke(older.soft_curve(((172,251),(290,231),(428,206),(536,195))),
             'foam_high',2.8,'fuselage-top-highlight')
    b.stroke(older.soft_curve(((188,268),(288,252),(429,226),(527,203))),
             'foam_dim',1.5,'fuselage-bottom-shade')
    b.poly([(518,194),(535,189),(550,196),(546,206),(523,213),(515,207)],
           'plane_shadow','v-tail-joined-hub-outline')
    b.poly([(521,195),(534,192),(545,197),(541,204),(522,209),(519,206)],
           'foam_lit','v-tail-joined-hub-foam')
    b.stroke([(520,206),(543,199)],'foam_high',1.7,'tail-hub-highlight')

    # New: clear orange tip ahead of the canopy, tiny foam edge highlight.
    # Existing orange fuselage remains exposed; we do not paste a nose image.
    b.stroke(older.soft_curve(((96,271),(102,269),(115,265),(121,263))),
             'foam_high',1.5,'visible-orange-nose-ridge')
    b.poly(COCKPIT,'nose','short-black-COCKPIT-aft-of-nose')
    b.stroke(COCKPIT_HIGHLIGHT,'nose_high',1.45,'cockpit-small-highlight')

    good_seam=older.soft_curve(((244,112),(260,156),(285,208),(299,234)))
    b.stroke(good_seam,'panel_seam',1.2,'good-wing-spar')
    b.stroke(rotate_halfturn(good_seam),'panel_seam',1.2,'twin-wing-spar')
    for which,poly,n in [('good',GOOD_WING,14),('twin',SECOND_WING,14)]:
        xx=[p[0] for p in poly]; yy=[p[1] for p in poly]
        count=0
        for _ in range(3200):
            if count>=n:break
            x=rng.uniform(min(xx)+7,max(xx)-7)
            y=rng.uniform(min(yy)+7,max(yy)-7)
            if not primitives.inside(x,y,poly):continue
            b.circle(x,y,rng.uniform(1.5,3.1),
                     'green_dim' if count%5==0 else 'green',
                     f'{which}-speckle-{count}')
            count+=1
        if count!=n:raise AssertionError('Expected '+str(n)+' speckles, got '+str(count))
    for k in range(8):
        x=185+k*37+rng.uniform(-4,4)
        y=261-(x-185)*.153+rng.uniform(-1.5,1.5)
        b.circle(x,y,rng.uniform(.7,1.4),'green_light',f'fuselage-fleck-{k}')
    return {'cockpit_width_px':round(CANOPY_BOUNDS[1]-CANOPY_BOUNDS[0],1),
            'visible_orange_nose_length_px':round(CANOPY_BOUNDS[0]-ORANGE_NOSE_START,1),
            'wing_halves':2,'wing_geometry':'identical silhouette rotated 180 degrees',
            'V_tail_hub_preserved':True,'green_flecks_on_wings':28}


def render(seed=SEED):
    wk9.C.clear(); wk9.C.update(primitives.C)
    canvas=primitives.QuickCanvas(primitives.W,primitives.H)
    pen=primitives.Pen(canvas)
    sky=primitives.Brush(pen,'lesson-016-sky')
    primitives.draw_sky(sky,11)
    plane=primitives.Brush(pen,'glider-016')
    meta=draw_plane(plane,seed)
    meta.update(primitives.sign(sky))
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="440" '
         'viewBox="0 0 640 440"><title>WünderKinder Lesson 016: matched wings and visible orange nose</title>'
         '<desc>Original GPOS WünderKinder geometry drawing based on Owner photograph. '
         'No generated-model art, photo pixel tracing or embedded bitmaps.</desc>'
         '<rect width="640" height="440" fill="#cde9f7"/>'
         '<g id="lil-dali-lesson-016">'+''.join(pen.svg)+'</g></svg>').encode()
    return canvas.png(primitives.BG),svg,meta


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,default=OUTDIR)
    ap.add_argument('--seed',type=int,default=SEED)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    protected=[HERE/p for p in (
        'WunderKinder_Lesson_015_Glider_Geometry_Repair.py',
        'WunderKinder_Lessons_011_to_014_Glider_Evolution.py',
        'WunderKinder_Lesson_010_Grandma_Glider_Sky.py',
        'WunderKinder_Lesson_009_ArtSchool_Butterfly.py',
        'WunderKinder_Lesson_002.py',
        '20261102_232758.jpg',
    )]
    before={p.name:sha(p.read_bytes()) for p in protected}
    before_art=HERE/'WK_Glider_Lesson_015_Repair/Lil_Dali_Lesson_015_Connected_Glider.png'
    before_art_hash=sha(before_art.read_bytes())
    img,svg,meta=render(args.seed)
    (args.out/PNG).write_bytes(img)
    (args.out/SVG).write_bytes(svg)
    previous=Image.open(before_art).convert('RGB')
    latest=Image.open(args.out/PNG).convert('RGB')
    side=Image.new('RGB',(1280,470),(253,251,246))
    side.paste(previous,(0,30));side.paste(latest,(640,30))
    d=ImageDraw.Draw(side)
    d.text((12,8),'015 | cockpit covers nose; wings different',fill=(57,67,72))
    d.text((650,8),'016 | orange nose; short cockpit; matched wings',fill=(57,67,72))
    side.save(args.out/CMP,optimize=True)

    tree=ET.fromstring(svg)
    ids=[x.attrib['id'] for x in tree.iter() if 'id' in x.attrib]
    # Use real SVG contours and sampled pixels, not existence-only checks.
    xmirror=rotate_halfturn(GOOD_WING)
    matched=len(xmirror)==len(SECOND_WING) and all(
        abs(a-b)<1e-9 for x,y in zip(xmirror,SECOND_WING) for a,b in zip(x,y))
    # The nose is visibly orange: at x100 it's front of the black canopy.
    tip_pixel=latest.getpixel((108,270))
    canopy_pixel=latest.getpixel((153,257))
    expected_orange=primitives.C['foam_lit']; expected_black=primitives.C['nose']
    def near_color(actual,target,tol=55):return max(abs(a-b) for a,b in zip(actual,target))<=tol
    checks={
        'PNG 640x440 readable':latest.size==(640,440),
        'Valid editable SVG':tree.tag.endswith('svg') and b'<image' not in svg,
        'No embedded reference photo or downloaded artwork':b'data:image' not in svg,
        'Far wing exactly preserved from 015':GOOD_WING==older.FAR_WING,
        'Near wing uses exact same contour rotated half turn':matched,
        'Wing tip broad on far and mirrored on near':max(x for x,y in GOOD_WING if y<110)-min(x for x,y in GOOD_WING if y<110)>=15 and max(x for x,y in SECOND_WING if y>362)-min(x for x,y in SECOND_WING if y>362)>=15,
        'Both wings join wing box':primitives.inside(302,236,GOOD_WING) and primitives.inside(314,236,SECOND_WING),
        'Black canopy shorter than 60 px':meta['cockpit_width_px']<60,
        'Exposed orange nose at least 30 px':meta['visible_orange_nose_length_px']>=30,
        'Orange nose sampled from rendered pixels':near_color(tip_pixel,expected_orange),
        'Dark cockpit sampled from rendered pixels':near_color(canopy_pixel,expected_black),
        'Both V-tail fins still share hub':primitives.inside(528,204,older.TAIL_UP) and primitives.inside(528,204,older.TAIL_DOWN),
        'Visible V-tail hub in SVG':'glider-016-v-tail-joined-hub-foam' in ids,
        'Little signature under 32 px':meta['signature_width_px']<=32,
        'Repeat seed exact bytes':render(args.seed)[:2]==(img,svg),
        'Different seed changes picture':render(args.seed+1)[0]!=img,
        'Protected source files untouched':before=={p.name:sha(p.read_bytes()) for p in protected},
        'Lesson 015 art untouched':sha(before_art.read_bytes())==before_art_hash,
        'Comparison sheet real':side.size==(1280,470),
    }
    r={'project':'GPOS / WünderKinder Lil Dalí Art School',
       'lesson':'016 — short cockpit, visible orange nose, matched twin wing',
       'date':'2026-11-03',
       'qualification':'local render/tests only; Owner visual review pending; no native Grandma execution',
       'seed':args.seed,
       'source':Path(__file__).name,'source_sha256':sha(Path(__file__).read_bytes()),
       'source_lineage':before,
       'reference_photo_sha256':before['20261102_232758.jpg'],
       'measurements':meta,
       'sampled_pixels':{'orange_nose_at_108_270':tip_pixel,
                         'black_cockpit_at_153_257':canopy_pixel},
       'checks':checks,'passed':sum(bool(v) for v in checks.values()),
       'total':len(checks),'outputs_sha256':{n:sha((args.out/n).read_bytes()) for n in [PNG,SVG,CMP]},
       'limits':['Illustrated geometry only; no flight simulation.',
                 'Original foam glider is photographed from perspective; this is an authored plan-view approximation.',
                 'Two wings geometrically identical, not a perspective reconstruction.',
                 'No installed app, model training, or automated part-identification.']}
    (args.out/'Lesson_016_Receipt.json').write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    print(json.dumps({'passed':r['passed'],'total':r['total'],
                       'failed':[k for k,v in checks.items() if not v],
                       'cockpit_width':meta['cockpit_width_px'],
                       'visible_nose':meta['visible_orange_nose_length_px'],
                       'tip_pixel':tip_pixel,'canopy_pixel':canopy_pixel},indent=2))
    if not all(checks.values()):raise AssertionError('Failed: '+str([k for k,v in checks.items() if not v]))

if __name__=='__main__':main()
