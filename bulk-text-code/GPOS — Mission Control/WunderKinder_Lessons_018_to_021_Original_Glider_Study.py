#!/usr/bin/env python3
"""GPOS WünderKinder/Lil Dalí: four incremental ORIGINAL procedural drawing
lessons, reviewed against the Owner's orange foam glider photograph.
No external image generator, trained image model, photo tracing, or foreign art.
Photo used ONLY in QA comparison sheet; no photo pixels enter artwork.
Reuses original WünderKinder Canvas/Pen/Brush/Cubic geometry modules read-only.
"""
from __future__ import annotations
import argparse, hashlib, json, math, random
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image,ImageDraw,ImageOps
import WunderKinder_Lessons_011_to_014_Glider_Evolution as geo
import WunderKinder_Lesson_015_Glider_Geometry_Repair as wk15
import WunderKinder_Lesson_017_Glider_Contoured_Cockpit_Tailplane as wk17
import WunderKinder_Lesson_009_ArtSchool_Butterfly as wk9

ROOT=Path(__file__).resolve().parent
SEED=20261121
OUT=ROOT/'WK_Glider_Lessons_018_to_021'
NAME={
 18:'WK_Lesson_018_Wing_Silhouette.png',
 19:'WK_Lesson_019_Fuselage_and_Canopy.png',
 20:'WK_Lesson_020_Tail_Assembly.png',
 21:'WK_Lesson_021_Orange_Glider_Study.png'}

def sha(b):return hashlib.sha256(b).hexdigest()
def curve(*args):return wk15.soft_curve(*args)
def interior(points,cx,cy,scale):return wk15.mid(points,cx,cy,scale)

def poly_contains(points,x,y):return geo.inside(x,y,points)

# 018: The Owner's reference shows a chord that broadens toward the wing root,
# rounded tips, and a swept wing. Both halves share one reference construction
# with modest perspective variation, not independently invented silhouettes.
TOP=curve(
 ((270,229),(257,206),(232,143),(218,105)),
 ((218,105),(209,84),(212,74),(224,71)),
 ((224,71),(237,67),(245,73),(253,83)),
 ((253,83),(280,119),(318,187),(352,239)),
 ((352,239),(334,250),(294,246),(270,229)),
)
def opposite(points):
    # Rotate 180 degrees about the real wing box, modest foreshortening.
    return [(308-(x-308)*1.035,239-(y-239)*.99) for x,y in points]
BOTTOM=opposite(TOP)

# 019: A tapered three-dimensional fuselage; 26 px depth near wing box,
# and a dark *canopy* inset into the orange body, not drawn as a black scratch.
BODY=curve(
 ((88,272),(115,262),(201,242),(293,223)),
 ((293,223),(386,204),(476,186),(540,184)),
 ((540,184),(553,184),(552,192),(543,197)),
 ((543,197),(478,212),(385,234),(309,252)),
 ((309,252),(208,272),(124,289),(96,284)),
 ((96,284),(87,282),(84,278),(88,272)),
)
BODY_TOP_GLEAM=curve(((113,269),(202,247),(399,208),(538,188)))
BODY_LOWER_SHADOW=curve(((138,281),(241,269),(392,232),(537,197)))
CANOPY=curve(
 ((123,265),(130,257),(151,251),(175,248)),
 ((175,248),(196,243),(210,243),(215,245)),
 ((215,245),(221,250),(218,255),(205,258)),
 ((205,258),(182,263),(153,271),(134,276)),
 ((134,276),(122,277),(120,272),(123,265)),
)
CANOPY_GLEAM=curve(((135,263),(153,255),(182,248),(205,248)))

# 020: Three visible rear lifting/stabilizing surfaces. The small upper-left
# far-side surface is BROAD and rounded; the two larger V fins share a hub.
TAIL_FAR=curve(
 ((532,198),(518,193),(505,185),(486,179)),
 ((486,179),(482,173),(487,166),(495,166)),
 ((495,166),(511,169),(522,182),(537,193)),
 ((537,193),(541,196),(535,202),(532,198)),
)
TAIL_HIGH=curve(
 ((521,199),(532,178),(552,139),(573,123)),
 ((573,123),(580,119),(580,127),(577,137)),
 ((577,137),(569,173),(557,197),(548,206)),
 ((548,206),(540,210),(525,209),(521,199)),
)
TAIL_LOW=curve(
 ((520,201),(535,208),(558,230),(578,254)),
 ((578,254),(589,265),(578,268),(571,264)),
 ((571,264),(553,259),(534,237),(522,218)),
 ((522,218),(516,211),(515,205),(520,201)),
)
TAIL_SADDLE=curve(
 ((519,188),(529,182),(543,188),(554,195)),
 ((554,195),(551,204),(536,212),(522,211)),
 ((522,211),(514,207),(513,195),(519,188)),
)

def sky(b,lesson):
    # Own deterministic color-band gradient, no image source. Cloud geometry
    # comes from the earlier WünderKinder lesson and remains readable.
    low=geo.C['sky_a']; high=geo.C['sky_f']
    for i in range(34):
        t=(i+.5)/34
        k=f'wk21-skytone-{i}'
        col=tuple(round(lo+(hi-lo)*t) for lo,hi in zip(low,high))
        geo.C[k]=col;wk9.C[k]=col
        y0=round(geo.H*i/34);y1=round(geo.H*(i+1)/34)
        b.poly([(0,y0),(geo.W,y0),(geo.W,y1+1),(0,y1+1)],k,f'sky-band-{i}')
    geo.cloud(b,115,130,.78,'nw')
    geo.cloud(b,474,113,.48,'ne',distant=True)
    geo.cloud(b,547,322,.91,'se')
    geo.cloud(b,84,381,.54,'sw')
    if lesson>=21:
        b.stroke(curve(((43,221),(55,216),(77,216),(88,218))), 'wind',1.5,'wind-small-1')
        b.stroke(curve(((44,232),(69,229),(92,230),(104,235))), 'wind',1.2,'wind-small-2')

def shape(b,points,fill,name,inset=None):
    b.poly(points,'plane_outline',name+'-outline')
    b.poly(interior(points,*inset),fill,name+'-orange')

def paint(b,lesson,seed):
    r=random.Random(f'original-wk-glider-{seed}')
    top=TOP if lesson>=18 else wk17.FAR_WING
    near=BOTTOM if lesson>=18 else wk17.NEAR_WING
    body=BODY if lesson>=19 else wk15.FUSELAGE
    cockpit=CANOPY if lesson>=19 else wk17.COCKPIT
    oldtail=lesson<20

    # Tail BEHIND wing and body so aircraft geometry has a single occlusion order.
    if oldtail:
        shape(b,wk17.FAR_TAIL,'foam_lit','rear-far-fin',(518,189,.94))
        shape(b,wk15.TAIL_UP,'foam_main','rear-high-fin',(542,182,.953))
        shape(b,wk15.TAIL_DOWN,'foam_lit','rear-low-fin',(542,228,.947))
    else:
        shape(b,TAIL_FAR,'foam_lit','rear-far-rounded-plane',(511,184,.953))
        shape(b,TAIL_HIGH,'foam_main','rear-upper-v-fin',(546,174,.967))
        shape(b,TAIL_LOW,'foam_lit','rear-lower-v-fin',(545,235,.965))
        b.stroke(curve(((536,190),(551,159),(565,137),(576,125))),'foam_high',2.5,'upper-tail-edge')
        b.stroke(curve(((534,222),(555,249),(569,260),(579,262))),'foam_edge',2.0,'lower-tail-edge')
        b.stroke(curve(((491,171),(502,172),(515,185),(522,190))),'foam_edge',1.5,'far-horizontal-edge')

    # Wide wing boxes. Both panels overlap the hub and are obscured by the body.
    shape(b,top,'foam_main','left-upper-main-wing',(283,162,.965))
    shape(b,near,'foam_main','right-lower-main-wing',(335,308,.965))
    b.stroke(curve(((224,81),(238,127),(262,192),(284,224))),'foam_high',2.6,'upper-wing-foam-ridge')
    bottom_ridge=opposite(curve(((224,81),(238,127),(262,192),(284,224))))
    b.stroke(bottom_ridge,'foam_edge',2.4,'lower-wing-foam-ridge')
    if lesson>=21:
        # Slight root joints visible as foam geometry, NOT overpainted wings.
        b.stroke(curve(((267,226),(286,231),(314,230),(334,233))),'foam_edge',1.8,'wing-saddle-seam')

    shape(b,body,'foam_lit','tapered-continuous-body',(315,233,.985))
    if lesson>=19:
        b.stroke(BODY_TOP_GLEAM,'foam_high',2.3,'fuselage-foam-highlight')
        b.stroke(BODY_LOWER_SHADOW,'foam_dim',1.3,'fuselage-side-shadow')
        # Slight thickness along the tube at mid-fuselage without black grid lines.
        b.stroke(curve(((205,259),(320,238),(434,216),(528,195))),'foam_ridge',1.25,'fuselage-middle-ridge')
    else:
        b.stroke(curve(((180,251),(313,227),(437,209),(533,195))),'foam_high',2,'old-fuselage-glint')
    if not oldtail:
        shape(b,TAIL_SADDLE,'foam_lit','joined-tail-saddle',(535,198,.94))
        b.stroke(curve(((522,208),(531,206),(541,198),(549,196))),'foam_edge',1.7,'tail-saddle-ridge')

    shape(b,cockpit,'nose','black-body-following-canopy',(
       (162 if lesson>=19 else 161), (258 if lesson>=19 else 261), .989))
    if lesson>=19:
        b.stroke(CANOPY_GLEAM,'nose_high',1.7,'black-canopy-curved-highlight')
    else:
        b.stroke(wk17.COCKPIT_SHINE,'nose_high',1.2,'old-canopy-highlight')

    # Pixel flecks located on the actual two panels and tube, not floating sky.
    for name,wing,n in [('upper',top,23),('lower',near,23)]:
        xs=[p[0] for p in wing]; ys=[p[1] for p in wing]
        count=0
        for try_ in range(6000):
            if count>=n:break
            x=r.uniform(min(xs)+4,max(xs)-4);y=r.uniform(min(ys)+4,max(ys)-4)
            if not poly_contains(wing,x,y):continue
            # Don't paint green through the continuous orange fuselage center.
            if poly_contains(body,x,y):continue
            size=r.uniform(1.3,3.2) if lesson>=21 else r.uniform(1.2,2.4)
            b.circle(x,y,size,'green_dim' if count%7==0 else 'green',f'{name}-foam-dot-{count}')
            count+=1
        if count<n:raise AssertionError('Could not place wing green flecks')
    for i in range(13 if lesson>=21 else 6):
        x=225+i*23+r.uniform(-7,7)
        y=255-(x-220)*.17+r.uniform(-2.0,2.0)
        if poly_contains(body,x,y):
            b.circle(x,y,r.uniform(.7,2.0),'green_light',f'body-fleck-{i}')
    if lesson>=21:
        for i,(x,y) in enumerate([(562,156),(548,178),(553,230),(573,250),(497,178)]):
            b.circle(x,y,1.8,'green',f'tail-fleck-{i}')
    return {'lesson':lesson,'two_wing_halves':True,'far_tail_surface':not oldtail,
            'new_body':lesson>=19,'black_canopy':True,'owner_reference_only':True}

def render(lesson,seed):
    wk9.C.clear();wk9.C.update(geo.C)
    cv=geo.QuickCanvas(geo.W,geo.H)
    pen=geo.Pen(cv)
    bg=geo.Brush(pen,f'background-L{lesson}')
    sky(bg,lesson)
    main=geo.Brush(pen,f'glider-L{lesson}')
    meta=paint(main,lesson,seed)
    meta.update(geo.sign(bg))
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="440" '
         f'viewBox="0 0 640 440"><title>WunderKinder original glider Lesson {lesson}</title>'
         '<desc>Original procedural geometry; no external model, reference-photo pixels or embedded bitmaps.</desc>'
         '<rect width="640" height="440" fill="#cde9f7"/>'
         '<g id="lil-dali-original-glider">'+''.join(pen.svg)+'</g></svg>').encode('utf8')
    return cv.png(geo.BG),svg,meta

def build(out,seed):
    out.mkdir(parents=True,exist_ok=False)
    guarded=[ROOT/p for p in ['20261102_232758.jpg',
        'WunderKinder_Lesson_017_Glider_Contoured_Cockpit_Tailplane.py',
        'WunderKinder_Lesson_016_Visible_Nose_Twin_Wings.py',
        'WunderKinder_Lesson_015_Glider_Geometry_Repair.py',
        'WunderKinder_Lessons_011_to_014_Glider_Evolution.py']]
    intact={p.name:sha(p.read_bytes()) for p in guarded}
    recs=[];art={};meta={}
    for number in (18,19,20,21):
        data,svg,info=render(number,seed)
        art[number]=data;meta[number]=info
        (out/NAME[number]).write_bytes(data)
        (out/NAME[number].replace('.png','.svg')).write_bytes(svg)
        recs.append((number,ET.fromstring(svg)))
    # Compare to real reference only on inspection sheet, NOT in authored art.
    orig=ImageOps.exif_transpose(Image.open(ROOT/'20261102_232758.jpg')).convert('RGB')
    # Camera was stored with EXIF rotation; use displayed orientation and
    # crop only for independent inspection. The original remains unchanged.
    photo=orig.crop((260,1635,2350,3480)); photo.thumbnail((585,458))
    img=Image.open(out/NAME[21]).convert('RGB')
    visual=Image.new('RGB',(1280,530),(254,251,244))
    visual.paste(photo,(int((625-photo.width)/2),int((525-photo.height)/2)+20))
    visual.paste(img,(634,52))
    d=ImageDraw.Draw(visual)
    d.text((22,14),'OWNER PHOTO / SOURCE REFERENCE ONLY',fill=(53,70,81))
    d.text((650,14),'LIL DALI / LESSON 021 / OWN PROCEDURAL ART',fill=(53,70,81))
    visual.save(out/'WK_Owner_Photo_vs_Lesson_021_Inspection.png',optimize=True)
    steps=Image.new('RGB',(1280,950),(252,250,245))
    d=ImageDraw.Draw(steps)
    stages=[(18,0,0,'018 / BROADER WINGS'),(19,640,0,'019 / ROUNDED BODY + CANOPY'),
            (20,0,475,'020 / THREE-PART TAIL'),(21,640,475,'021 / COMBINED FINISH')]
    for no,x,y,label in stages:
        steps.paste(Image.open(out/NAME[no]).convert('RGB'),(x,y+35))
        d.text((x+12,y+10),label,fill=(52,67,75))
    steps.save(out/'WK_018_021_Self_Review_Grid.png',optimize=True)
    # Geometry checks MUST include visible pixel material, not merely SVG IDs.
    final=Image.open(out/NAME[21]).convert('RGB'); art_ids={el.attrib['id'] for _,tree in recs for el in tree.iter() if 'id' in el.attrib}
    sample_nose=final.getpixel((98,277)); sample_canopy=final.getpixel((163,258))
    m=lambda a,b,tol=67: max(abs(x-y) for x,y in zip(a,b))<tol
    tests={
      'four separate authored PNGs':len(art)==4 and all(Image.open(out/NAME[k]).size==(640,440) for k in art),
      'all four editable SVGs without embedded image':len(recs)==4 and all(t.tag.endswith('svg') and not any(el.tag.endswith('image') for el in t.iter()) for _,t in recs),
      'art 018 differs from failed 017':art[18]!= (ROOT/'GPOS_WK_Image_Routing_Incident_2026-11-03/Code_Only_Runner_v02/qualified_lesson017/Lil_Dali_Lesson_017_Form_Fitting_Cockpit.png').read_bytes(),
      '018 to 019 changes pixels':art[18]!=art[19],
      '019 to 020 changes pixels':art[19]!=art[20],
      '020 to 021 changes pixels':art[20]!=art[21],
      'main wing pair shares construction':len(TOP)==len(BOTTOM) and all(abs(BOTTOM[i][0]-(308-(TOP[i][0]-308)*1.035))<1e-8 for i in range(len(TOP))),
      'wing tip top broad':max(x for x,y in TOP if y<110)-min(x for x,y in TOP if y<110)>=23,
      'wing tip lower broad':max(x for x,y in BOTTOM if y>365)-min(x for x,y in BOTTOM if y>365)>=23,
      'body thickness central greater than previous':(max(y for x,y in BODY if 285<=x<=325)-min(y for x,y in BODY if 285<=x<=325)) > 25,
      'cockpit contour length 80-105 px':80<=max(x for x,y in CANOPY)-min(x for x,y in CANOPY)<=105,
      'orange nose visible by pixel sample':m(sample_nose,geo.C['foam_lit']),
      'black cockpit visible by pixel sample':m(sample_canopy,geo.C['nose']),
      'two v fins overlap same hub':poly_contains(TAIL_HIGH,525,204) and poly_contains(TAIL_LOW,525,204),
      'far side tail has broad surface':max(x for x,y in TAIL_FAR)-min(x for x,y in TAIL_FAR)>=43 and max(y for x,y in TAIL_FAR)-min(y for x,y in TAIL_FAR)>=30,
      'actual far plane visible in vector':'glider-L21-rear-far-rounded-plane-orange' in art_ids,
      'small signature under 32 px':meta[21]['signature_width_px']<=32 and meta[21]['signature_height_px']<=13,
      'same-seed final PNG SVG reproducible':render(21,seed)[:2] ==(art[21],(out/NAME[21].replace('.png','.svg')).read_bytes()),
      'changed seed affects image':render(21,seed+1)[0]!=art[21],
      'reference photo preserved':sha((ROOT/'20261102_232758.jpg').read_bytes())==intact['20261102_232758.jpg'],
      'all historical sources preserved':intact=={p.name:sha(p.read_bytes()) for p in guarded},
      'inspection cards made':Image.open(out/'WK_Owner_Photo_vs_Lesson_021_Inspection.png').size==(1280,530) and Image.open(out/'WK_018_021_Self_Review_Grid.png').size==(1280,950),
    }
    ret={'project':'GPOS/WunderKinder','class':'Art School lessons 018-021, manual reference study',
      'seed':seed,'source':Path(__file__).name,'source_sha256':sha(Path(__file__).read_bytes()),
      'own_procedural_code':True,'external_generator_used':False,'photo_embedded_in_artwork':False,
      'source_photo_sha256':intact['20261102_232758.jpg'],
      'protected_hashes':intact,
      'test_count':len(tests),'tests_passed':sum(tests.values()),'checks':tests,
      'image_sha256':{p.name:sha(p.read_bytes()) for p in sorted(out.iterdir()) if p.suffix in ('.png','.svg')},
      'QA':{'artistic_owner_approval':'PENDING','failed_017':'historical rejected classroom reference',
            'visual': 'needs actual human inspection; pixel QA does not prove photo likeness'},
      'limitations':['Purely 2D simplified drawing; not photo-identical CAD or automatic tracing',
          'An isolated local runner needs separate qualification; code alone is not enforcement',
          'Actual Grandma hardware did not execute the renderer']}
    (out/'WK_018_021_Classroom_Receipt.json').write_text(json.dumps(ret,indent=2)+'\n')
    if not all(tests.values()):raise AssertionError('Check failures '+str([k for k,v in tests.items() if not v]))
    return ret

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=OUT);p.add_argument('--seed',type=int,default=SEED)
    a=p.parse_args()
    r=build(a.out,a.seed)
    print(json.dumps({'passed':r['tests_passed'],'total':r['test_count'],'out':str(a.out)}))
if __name__=='__main__':main()
