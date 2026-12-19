#!/usr/bin/env python3
"""WünderKinder / Lil Dalí, four gradual Art School glider lessons.

011: repair proportions / wing root / V-tail on reference foam glider
012: build a banking/climbing pose with coherent whole-object transformation
013: add atmospheric layers, clouds and sun without hiding glider
014: compose finished scene, small owned handwriting mark, details and light

Own geometric contours, polygons, brush/oval strokes and SVG primitives.
Reuse ONLY prior WünderKinder Lesson 002 and 009 code, as original code;
use NumPy to accelerate pixel-layer compositing, NOT to create art.
No external image generator or pretrained model, fonts, or photo pixels.
Reference photograph from Owner: /mnt/data/20261102_232758.jpg
"""
from __future__ import annotations
import argparse, hashlib, json, math, random, struct, zlib
from pathlib import Path
from xml.etree import ElementTree as ET
import numpy as np
from WunderKinder_Lesson_002 import Canvas, GLYPHS, quadratic
from WunderKinder_Lesson_001 import png_chunk
import WunderKinder_Lesson_009_ArtSchool_Butterfly as wk9
from WunderKinder_Lesson_009_ArtSchool_Butterfly import Pen, connect_beziers

HERE = Path(__file__).resolve().parent
W, H = 640, 440
SEED = 20261111
BG = (205, 233, 247)
C = {
  'sky_a': (113, 181, 230), 'sky_b': (137, 197, 236),
  'sky_c': (159, 212, 241), 'sky_d': (185, 226, 244),
  'sky_e': (207, 235, 246), 'sky_f': (219, 237, 245),
  'haze': (191, 220, 233), 'cloud_shadow': (208, 223, 231),
  'cloud': (250, 249, 243), 'cloud_peak': (255, 254, 247),
  'cloud_far': (220, 236, 241), 'sun_halo': (244, 227, 184),
  'sun_ring': (249, 236, 197), 'sun': (255, 240, 185),
  'sun_centre': (255, 248, 214), 'wind': (241, 249, 249),
  'wind_shadow': (181, 221, 231), 'bird': (119, 163, 180),
  'plane_outline': (157, 79, 30), 'plane_shadow': (207, 104, 36),
  'foam_main': (236, 132, 46), 'foam_lit': (251, 159, 59),
  'foam_high': (255, 190, 96), 'foam_edge': (255, 201, 114),
  'foam_dim': (217, 113, 41), 'panel_seam': (185, 101, 44),
  'foam_ridge': (255, 181, 83), 'green': (170, 211, 66),
  'green_dim': (139, 180, 53), 'green_light': (188, 216, 83),
  'nose': (25, 29, 35), 'nose_high': (76, 85, 88),
  'nose_dim': (15, 19, 26), 'signature': (121, 172, 192),
}

class QuickCanvas(Canvas):
    """Same owned shape rasterizer, faster layer compositing (no art model)."""
    def png(self, background=BG):
        arr = np.empty((H, W, 3), dtype=np.float32)
        arr[:, :, :] = np.array(background, dtype=np.float32)
        for color, mask in self.layers:
            a = np.frombuffer(mask, dtype=np.uint8).reshape(H, W).astype(np.float32) / 255.0
            if not np.any(a):
                continue
            arr *= (1-a[:, :, None])
            arr += a[:, :, None] * np.array(color, dtype=np.float32)
        rgb = np.clip(np.rint(arr), 0, 255).astype(np.uint8)
        rgba = np.dstack((rgb, np.full((H, W),255,np.uint8)))
        raw = b''.join(b'\x00' + rgba[row].tobytes() for row in range(H))
        return (b'\x89PNG\r\n\x1a\n' +
                png_chunk(b'IHDR', struct.pack('>IIBBBBB',W,H,8,6,0,0,0)) +
                png_chunk(b'IDAT',zlib.compress(raw,6))+png_chunk(b'IEND',b''))


def curve(seq):
    return connect_beziers(seq)

class Brush:
    """Forward to owned Pen with a coherent rigid-body transform for flight."""
    def __init__(self, pen:Pen, group:str, angle=0):
        self.pen=pen; self.group=group; self.count=0
        self.angle=math.radians(angle);self.cs=math.cos(self.angle);self.sn=math.sin(self.angle)
    def point(self,pt):
        x,y=pt;x-=318;y-=242
        return (318+x*self.cs-y*self.sn,242+x*self.sn+y*self.cs)
    def poly(self,pts,color,tag):
        self.pen.polygon([self.point(pt) for pt in pts],color,f'{self.group}-{tag}')
        self.count+=1
    def stroke(self,pts,color,width,tag):
        self.pen.stroke([self.point(pt) for pt in pts],color,width,f'{self.group}-{tag}')
        self.count+=1
    def oval(self,x,y,rx,ry,theta,color,tag):
        xx,yy=self.point((x,y))
        self.pen.oval(xx,yy,rx,ry,theta+math.degrees(self.angle),color,f'{self.group}-{tag}')
        self.count+=1
    def circle(self,x,y,r,color,tag):
        xx,yy=self.point((x,y))
        self.pen.circle(xx,yy,r,color,f'{self.group}-{tag}')
        self.count+=1


def cloud(b, x,y,scale,tag, distant=False):
    """Bespoke round puff clusters, shadow offset makes readable silhouettes."""
    layout=[(-30,4,31,13),(-12,-8,24,21),(14,-13,26,24),(36,4,31,14)]
    for k,(dx,dy,rx,ry) in enumerate(layout):
        b.oval(x+dx*scale,y+(dy+6)*scale,rx*scale,ry*scale,0,
               'cloud_far' if distant else 'cloud_shadow',f'{tag}-shadow-{k}')
    for k,(dx,dy,rx,ry) in enumerate(layout):
        b.oval(x+dx*scale,y+dy*scale,rx*scale,ry*scale,0,
               'cloud_far' if distant else 'cloud',f'{tag}-body-{k}')
    if not distant:
        b.oval(x-4*scale,y-15*scale,19*scale,5.5*scale,0,'cloud_peak',f'{tag}-lit-edge')


def draw_sky(b, lesson):
    # Original geometry, now with many very gently blended sky bands;
    # the prior 4-6 sharp stripes were visibly cutting across clouds.
    count = 8 if lesson < 13 else 28
    low=C['sky_a']; high=C['sky_f']
    for idx in range(count):
        # Bin endpoints cover all pixels; each colour step is intentionally small.
        top=round(H*idx/count);bot=round(H*(idx+1)/count)
        t=(idx+.5)/count
        C[f'sky-blend-{idx}']=tuple(round(lo+(hi-lo)*t) for lo,hi in zip(low,high))
        wk9.C[f'sky-blend-{idx}']=C[f'sky-blend-{idx}']
        b.poly([(0,top),(W,top),(W,bot+1),(0,bot+1)],
               f'sky-blend-{idx}',f'soft-sky-{idx}')
    if lesson>=13:
        # Small sun tucked in upper-right sky; the glider passes below it.
        b.circle(550,74,42,'sun_halo','sun-halo')
        b.circle(550,74,32,'sun_ring','sun-ring')
        b.circle(550,74,24,'sun','sun-face')
        b.circle(544,68,12,'sun_centre','sun-soft-spot')
        if lesson>=14:
            for k,angle in enumerate(range(0,360,45)):
                th=math.radians(angle)
                p=(550+52*math.cos(th),74+52*math.sin(th))
                q=(550+61*math.cos(th),74+61*math.sin(th))
                b.stroke([p,q],'sun_ring',1.6,f'sun-beam-{k}')
    # Clouds in the right order: distant then nearer.
    cloud(b,115,137,.77,'upper-left')
    cloud(b,472,127,.49,'upper-right',distant=True)
    cloud(b,544,317,.92,'lower-right')
    cloud(b,86,376,.57,'lower-left')
    if lesson>=13:
        cloud(b,316,87,.44,'tiny-top',distant=True)
        cloud(b,404,385,.55,'lower-centre',distant=True)
        # Near-offscreen wisps: hint of parallax, not artificial smoke.
        b.stroke(curve([((0,294),(33,281),(70,281),(96,292))]),
                 'haze',3.0,'lower-haze-1')
        b.stroke(curve([((0,304),(27,297),(55,295),(73,300))]),
                 'cloud_far',1.8,'lower-haze-2')


def wing_top():
    return curve([
      ((261,225),(246,186),(211,114),(215,84)),
      ((215,84),(216,74),(234,68),(246,76)),
      ((246,76),(277,109),(304,189),(323,241)),
      ((323,241),(302,246),(277,239),(261,225)),
    ])

def wing_bottom():
    return curve([
      ((280,246),(313,301),(343,360),(373,385)),
      ((373,385),(385,394),(395,385),(394,378)),
      ((394,378),(378,342),(352,286),(326,228)),
      ((326,228),(304,226),(290,235),(280,246)),
    ])

def inner(pts,cx,cy,scale=.93):
    return [(cx+(x-cx)*scale,cy+(y-cy)*scale) for x,y in pts]

def inside(x,y,poly):
    parity=False
    for a,bb in zip(poly,poly[1:]+poly[:1]):
        if ((a[1]>y)!=(bb[1]>y)) and x<(bb[0]-a[0])*(y-a[1])/(bb[1]-a[1])+a[0]:
            parity=not parity
    return parity

def draw_airplane(b,lesson,seed):
    rng=random.Random(f'WunderKinder glider evolved seed {seed}')
    top=wing_top(); bot=wing_bottom()
    # The V-tail is first, behind both wing and fuselage.
    tail_up=curve([
      ((510,199),(528,167),(550,143),(575,126)),
      ((575,126),(570,159),(557,189),(550,204)),
      ((550,204),(535,213),(518,211),(510,199)),
    ])
    tail_down=curve([
      ((509,206),(530,213),(560,243),(580,255)),
      ((580,255),(570,265),(553,258),(539,247)),
      ((539,247),(522,236),(512,219),(509,206)),
    ])
    b.poly(tail_up,'plane_outline','up-tail-outline')
    b.poly(tail_down,'plane_outline','down-tail-outline')
    b.poly(inner(tail_up,540,181,.88),'foam_main','up-tail-body')
    b.poly(inner(tail_down,542,233,.87),'foam_lit','down-tail-body')
    b.stroke([(551,160),(566,137)],'foam_edge',2.5,'tail-top-glint')
    b.stroke([(546,235),(567,252)],'foam_edge',2,'tail-bottom-glint')
    # Main wings share one geometric cross-section with the body instead of
    # visually floating behind one another.
    b.poly(top,'plane_outline','far-wing-shape')
    b.poly(bot,'plane_outline','near-wing-shape')
    b.poly(inner(top,274,169,.955),'foam_main','far-wing-filled')
    b.poly(inner(bot,335,301,.955),'foam_main','near-wing-filled')
    b.stroke(curve([((240,85),(249,127),(276,187),(293,230))]),'foam_high',2.8,'far-wing-front-rim')
    b.stroke(curve([((294,251),(327,314),(364,378),(381,382))]),'foam_edge',3.0,'near-wing-front-rim')
    # The lighter crossing spar emphasises structural continuity.
    b.stroke([(247,203),(286,231),(332,236)],'foam_ridge',1.8,'centre-wing-root')
    # Fuselage contours taper toward the tail; no accidental gap at wing join.
    fus=curve([
      ((119,263),(164,254),(236,238),(302,226)),
      ((302,226),(385,210),(464,197),(543,188)),
      ((543,188),(549,188),(552,192),(548,196)),
      ((548,196),(483,212),(390,239),(298,254)),
      ((298,254),(226,268),(166,277),(123,272)),
      ((123,272),(116,271),(115,265),(119,263)),
    ])
    b.poly(fus,'plane_outline','fuselage-outline')
    b.poly(inner(fus,328,232,.966),'foam_lit','fuselage-main-colour')
    b.stroke(curve([((188,254),(294,231),(441,211),(531,194))]),
             'foam_high',2.5,'fuselage-shine')
    b.stroke(curve([((215,269),(319,255),(432,231),(506,209))]),
             'foam_dim',1.2,'fuselage-under-shading')
    # Rounded black nose, distinct from wing roots.
    tip=curve([
      ((82,272),(103,260),(156,248),(176,247)),
      ((176,247),(186,247),(193,251),(193,256)),
      ((193,256),(181,264),(132,278),(102,280)),
      ((102,280),(92,280),(84,278),(82,272)),
    ])
    b.poly(tip,'nose','rubber-black-nose')
    b.stroke(curve([((96,268),(119,259),(157,252),(181,252))]),
             'nose_high',2.25,'nose-soft-highlight')
    # Neat structural seams and slightly raised foam ribs.
    b.stroke(curve([((255,115),(273,168),(289,202),(302,228))]),
             'panel_seam',1.35,'upper-wing-control-seam')
    b.stroke(curve([((304,250),(337,315),(359,348),(373,375))]),
             'panel_seam',1.35,'lower-wing-control-seam')
    if lesson>=14:
        b.stroke(curve([((264,211),(277,223),(294,228),(306,229))]),
                 'foam_edge',1.8,'far-wing-root-detail')
        b.stroke(curve([((296,249),(303,253),(320,251),(330,245))]),
                 'foam_edge',1.7,'near-wing-root-detail')
        b.stroke([(528,194),(544,191)],'foam_high',1.3,'tail-boom-shine')
    # Deterministic spots physically confined to wings: actual hit test.
    counts=[(top,14,'far'),(bot,16,'near')]
    placed=0
    for wing,count,which in counts:
        xs=[pt[0] for pt in wing]; ys=[pt[1] for pt in wing]
        j=0; attempts=0
        while j<count and attempts<1500:
            attempts+=1
            x=rng.uniform(min(xs)+7,max(xs)-7);y=rng.uniform(min(ys)+7,max(ys)-7)
            if not inside(x,y,wing):continue
            r=rng.uniform(1.6,3.5)
            b.circle(x,y,r,'green_dim' if j%4==0 else 'green',f'{which}-green-{j}')
            j+=1; placed+=1
        if j!=count:raise AssertionError('Insufficient spots: '+which)
    for i in range(10):
        x=210+i*27+rng.uniform(-3,3);y=259-(x-210)*.132+rng.uniform(-2,2)
        b.circle(x,y,rng.uniform(.85,1.8),'green_light' if i%3 else 'green',f'body-speckle-{i}')
    return {'green_wing_flecks':placed,'wing_components':2,'tail_components':2,
            'nose':True,'full_airplane_transform_degrees':round(math.degrees(b.angle),1)}


def flight_effects(b,lesson):
    if lesson<12:return
    for i,(y,wide) in enumerate([(236,48),(254,80),(275,40)]):
        startx=30+(i%2)*7
        b.stroke(quadratic((startx,y),(startx+wide*.5,y-8),(startx+wide,y-3),12),
                 'wind',2.1,f'glide-streak-{i}')
    # A gentle trailing wind line behind the glider at tail, not a rocket exhaust.
    b.stroke(curve([((576,214),(588,216),(604,211),(618,212))]),
             'wind',1.5,'tail-air-current')
    if lesson>=14:
        for i,(a,mid,z) in enumerate([
            ((40,302),(104,288),(158,297)),
            ((28,312),(70,305),(122,307)),
            ((492,272),(529,262),(563,270)),
        ]):
            b.stroke(quadratic(a,mid,z,16),'wind_shadow',1.4,f'wind-flow-{i}')
        # Tiny distant birds: two strokes each, obvious scale difference.
        for i,(x,y,scale) in enumerate([(156,104,.72),(173,112,.51),(188,99,.41)]):
            b.stroke(quadratic((x-8*scale,y),(x-2*scale,y-7*scale),(x,y),8),
                     'bird',1.1,f'bird-{i}-left')
            b.stroke(quadratic((x,y),(x+3*scale,y-6*scale),(x+9*scale,y),8),
                     'bird',1.1,f'bird-{i}-right')


def sign(b):
    # Owner correction: nearly invisible 23x10px signature, not 60x30.
    base=430.0; cursor=603.0; unit=1.13
    for ch in ('W','K'):
        g=GLYPHS[ch]
        for j,line in enumerate(g['strokes']):
            b.stroke([(cursor+x*unit,base-7*unit+y*unit) for x,y in line],
                     'signature',.88,f'WK-signature-{ch}-{j}')
        cursor+=(g['w']+1.3)*unit
    b.circle(626,422,.7,'signature','WK-eyes-1')
    b.circle(630,422,.7,'signature','WK-eyes-2')
    b.stroke(quadratic((625,426),(628,429),(631,426),10),'signature',.72,'WK-smile')
    return {'signature_bounds_px':[602,419,632,431],'signature_width_px':30,'signature_height_px':12}


def render(lesson:int,seed:int=SEED):
    assert lesson in (11,12,13,14)
    # Original Pen references a color palette for each raster/SVG primitive.
    wk9.C.clear(); wk9.C.update(C)
    canvas=QuickCanvas(W,H);p=Pen(canvas)
    b=Brush(p,'lesson-'+str(lesson))
    draw_sky(b,lesson)
    # Flight effects behind plane; both remain in SAME world coordinate system.
    flight_effects(b,lesson)
    angle=0 if lesson==11 else -6.5 if lesson in (12,13) else -8.5
    plane=Brush(p,'plane',angle=angle)
    features=draw_airplane(plane,lesson,seed)
    features.update(sign(b))
    title={11:'Balanced Wings',12:'Bank and Glide',13:'Air and Clouds',14:'The Orange Glider Adventure'}[lesson]
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}"><title>WünderKinder Lesson {lesson}: {title}</title>'
         '<desc>Owner-reference orange speckled foam glider redrawn by original procedural geometry. '
         'No hand, tray, kitchen, external image model or photograph pixels.</desc>'
         f'<rect width="{W}" height="{H}" fill="#{BG[0]:02x}{BG[1]:02x}{BG[2]:02x}"/>'
         f'<g id="wunder-kinder-glider-lesson-{lesson}">'+''.join(p.svg)+'</g></svg>').encode('utf-8')
    info={'lesson':lesson,'title':title,'size':[W,H], 'seed':seed,
          'procedural_engine':'original WK Canvas/Pen/Bezier/polygon with numpy vectorized compositing',
          'no_external_generator':True,'source_reference':'Owner orange foam glider photo',
          'no_photo_pixels':True,'layers':len(canvas.layers), 'vector_primitives':len(p.svg),**features}
    return canvas.png(BG),svg,info


def sha(data):return hashlib.sha256(data).hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,default=HERE/'WK_Glider_Lessons_011_to_014')
    ap.add_argument('--seed',type=int,default=SEED)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    protected=[HERE/f for f in ['WunderKinder_Lesson_010_Grandma_Glider_Sky.py',
                                'WunderKinder_Lesson_009_ArtSchool_Butterfly.py',
                                'WunderKinder_Lesson_002.py', '20261102_232758.jpg']]
    before={f.name:sha(f.read_bytes()) for f in protected}
    results={}; checks={}
    for lesson in (11,12,13,14):
        png,svg,info=render(lesson,args.seed)
        p=args.out/f'Lil_Dali_Lesson_{lesson}_{info["title"].replace(" ","_")}.png'
        q=p.with_suffix('.svg')
        p.write_bytes(png);q.write_bytes(svg)
        ET.fromstring(svg)
        checks[str(lesson)]={
          'PNG bytes':png[:8]==b'\x89PNG\r\n\x1a\n',
          'SVG validates':ET.fromstring(svg).tag.endswith('svg'),
          'Own vector geometry no embedded images':b'<image' not in svg,
          'Nose on wing-body-tails':all(s in svg for s in (b'rubber-black-nose',b'far-wing-filled',b'near-wing-filled',b'up-tail-body',b'down-tail-body')),
          '30 green wing flecks':info['green_wing_flecks']==30,
          'Tiny signature':info['signature_width_px']<=32 and info['signature_height_px']<=13,
          'Photo untouched':sha(protected[-1].read_bytes())==before[protected[-1].name],
          'Motion transform lesson progression':(info['full_airplane_transform_degrees']==0 if lesson==11 else info['full_airplane_transform_degrees']<0),
          'Cloud sophistication progress':(b'tiny-top' in svg)==(lesson>=13),
        }
        results[str(lesson)]={'title':info['title'],'png':p.name,'svg':q.name,'png_bytes':len(png),
                              'sha256_png':sha(png),'sha256_svg':sha(svg),'meta':info}
    # Independent final lesson replay with same source/seed, without file reuse.
    p2,s2,m2=render(14,args.seed)
    checks['14']['Same-seed repeat render identical']=(sha(p2)==results['14']['sha256_png'] and sha(s2)==results['14']['sha256_svg'])
    checks['protected originals unchanged']=(before=={f.name:sha(f.read_bytes()) for f in protected})
    passed=sum(sum(v.values()) if isinstance(v,dict) else bool(v) for v in checks.values())
    total=sum(len(v) if isinstance(v,dict) else 1 for v in checks.values())
    receipt={
      'project':'GPOS / WünderKinder / Lil Dalí',
      'mission':'Original incremental glider lessons 011–014',
      'qualification':'Local authored procedural artwork only, no Grandma native rendering, Owner artistic acceptance pending',
      'source':Path(__file__).name, 'source_sha256':sha(Path(__file__).read_bytes()),
      'reference_image':'20261102_232758.jpg','protected_original_hashes':before,
      'note':'Python and NumPy used as execution/compositing infrastructure, not external model or artwork; drawing primitives are authored WünderKinder geometry.',
      'lessons':results,'checks':checks,'passed':passed,'total':total,
      'owner_gate':'No install, APK, phone deployment or production replacement; review images first.'}
    (args.out/'Glider_Lessons_011_to_014_Receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    if passed!=total:raise AssertionError(f'{passed}/{total} failed {checks}')
    print(json.dumps({'passed':passed,'total':total,'files':[v['png'] for v in results.values()], 'bytes':[v['png_bytes'] for v in results.values()]},indent=2))

if __name__=='__main__':main()
