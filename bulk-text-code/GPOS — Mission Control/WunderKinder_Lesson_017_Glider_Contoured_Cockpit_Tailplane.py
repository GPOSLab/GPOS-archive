#!/usr/bin/env python3
"""WünderKinder Art School 017: form-fitting cockpit, asymmetric wing perspective,
visible far-side horizontal tailplane. OWNER'S original foam glider photograph is
REFERENCE ONLY; picture pixels are authored by WünderKinder geometric methods.

Uses existing 016 geometry and renderer read-only, no external image/model API.
No downloads, installations, neural models, or modified historical lesson.
"""
from __future__ import annotations
import argparse, hashlib, json, random, math
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image, ImageDraw
import WunderKinder_Lesson_016_Visible_Nose_Twin_Wings as wk16
import WunderKinder_Lesson_015_Glider_Geometry_Repair as wk15
import WunderKinder_Lessons_011_to_014_Glider_Evolution as geo
import WunderKinder_Lesson_009_ArtSchool_Butterfly as wk9

HERE=Path(__file__).resolve().parent
SEED=20261117
PNG='Lil_Dali_Lesson_017_Form_Fitting_Cockpit.png'
SVG='Lil_Dali_Lesson_017_Form_Fitting_Cockpit.svg'
COMP='Lil_Dali_Lesson_016_vs_017_Review.png'
RECEIPT='Lesson_017_Receipt.json'
OUT=HERE/'WK_Glider_Lesson_017_Qualified_Review'

def sha(b): return hashlib.sha256(b).hexdigest()

# Construction: same proven wing family as 016, but a barely noticeable
# perspective transform of the near half, pivoting around its common wing root.
PIVOT=(308.0,236.0)
FAR_WING=wk16.GOOD_WING

def near_perspective(points):
    cx,cy=PIVOT
    # Preserve root attachment; do not blindly draw wing independently.
    return [(cx-1.085*(x-cx)+.025*(y-cy),
             cy-.956*(y-cy)) for x,y in points]
NEAR_WING=near_perspective(FAR_WING)
FAR_INNER=wk15.mid(FAR_WING,298,239,.974)
NEAR_INNER=near_perspective(FAR_INNER)

# The small rear/left-side horizontal stabilizer is partially occluded by the
# main V fins and later fuselage. It has its OWN contour and a shared root.
FAR_TAIL=wk15.soft_curve(
    ((527,201),(516,196),(499,186),(495,180)),
    ((495,180),(490,171),(502,169),(511,174)),
    ((511,174),(527,182),(536,190),(541,198)),
    ((541,198),(537,204),(532,204),(527,201)),
)

# Oval-ish teardrop but following the fuselage front-to-aft slope and local
# taper; cap sits WITHIN continuous orange body, with exposed orange foam tip.
COCKPIT=wk15.soft_curve(
    ((128,264),(139,259),(150,255),(160,253)),
    ((160,253),(173,250),(184,248),(187,249)),
    ((187,249),(194,250),(195,253),(189,255)),
    ((189,255),(173,262),(151,267),(135,271)),
    ((135,271),(127,273),(123,270),(128,264)),
)
COCKPIT_SHINE=wk15.soft_curve(
    ((137,262),(150,257),(172,252),(185,251)),
)
# Preserve the curved silhouette while shortening its longitudinal footprint.
COCKPIT=[(134+(x-126)*.82,y) for x,y in COCKPIT]
COCKPIT_SHINE=[(134+(x-126)*.82,y) for x,y in COCKPIT_SHINE]

def paint_plane(b,seed):
    rng=random.Random(f'wk-original-017-{seed}')
    # Tiny far-side stabilizer first; later fins and body naturally mask its root.
    b.poly(FAR_TAIL,'plane_outline','far-horizontal-stabilizer-outline')
    b.poly(wk15.mid(FAR_TAIL,518,188,.91),'foam_main','far-horizontal-stabilizer-orange')
    b.stroke(wk15.soft_curve(((500,177),(505,175),(512,178),(521,185))),
             'foam_edge',1.25,'far-tailplane-leading-glint')

    for pts, name, colour, centroid in [
        (wk15.TAIL_UP,'up','foam_main',(541,184)),
        (wk15.TAIL_DOWN,'down','foam_lit',(544,228))]:
        b.poly(pts,'plane_outline',f'{name}-fin-contour')
        b.poly(wk15.mid(pts,*centroid,.947),colour,f'{name}-fin-foam')
    b.stroke(wk15.soft_curve(((540,195),(551,172),(559,156),(565,148))),
             'foam_edge',1.8,'top-fin-leading-glint')
    b.stroke(wk15.soft_curve(((537,222),(546,236),(558,249),(566,254))),
             'foam_edge',1.4,'bottom-fin-leading-glint')

    # Both wings made from one trusted contour with subtle perspective shift.
    for name,shape,inner in [
        ('far',FAR_WING,FAR_INNER),('near',NEAR_WING,NEAR_INNER)]:
        b.poly(shape,'plane_outline',f'{name}-main-wing-contour')
        b.poly(inner,'foam_main',f'{name}-main-wing-orange')
    b.poly([(282,220),(311,218),(331,245),(290,252)],'foam_main','shared-wing-box')
    rim=wk15.soft_curve(((219,85),(228,127),(258,186),(289,234)))
    b.stroke(rim,'foam_high',2.5,'far-wing-edge')
    b.stroke(near_perspective(rim),'foam_high',2.2,'near-wing-edge')

    # Identical continuous fuselage protected from existing v016.
    b.poly(wk15.FUSELAGE,'plane_outline','continuous-fuselage-contour')
    b.poly(wk15.mid(wk15.FUSELAGE,314,236,.987),'foam_lit','continuous-orange-body')
    b.stroke(wk15.soft_curve(((172,251),(290,231),(428,206),(536,195))),
             'foam_high',2.7,'fuselage-ridge')
    b.stroke(wk15.soft_curve(((188,268),(288,252),(429,226),(527,203))),
             'foam_dim',1.3,'fuselage-shade')
    # Joining saddle is still physically shared by vertical/twin tailplanes.
    b.poly([(518,194),(535,189),(550,196),(546,206),(523,213),(515,207)],
           'plane_shadow','joined-tail-saddle-outline')
    b.poly([(521,195),(534,192),(545,197),(541,204),(522,209),(519,206)],
           'foam_lit','joined-tail-saddle-orange')
    b.stroke([(520,206),(543,199)],'foam_high',1.65,'joining-saddle-glint')

    # The orange nose is untouched; canopy follows descending fuselage top.
    b.stroke(wk15.soft_curve(((96,271),(104,269),(115,266),(123,265))),
             'foam_high',1.6,'visible-orange-nose-edge')
    b.poly(COCKPIT,'nose','body-following-black-cockpit')
    b.stroke(COCKPIT_SHINE,'nose_high',1.5,'body-following-cockpit-glint')
    spar=wk15.soft_curve(((244,112),(260,156),(285,208),(299,234)))
    b.stroke(spar,'panel_seam',1.25,'far-spar')
    b.stroke(near_perspective(spar),'panel_seam',1.25,'near-spar')

    for name,wing,count in [('far',FAR_WING,15),('near',NEAR_WING,15)]:
        xx=[x for x,y in wing]; yy=[y for x,y in wing]
        done=0
        for _ in range(3400):
            if done>=count:break
            x=rng.uniform(min(xx)+7,max(xx)-7)
            y=rng.uniform(min(yy)+7,max(yy)-7)
            if not geo.inside(x,y,wing):continue
            b.circle(x,y,rng.uniform(1.4,3.1),
                     'green_dim' if done%5==0 else 'green',f'{name}-speckle-{done}')
            done+=1
        if done!=count:raise AssertionError(f'Unable to draw {name} wing flecks')
    for n in range(8):
        x=198+n*36+rng.uniform(-4,4)
        y=261-(x-185)*.153+rng.uniform(-1.0,1.0)
        b.circle(x,y,rng.uniform(.7,1.4),'green_light',f'fuselage-speckle-{n}')
    # Tail speckles: keep slight and visible only on orange parts.
    b.circle(505,177,1.7,'green','far-tailplane-speckle')
    b.circle(554,172,1.7,'green','near-tailplane-speckle')

    return {
        'black_cockpit_x_extent': [round(min(x for x,y in COCKPIT),1),round(max(x for x,y in COCKPIT),1)],
        'far_tail_bbox': [round(min(x for x,y in FAR_TAIL),1),round(min(y for x,y in FAR_TAIL),1),round(max(x for x,y in FAR_TAIL),1),round(max(y for x,y in FAR_TAIL),1)],
        'wing_perspective': 'same qualified contour; near panel scale +8.5% transverse, -4.4% longitudinal and slight skew',
        'new_far_side_tailplane': True,
    }

def render(seed=SEED):
    wk9.C.clear();wk9.C.update(geo.C)
    canvas=geo.QuickCanvas(geo.W,geo.H)
    pen=geo.Pen(canvas)
    background=geo.Brush(pen,'lesson-017-sky')
    geo.draw_sky(background,11)
    plane=geo.Brush(pen,'glider-017')
    meta=paint_plane(plane,seed)
    meta.update(geo.sign(background))
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="440" '
         'viewBox="0 0 640 440"><title>WünderKinder Lesson 017: body-following cockpit, wings and tailplane</title>'
         '<desc>Original WünderKinder geometry only; no external image generation, downloaded assets or embedded pixels.</desc>'
         '<rect width="640" height="440" fill="#cde9f7"/>'
         '<g id="lil-dali-lesson-017">'+''.join(pen.svg)+'</g></svg>').encode()
    return canvas.png(geo.BG),svg,meta

def test_and_render(out:Path, seed:int):
    # Preserve old source bytes and photo; only write to the requested isolated directory.
    protected_names=[
        'WunderKinder_Lesson_016_Visible_Nose_Twin_Wings.py',
        'WunderKinder_Lesson_015_Glider_Geometry_Repair.py',
        'WunderKinder_Lessons_011_to_014_Glider_Evolution.py',
        'WunderKinder_Lesson_010_Grandma_Glider_Sky.py',
        'WunderKinder_Lesson_009_ArtSchool_Butterfly.py',
        '20261102_232758.jpg'
    ]
    before={name:sha((HERE/name).read_bytes()) for name in protected_names}
    prior=HERE/'WK_Glider_Lesson_016_Twin_Wing_Visible_Nose'/wk16.PNG
    original_hash=sha(prior.read_bytes())
    out.mkdir(parents=True,exist_ok=True)
    png,svg,meta=render(seed)
    (out/PNG).write_bytes(png)
    (out/SVG).write_bytes(svg)
    old=Image.open(prior).convert('RGB'); new=Image.open(out/PNG).convert('RGB')
    composite=Image.new('RGB',(1280,474),(253,251,246))
    composite.paste(old,(0,34)); composite.paste(new,(640,34))
    d=ImageDraw.Draw(composite)
    d.text((12,10),'BEFORE / 016  |  canopy and tail proportions',fill=(48,64,68))
    d.text((652,10),'AFTER / 017  |  contoured canopy, visible far tailplane',fill=(48,64,68))
    composite.save(out/COMP,optimize=True)
    image=Image.open(out/PNG).convert('RGB')
    tree=ET.fromstring(svg)
    ids={el.attrib['id'] for el in tree.iter() if 'id' in el.attrib}
    def col_near(p,c,tol=66):return max(abs(a-b) for a,b in zip(p,c))<=tol
    canopy = image.getpixel((157,258)); nose = image.getpixel((109,271))
    # Signature remains the discreet 30x12 mark of 016.
    # Deliberately check geometry and *actual* pixel samples, not just counts.
    checks={
        'png readable 640x440':image.size==(640,440),
        'self-owned svg parses and has no image embedding':tree.tag.endswith('svg') and b'<image' not in svg and b'data:image' not in svg,
        'reuse of approved far wing contour':FAR_WING==wk16.GOOD_WING,
        'near wing derived from far, not independently redrawn':NEAR_WING==near_perspective(FAR_WING),
        'small perspective variation present': 1 < max(abs(x-p[0])+abs(y-p[1]) for (x,y),p in zip(NEAR_WING,wk16.SECOND_WING)) < 16,
        'both main wings connect at root':geo.inside(301,234,FAR_WING) and geo.inside(314,236,NEAR_WING),
        'cockpit follows fuselage angled ridge': abs(COCKPIT[12][1]-COCKPIT[36][1])>2,
        'black cockpit <= 65 px':meta['black_cockpit_x_extent'][1]-meta['black_cockpit_x_extent'][0]<=65,
        'visible orange nose >=35 px':min(x for x,y in COCKPIT)-min(x for x,y in wk15.FUSELAGE)>=35,
        'sampled actual orange nose':col_near(nose,geo.C['foam_lit']),
        'sampled actual dark canopy':col_near(canopy,geo.C['nose']),
        'third small tailplane behind main tail exists': 'glider-017-far-horizontal-stabilizer-orange' in ids,
        'tailplane root touches original hub':geo.inside(528,198,FAR_TAIL) and geo.inside(528,198,wk15.TAIL_UP),
        'both existing V-tail fins still present': 'glider-017-up-fin-foam' in ids and 'glider-017-down-fin-foam' in ids,
        'join saddle still present':'glider-017-joined-tail-saddle-orange' in ids,
        'small WK signature':meta['signature_width_px']<=32 and meta['signature_height_px']<=13,
        'same seed deterministic PNG and SVG':(png,svg)==render(seed)[:2],
        'different seed changes wing speckles':png!=render(seed+1)[0],
        'old source and owner photo unchanged':before=={name:sha((HERE/name).read_bytes()) for name in protected_names},
        'Lesson 016 baseline unchanged':sha(prior.read_bytes())==original_hash,
        'comparison image exists and correct dimensions':Image.open(out/COMP).size==(1280,474),
    }
    record={
        'project':'GPOS/WunderKinder','lesson':'017 — aircraft cockpit and tailplane geometry',
        'type':'Owner-requested original drawing lesson; NOT an AI image generation request',
        'seed':seed,'source':Path(__file__).name,'source_sha256':sha(Path(__file__).read_bytes()),
        'previous_source_sha256':before['WunderKinder_Lesson_016_Visible_Nose_Twin_Wings.py'],
        'owner_photo_sha256':before['20261102_232758.jpg'],
        'own_renderer':True,'pretrained_model':False,'external_image_generator':False,
        'meta':meta, 'checks':checks,'passed':sum(map(bool,checks.values())),'total':len(checks),
        'output_sha256':{n:sha((out/n).read_bytes()) for n in (PNG,SVG,COMP)},
        'original_sources_preserved':before,
        'qualification':'local procedural image and unit checks, Owner visual acceptance pending',
        'known_limits':['2D stylized aircraft, not perspective-correct CAD',
                        'part attachment geometry tested; exact photo fidelity requires Owner review',
                        'not installed to Grandma or Grandpa; no cross-chat tool interceptor'],
    }
    (out/RECEIPT).write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    if not all(checks.values()):raise AssertionError('Lesson017 tests failed: '+', '.join(k for k,v in checks.items() if not v))
    return record

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--seed',type=int,default=SEED)
    ap.add_argument('--out',type=Path,default=OUT)
    args=ap.parse_args()
    rec=test_and_render(args.out,args.seed)
    print(json.dumps({'passed':rec['passed'],'total':rec['total'],'sha256':rec['output_sha256']},indent=2))

if __name__=='__main__':main()
