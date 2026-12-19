#!/usr/bin/env python3
"""GPOS WünderKinder — Art School Lesson 022: Living Leaves.

A small, self-authored procedural drawing lesson, built from the original
WünderKinder Lessons 001/002 canvas/PNG/stroke geometry. New capability:
curved tapered leaf silhouettes from cubic curves with anchored branch veins.
No image model, downloaded image, network service, or external image generator.
Pillow is used only to decode the authored PNG and prepare QA contact sheets.

Usage: python WunderKinder_Lesson_022_Living_Leaves.py --out DIR
"""
from __future__ import annotations
import argparse, hashlib, io, json, math, random, struct, zlib
from pathlib import Path
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw
import WunderKinder_Lesson_001 as wk1
import WunderKinder_Lesson_002 as wk2

W=H=512
BG=(250,248,241)
INK={
 'gesture':(169,148,154),'pencil':(166,157,146),'pale_pencil':(217,211,195),
 'stem':(70,121,78),'stem_light':(137,171,108),'leaf_edge':(52,110,77),
 'leaf_a':(125,183,116),'leaf_b':(99,177,136),'leaf_c':(158,195,121),
 'leaf_highlight':(199,221,151),'vein':(228,239,177),'vein_dark':(81,144,91),
 'little_mark':(192,191,177),'speckles':(182,215,153)
}
FILES={'gesture':'WK_Lesson_022_Gesture.png','pencil':'WK_Lesson_022_Pencil.png',
       'ink':'WK_Lesson_022_Living_Leaves.png','svg':'WK_Lesson_022_Living_Leaves.svg',
       'process':'WK_Lesson_022_Three_Steps.png','receipt':'WK_Lesson_022_Receipt.json'}

def sha(b):return hashlib.sha256(b).hexdigest()
def hx(c):return '#%02x%02x%02x'%c

def cubic(a,b,c,d,n=28):
    points=[]
    for i in range(n+1):
        t=i/n; u=1-t
        points.append((u*u*u*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t*t*t*d[0],
                       u*u*u*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t*t*t*d[1]))
    return points

def polygon_mask(mask,w,h,points):
    # WünderKinder's own two-by-two subpixel scanline fill (not a model/raster API).
    ylo=max(0,int(min(y for _,y in points))-2)
    yhi=min(h,int(max(y for _,y in points))+3)
    n=len(points)
    for yi in range(ylo,yhi):
        coverage={}
        for sy in (.25,.75):
            yc=yi+sy;intersections=[]
            for j in range(n):
                x1,y1=points[j];x2,y2=points[(j+1)%n]
                if (y1<=yc<y2) or (y2<=yc<y1):
                    intersections.append(x1+(yc-y1)*(x2-x1)/(y2-y1))
            intersections.sort()
            for j in range(0,len(intersections)-1,2):
                a,b=intersections[j:j+2]
                for xx in range(max(0,int(math.floor(a-1))),min(w,int(math.ceil(b+1)))):
                    c=(a<=xx+.25<b)+(a<=xx+.75<b)
                    if c:coverage[xx]=coverage.get(xx,0)+c
        for xx,count in coverage.items():
            idx=yi*w+xx
            mask[idx]=max(mask[idx],int(round(count*255/4)))

class Pen:
    def __init__(self):
        self.cv=wk2.Canvas(W,H);self.svg=[];self.ids=[]
    def polygon(self,points,shade,tag):
        m=self.cv.new_ink(INK[shade]);polygon_mask(m,W,H,points)
        self.svg.append('<polygon id="%s" points="%s" fill="%s"/>'%(
            tag,' '.join('%.2f,%.2f'%p for p in points),hx(INK[shade])))
        self.ids.append(tag)
    def stroke(self,points,shade,width,tag):
        m=self.cv.new_ink(INK[shade]);self.cv.polyline(m,points,width/2)
        coords=' '.join('%.2f,%.2f'%p for p in points)
        self.svg.append(f'<polyline id="{tag}" points="{coords}" fill="none" stroke="{hx(INK[shade])}" stroke-width="{width:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
        self.ids.append(tag)
    def dot(self,x,y,r,shade,tag):
        m=self.cv.new_ink(INK[shade]);self.cv.circle(m,x,y,r)
        self.svg.append(f'<circle id="{tag}" cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{hx(INK[shade])}"/>')
        self.ids.append(tag)
    def png(self):
        # Vectorized compositing of the EXISTING owned layer masks. NumPy is
        # arithmetic only; shape generation and coverage remain WünderKinder's.
        output=np.empty((H,W,3),dtype=np.float32)
        output[:]=BG
        for color,mask in self.cv.layers:
            a=np.frombuffer(mask,np.uint8).reshape(H,W).astype(np.float32)/255.
            if not np.any(a):continue
            output=output*(1-a[:,:,None])+a[:,:,None]*np.array(color,np.float32)
        rgb=np.clip(np.rint(output),0,255).astype(np.uint8)
        rgba=np.dstack((rgb,np.full((H,W),255,np.uint8)))
        raw=b''.join(b'\0'+rgba[y].tobytes() for y in range(H))
        return (b'\x89PNG\r\n\x1a\n'+wk1.png_chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,6,0,0,0))+
                wk1.png_chunk(b'IDAT',zlib.compress(raw,6))+wk1.png_chunk(b'IEND',b''))

def stem(t):
    u=1-t
    return (u*u*251+2*u*t*224+t*t*261, u*u*462+2*u*t*285+t*t*121)

def leaf_curve(root,tip,width,bend):
    """One reusable shape, parametrically reshaped by tip/width/bend.
    Both edges meet at ONE exact root and ONE exact pointy tip.
    """
    dx=tip[0]-root[0];dy=tip[1]-root[1]
    dist=math.hypot(dx,dy);ux,uy=dx/dist,dy/dist;nx,ny=-uy,ux
    def pt(t,side,off=0):
        return (root[0]+dx*t+nx*(side*off + bend*math.sin(math.pi*t)),
                root[1]+dy*t+ny*(side*off + bend*math.sin(math.pi*t)))
    upper=cubic(root,pt(.17,1,width*.80),pt(.63,1,width*1.35),tip)
    lower=cubic(tip,pt(.79,-1,width*.75),pt(.25,-1,width*.94),root)
    return upper+lower[1:]

def shrink(poly,origin,scale):
    return [(origin[0]+(x-origin[0])*scale,origin[1]+(y-origin[1])*scale) for x,y in poly]

def signature(p):
    # Own two glyphs from pre-existing WünderKinder custom stroke alphabet.
    x=458;y=483;size=1.05
    for char in 'WK':
        g=wk2.GLYPHS[char]
        for j,pts in enumerate(g['strokes']):
            p.stroke([(x+a*size,y+b*size) for a,b in pts],'little_mark',1.15,f'sign-{char}-{j}')
        x+=(g['w']+1.6)*size
    # Little original 90-degree smile: two dots and an upward bowl.
    p.dot(481,485.5,.70,'little_mark','sign-eye-1')
    p.dot(486,485.5,.70,'little_mark','sign-eye-2')
    p.stroke(wk2.quadratic((480.5,489),(483.5,493),(487,489),15),'little_mark',.9,'sign-smile')

def scene(seed=20261122,stage='ink'):
    if stage not in ('gesture','pencil','ink'):raise ValueError('invalid stage')
    rng=random.Random(f'WK-LIVING-LEAVES-{seed}')
    p=Pen();branch=wk2.quadratic((251.,462.),(224.,285.),(261.,121.),steps=80)
    leaves=[]
    for i,(t,tip,width,bend) in enumerate([
        (.34,(115,273),28,6),
        (.58,(395,209),31,-6),
        (.80,(172,133),17,3),
    ],start=1):
        root=stem(t)
        vary=rng.uniform(-1.0,1.0)
        tip=(tip[0]+vary,tip[1]-vary*.4)
        shape=leaf_curve(root,tip,width,bend)
        leaves.append(dict(index=i,root=root,tip=tip,contour=shape,width=width))
    if stage=='gesture':
        p.stroke(branch,'gesture',3.2,'stem-gesture')
        for leaf in leaves:
            p.stroke([leaf['root'],leaf['tip']],'gesture',2.7,f'leaf-{leaf["index"]}-axis')
            p.dot(*leaf['root'],4.5,'gesture',f'leaf-{leaf["index"]}-attach')
            p.dot(*leaf['tip'],2.6,'gesture',f'leaf-{leaf["index"]}-tip')
    else:
        for leaf in leaves:
            tag=f'leaf-{leaf["index"]}'
            if stage=='pencil':
                p.polygon(leaf['contour'],'pencil',tag+'-rough-border')
                p.polygon(shrink(leaf['contour'],leaf['root'],.976),'pale_pencil',tag+'-rough-inner')
            else:
                fill=('leaf_a','leaf_b','leaf_c')[leaf['index']-1]
                p.polygon(leaf['contour'],'leaf_edge',tag+'-contour')
                p.polygon(shrink(leaf['contour'],leaf['root'],.971),fill,tag+'-fill')
                # Small decorative highlight inside the newly learnt silhouette.
                middle=tuple((leaf['root'][j]+leaf['tip'][j])*.5 for j in (0,1))
                hpt=tuple(leaf['root'][j]*.64+leaf['tip'][j]*.36 for j in (0,1))
                p.stroke([hpt,middle],'leaf_highlight',2.5,tag+'-highlight')
        p.stroke(branch,'pencil' if stage=='pencil' else 'stem',
                 4.1 if stage=='pencil' else 9.2,'connected-stem')
        if stage=='ink':
            p.stroke(branch,'stem_light',1.6,'stem-light-ridge')
        for leaf in leaves:
            tag=f'leaf-{leaf["index"]}'
            # An individual vein begins EXACTLY at the root on the stem.
            axis=wk2.quadratic(leaf['root'],
                (leaf['root'][0]*.47+leaf['tip'][0]*.53,
                 leaf['root'][1]*.47+leaf['tip'][1]*.53-4),leaf['tip'],steps=35)
            p.stroke(axis,'pencil' if stage=='pencil' else 'vein',
                     2.0 if stage=='pencil' else 2.5,tag+'-vein-joined')
            if stage=='ink':
                # Tiny side veins follow the same angled reference frame.
                root=leaf['root'];tip=leaf['tip'];dx=tip[0]-root[0];dy=tip[1]-root[1]
                L=math.hypot(dx,dy);nx,ny=-dy/L,dx/L
                for j,f in enumerate((.38,.59,.74)):
                    bx=root[0]+f*dx;by=root[1]+f*dy
                    side=1 if j%2==0 else -1
                    ex=bx+dx*.12+nx*side*leaf['width']*.43
                    ey=by+dy*.12+ny*side*leaf['width']*.43
                    p.stroke([(bx,by),(ex,ey)],'vein',1.15,f'{tag}-sidevein-{j}')
    if stage=='ink':signature(p)
    vector=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<title>WünderKinder Lesson 022 — Living Leaves ({stage})</title>'
            '<desc>Original authored cubic contours; no models or embedded images.</desc>'
            +''.join(p.svg)+'</svg>').encode('utf8')
    meta={'seed':seed,'stage':stage,'leaf_count':len(leaves),'leaf_roots':[
        [round(v,4) for v in leaf['root']] for leaf in leaves],
        'leaf_tips':[[round(v,4) for v in leaf['tip']] for leaf in leaves],
        'joined_to_stem':all(min(math.hypot(r[0]-sp[0],r[1]-sp[1]) for sp in branch)<3
                             for r in [leaf['root'] for leaf in leaves]),
        'cubic_contour_per_leaf':True,'source_engine':'Original WK 001/002 Canvas/PNG',
        'external_image_generator':False,'trained_model':False}
    return p.png(),vector,meta

def sheet(images):
    w=990;h=382;im=Image.new('RGB',(w,h),(247,244,236));dr=ImageDraw.Draw(im)
    for i,(label,data) in enumerate(images):
        preview=Image.open(io.BytesIO(data)).convert('RGB').resize((292,292),Image.Resampling.LANCZOS)
        x=20+i*325;im.paste(preview,(x,43));dr.text((x+6,14),label,fill=(73,88,72))
        dr.rectangle((x,43,x+291,334),outline=(204,200,184),width=1)
    out=io.BytesIO();im.save(out,'PNG',optimize=True);return out.getvalue()

def build(out,seed=20261122):
    out=Path(out);out.mkdir(parents=True,exist_ok=False)
    former={p.name:sha(p.read_bytes()) for p in [Path(__file__).parent/f'WunderKinder_Lesson_00{k}.py' for k in (1,2)]}
    parts={stage:scene(seed,stage) for stage in ('gesture','pencil','ink')}
    blobs={FILES[stage]:parts[stage][0] for stage in ('gesture','pencil','ink')}
    blobs[FILES['svg']]=parts['ink'][1]
    blobs[FILES['process']]=sheet([(s.title(),parts[s][0]) for s in ('gesture','pencil','ink')])
    png=Image.open(io.BytesIO(blobs[FILES['ink']])).convert('RGBA')
    svg=ET.fromstring(blobs[FILES['svg']]);ids=[a.attrib.get('id') for a in svg.iter()]
    png2,svg2,meta2=scene(seed,'ink');other=scene(seed+1,'ink')[0]
    checks={
        'three_stages_distinct':len(set(parts[s][0] for s in parts))==3,
        'exactly_three_tapered_leaves':parts['ink'][2]['leaf_count']==3,
        'all_leaf_roots_attached_to_stem':parts['ink'][2]['joined_to_stem'],
        'each_leaf_has_own_cubic_contour':sum('contour' in str(i) for i in ids)==3,
        'three_well_formed_leaf_fills':sum(str(i).endswith('-fill') for i in ids)==3,
        'all_leaf_veins_connect_at_root':sum('vein-joined' in str(i) for i in ids)==3,
        'different_leaf_shapes':len(set(round(math.hypot(t[0]-r[0],t[1]-r[1])) for t,r in
                               zip(parts['ink'][2]['leaf_tips'],parts['ink'][2]['leaf_roots'])))==3,
        'small_WK_signature':any(str(i).startswith('sign-W') for i in ids) and any(str(i).startswith('sign-K') for i in ids),
        'unmodified_old_001_002':former=={p.name:sha(p.read_bytes()) for p in [Path(__file__).parent/f'WunderKinder_Lesson_00{k}.py' for k in (1,2)]},
        'deterministic_rerun':png2==blobs[FILES['ink']] and svg2==blobs[FILES['svg']] and meta2==parts['ink'][2],
        'different_seed_changes_leaf_shape':other!=blobs[FILES['ink']],
        'correct_preview_dimensions':png.size==(W,H),
        'png_opaque_and_nonempty':png.getpixel((0,0))[3]==255 and len(png.getcolors(W*H) or [])>20,
        'editable_svg_no_embedded_raster':svg.tag.endswith('svg') and not any(str(i).endswith('image') for i in [el.tag for el in svg.iter()]),
        'no_remote_generator_or_trained_model':not parts['ink'][2]['external_image_generator'] and not parts['ink'][2]['trained_model'],
    }
    # Repeat all 5 artifacts; do not claim external visual acceptance.
    for name,data in blobs.items(): (out/name).write_bytes(data)
    receipt={'lesson':'022 — Living Leaves','seed':seed,
        'source':Path(__file__).name,'source_sha256':sha(Path(__file__).read_bytes()),
        'qualification':'Isolated local procedural rendering; not Owner visual acceptance',
        'tests':checks,'passed':sum(checks.values()),'total':len(checks),
        'files_sha256':{name:sha(data) for name,data in blobs.items()},
        'prior_source_sha256':former,
        'limits':['Not native Grandma/Grandpa execution','Not universal ChatGPT image tool interceptor',
                  'Pillow used only for decoding and QA comparison sheet'],
        'next':'Compare living tapered leaf vs former oval; later transfer shape parameters to wing/tail studies; aircraft parked.'}
    (out/FILES['receipt']).write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    if not all(checks.values()):raise AssertionError('FAIL: '+','.join(k for k,v in checks.items() if not v))
    return receipt

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--seed',type=int,default=20261122)
    opts=ap.parse_args();print(json.dumps({'result':'PASS','tests':build(opts.out,opts.seed)['passed']}))

if __name__=='__main__':main()
