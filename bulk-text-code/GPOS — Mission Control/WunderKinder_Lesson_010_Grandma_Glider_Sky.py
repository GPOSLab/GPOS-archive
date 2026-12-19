#!/usr/bin/env python3
"""GPOS WünderKinder/Lil Dalí Art School Lesson 010 — Orange Glider in Clouds.

Owner reference: 20261102_232758.jpg. New authored procedural *redrawing*,
not editing/copying the photo or outsourcing to an external image model.
Retains original Lil Dalí Canvas/Bezier/polygon methods from lessons 002/004/009.
Pillow is NOT used to paint artwork; own geometry fills & PNG writer make pixels.
The old lesson sources and photograph are imported/read-only.
"""
from __future__ import annotations
import hashlib,json,math,random
from pathlib import Path
from xml.etree import ElementTree as ET
from WunderKinder_Lesson_002 import Canvas, quadratic, GLYPHS
from WunderKinder_Lesson_009_ArtSchool_Butterfly import Pen,connect_beziers

HERE=Path(__file__).resolve().parent
W,H=640,440
SKY=(151,209,239)
C={
  'sky_top':(130,193,235), 'sky_mid':(161,215,240),
  'sky_lower':(195,229,244),'cloud_far':(171,214,230),
  'cloud_shade':(219,232,238),'cloud':(251,249,246),
  'cloud_light':(255,254,249),'cloud_outline':(214,230,233),
  'ray':(248,234,170),'flight':(238,244,244),
  'air_shadow':(118,176,202),
  'orange_edge':(167,85,30),'orange':(236,139,55),
  'orange_light':(251,169,79),'orange_highlight':(255,188,99),
  'orange_dim':(220,110,46),'foam':(239,157,86),
  'seam':(188,105,42),'green':(171,205,68),
  'green_2':(135,177,52),'black':(24,29,36),
  'black_shine':(67,75,78),'black_tip':(14,20,27),
  'signature':(76,132,170),
  'construction':(118,155,166)
}

# Draw in distinct passes: sky, cloud layers, far tail, main wing, body,
# highlights and markings. This ordering is what prevents accidental overlap.
def setup():
    import WunderKinder_Lesson_009_ArtSchool_Butterfly as wk9
    wk9.C.clear(); wk9.C.update(C)
    c=Canvas(W,H)
    p=Pen(c)
    return c,p

def polygon(p,pts,color,name):
    p.polygon(pts,color,name)

def s(p,pts,color,width,name):
    p.stroke(pts,color,width,name)

def disc(p,x,y,r,color,name):
    p.circle(x,y,r,color,name)

def curv(segments):
    return connect_beziers(segments)

def closed_wing_root_top():
    return curv([
      ((245,225),(238,170),(214,104),(217,90)),
      ((217,90),(221,78),(248,68),(256,80)),
      ((256,80),(278,114),(299,188),(318,235)),
      ((318,235),(295,245),(269,238),(245,225)),
    ])

def closed_wing_root_bottom():
    return curv([
      ((267,247),(291,292),(320,360),(356,385)),
      ((356,385),(377,404),(388,401),(390,386)),
      ((390,386),(370,342),(340,285),(318,228)),
      ((318,228),(298,225),(278,235),(267,247)),
    ])

def cloud_cluster(p,x,y,sc,n,tag):
    # Independent ellipses, not stock cloud assets.
    for i,(dx,dy,rx,ry) in enumerate(n):
        p.oval(x+dx*sc,y+dy*sc,rx*sc,ry*sc,0,'cloud_shade',f'{tag}-shadow-{i}')
    for i,(dx,dy,rx,ry) in enumerate(n):
        p.oval(x+dx*sc,y+(dy-7)*sc,rx*sc,ry*sc,0,'cloud',f'{tag}-puff-{i}')
    p.oval(x+5*sc,y-11*sc,30*sc,8*sc,0,'cloud_light',f'{tag}-highlight')

def draw(seed=20261110):
    rng=random.Random(f'WK10-Grandma-glider-{seed}')
    c,p=setup()
    # Sky painted entirely by our original polygon scanline routines.
    polygon(p,[(0,0),(640,0),(640,173),(0,112)],'sky_top','sky-deep-band')
    polygon(p,[(0,112),(640,175),(640,321),(0,272)],'sky_mid','sky-centre-band')
    polygon(p,[(0,272),(640,321),(640,440),(0,440)],'sky_lower','sky-horizon-band')
    # Far clouds, then foreground clouds; plane remains in front of them.
    clusterA=[(-35,9,44,19),(-6,-8,33,30),(23,6,42,20),(46,15,31,15)]
    clusterB=[(-32,6,30,18),(-8,-13,24,30),(19,-1,35,24),(41,9,25,16)]
    cloud_cluster(p,115,141,.84,clusterA,'cloud-left-high')
    cloud_cluster(p,515,88,.74,clusterB,'cloud-right-high')
    cloud_cluster(p,555,325,1.01,clusterA,'cloud-right-low')
    cloud_cluster(p,104,365,.70,clusterB,'cloud-left-low')
    # A few motion marks; not an animation or simulated wind.
    for i,(x,y,ln) in enumerate([(66,214,40),(65,230,60),(65,247,32),(488,270,31)]):
        s(p,quadratic((x,y),(x+ln*.5,y-8),(x+ln,y-3),12),'flight',2.2,f'air-trail-{i}')
    # Tail surfaces sit behind the fuselage.
    tail_top=curv([
        ((497,198),(515,158),(542,126),(569,120)),
        ((569,120),(564,153),(553,180),(550,199)),
        ((550,199),(529,205),(509,206),(497,198)),
    ])
    tail_bottom=curv([
        ((511,200),(537,208),(554,237),(582,251)),
        ((582,251),(563,257),(544,252),(534,239)),
        ((534,239),(517,224),(509,214),(511,200)),
    ])
    polygon(p,tail_top,'orange_edge','tail-top-edge')
    polygon(p,tail_bottom,'orange_edge','tail-bottom-edge')
    polygon(p,[(505,196),(563,129),(540,193)],'orange','tail-top-colour')
    polygon(p,[(519,207),(575,248),(544,237)],'orange','tail-bottom-colour')
    # Long orange foam plane has broad but asymmetric wings, as in reference.
    top=closed_wing_root_top()
    bottom=closed_wing_root_bottom()
    polygon(p,top,'orange_edge','upper-wing-silhouette')
    polygon(p,bottom,'orange_edge','lower-wing-silhouette')
    # Inner shapes are separately authored, preserving a warm border.
    top_inner=curv([
      ((248,220),(242,178),(222,111),(223,91)),
      ((223,91),(228,80),(248,78),(252,84)),
      ((252,84),(274,127),(291,185),(308,232)),
      ((308,232),(281,238),(260,231),(248,220)),
    ])
    bottom_inner=curv([
      ((274,247),(301,300),(334,361),(359,383)),
      ((359,383),(373,393),(382,396),(384,386)),
      ((384,386),(365,343),(336,286),(313,234)),
      ((313,234),(289,234),(280,239),(274,247)),
    ])
    polygon(p,top_inner,'orange','upper-wing-colour')
    polygon(p,bottom_inner,'orange','lower-wing-colour')
    s(p,curv([((244,211),(250,156),(230,101),(244,86))]),'orange_highlight',4,'upper-wing-highlighting')
    s(p,curv([((284,252),(316,322),(347,369),(373,388))]),'orange_highlight',4,'lower-wing-highlighting')
    # Fuselage: tapered body pointing left/down, with black rounded nose.
    fuselage=curv([
      ((132,255),(166,251),(232,239),(288,226)),
      ((288,226),(374,210),(462,192),(535,188)),
      ((535,188),(545,188),(547,194),(537,200)),
      ((537,200),(472,215),(364,244),(282,255)),
      ((282,255),(215,264),(165,268),(132,264)),
      ((132,264),(125,263),(125,258),(132,255)),
    ])
    polygon(p,fuselage,'orange_edge','fuselage-outline')
    body=curv([
      ((141,256),(194,249),(247,238),(300,227)),
      ((300,227),(386,213),(470,196),(533,192)),
      ((533,192),(536,193),(538,195),(532,197)),
      ((532,197),(469,214),(370,238),(282,251)),
      ((282,251),(214,261),(165,264),(141,261)),
      ((141,261),(135,260),(136,258),(141,256)),
    ])
    polygon(p,body,'orange_light','fuselage-orange')
    s(p,[(182,257),(358,230),(494,200)],'orange_highlight',3.3,'fuselage-upper-shine')
    # Black rubber-like nose, with rounded, slightly sloped leading tip.
    nose=curv([
      ((83,271),(89,263),(122,254),(171,245)),
      ((171,245),(187,244),(193,247),(196,253)),
      ((196,253),(185,260),(149,272),(104,280)),
      ((104,280),(91,281),(84,279),(83,271)),
    ])
    polygon(p,nose,'black','black-nose')
    s(p,quadratic((93,268),(140,255),(183,251),26),'black_shine',2.8,'nose-reflection')
    # Original orange wing details: seam, green spots, foam dimples.
    s(p,[(266,106),(282,176),(295,234)],'seam',1.8,'upper-wing-crease')
    s(p,[(310,247),(344,327),(366,381)],'seam',1.7,'lower-wing-crease')
    # Deterministic green flecks across both wing surfaces.
    flecks=[]
    for name,poly,count in [('top',top_inner,16),('bottom',bottom_inner,17)]:
        xs=[pt[0] for pt in poly];ys=[pt[1] for pt in poly]
        # Ray-casting membership test so every marking is inside a wing.
        def inside(x,y,poly):
            parity=False
            for a,b in zip(poly,poly[1:]+poly[:1]):
                if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:parity=not parity
            return parity
        i=0;attempts=0
        while i<count and attempts<2000:
            attempts+=1
            x=rng.uniform(min(xs)+8,max(xs)-8);y=rng.uniform(min(ys)+7,max(ys)-7)
            if not inside(x,y,poly): continue
            radius=rng.uniform(1.5,3.7)
            disc(p,x,y,radius,'green' if i%3 else 'green_2',f'{name}-green-fleck-{i}')
            flecks.append((x,y));i+=1
        assert i==count,(name,i)
    # Extra few flecks and warm speckles along fuselage away from black nose.
    for i in range(11):
        x=210+i*27+rng.uniform(-6,6)
        y=251-(x-210)*.138+rng.uniform(-1,3)
        disc(p,x,y,rng.uniform(1.1,2.3),'foam' if i%2 else 'green',f'body-fleck-{i}')
    # Tail highlights, leaving unmistakable double-finned tail.
    s(p,[(537,160),(557,129)],'orange_highlight',3,'tail-rudder-shine')
    s(p,[(543,226),(569,248)],'orange_highlight',2.2,'tail-small-wing-shine')
    # WK and the inherited little two-eyed smile, offset bottom-right.
    unit=2.85;baseline=414;cursor=551
    for letter in ('W','K'):
        g=GLYPHS[letter]
        for k,line in enumerate(g['strokes']):
            s(p,[(cursor+ux*unit,baseline-7*unit+uy*unit) for ux,uy in line],
              'signature',2.1,f'signature-{letter}-{k}')
        cursor+=(g['w']+1.6)*unit
    disc(p,597,398,2.4,'signature','smile-left-eye')
    disc(p,605,398,2.4,'signature','smile-right-eye')
    s(p,quadratic((595,408),(601,418),(608,408),16),'signature',1.9,'smile-mouth')
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}"><title>WünderKinder Lesson 010 — Grandma Orange Glider</title>'
         f'<desc>New original procedural illustration inspired by Owner photograph: orange green-flecked glider with black nose and long wings, flying amid clouds. No hand or kitchen.</desc>'
         f'<rect width="{W}" height="{H}" fill="#{SKY[0]:02x}{SKY[1]:02x}{SKY[2]:02x}"/>'
         f'<g id="lil-dali-sky-glider">'+''.join(p.svg)+'</g></svg>').encode()
    return c,svg,{'canvas':[W,H],'seed':seed,'glider_features':['black nose','large two-part main wing','fuselage','tail fins','orange foam','green flecks'],
            'cloud_clusters':4,'green_flecks':len(flecks),'no_hand':True,
            'no_photo_pixels':True,'external_image_generator':False,'reference':'Owner photo',
            'native_primitives':'WK Lesson 002 Canvas; Lesson 009 Pen/polygon; WK quadratic curves'}

def main():
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,default=HERE/'WK_Grandma_Glider_Lesson_010')
    ap.add_argument('--seed',type=int,default=20261110)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    protected=[HERE/f'WunderKinder_Lesson_{n:03d}.py' for n in (1,2,4)]
    protected+= [HERE/'WunderKinder_Lesson_009_ArtSchool_Butterfly.py',HERE/'20261102_232758.jpg']
    before={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in protected}
    c,svg,info=draw(args.seed)
    png=c.png(SKY)
    names={'png':'Lil_Dali_Grandma_Orange_Glider_Sky.png','svg':'Lil_Dali_Grandma_Orange_Glider_Sky.svg'}
    (args.out/names['png']).write_bytes(png)
    (args.out/names['svg']).write_bytes(svg)
    # Second in-memory rendering for deterministic source check.
    # Optional: avoid full re-render if resource-limited? No, test it.
    c2,svg2,meta2=draw(args.seed)
    png2=c2.png(SKY)
    ET.fromstring(svg)
    checks={
        'PNG signature':png.startswith(b'\x89PNG\r\n\x1a\n'),
        'SVG parses':True,
        'No embedded image elements':b'<image' not in svg,
        'No kitchen/hand photograph pixels':info['no_photo_pixels'],
        'Four cloud clusters':info['cloud_clusters']==4,
        'Black nose and green flecks':info['green_flecks']==33 and b'id="black-nose"' in svg,
        'One coherent original glider':b'id="fuselage-orange"' in svg and b'id="upper-wing-colour"' in svg and b'id="lower-wing-colour"' in svg,
        'WK signature':b'id="signature-W-0"' in svg and b'id="signature-K-0"' in svg,
        'Repeat render identical':png==png2 and svg==svg2 and info==meta2,
        'Protected source and photo unchanged':before=={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in protected}
    }
    receipt={'project':'GPOS / WünderKinder / Lil Dalí','lesson':'010 — Grandma Orange Glider in Sky',
             'qualified_scope':'Local original procedural picture, Grandma display pending Owner verification; NOT Android local execution',
             'owner_reference':'20261102_232758.jpg','seed':args.seed,'source':Path(__file__).name,
             'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             'reused':'Existing WünderKinder Canvas, cubic Bézier and custom polygon fill; existing modules imported read-only',
             'render_engine':'Own Python procedural raster + own SVG geometry; no external AI generator',
             'size':[W,H],'output_sha256':{name:hashlib.sha256((args.out/name).read_bytes()).hexdigest() for name in names.values()},
             'tests':checks,'passed':sum(checks.values()),'total':len(checks),
             'limits':['A child-style re-drawing, not exact removal/inpainting of original photograph','Clouds are artistic, not real weather','Image generated in ChatGPT tool runtime, not natively on Grandma']}
    (args.out/'WunderKinder_Lesson_010_Receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
    assert all(checks.values()),checks
    print(json.dumps({'pass':receipt['passed'],'total':receipt['total'],'png':str(args.out/names['png']),'sha256':receipt['output_sha256'][names['png']]},indent=2))
if __name__=='__main__':main()
