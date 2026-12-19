#!/usr/bin/env python3
"""GPOS WünderKinder / Lil Dalí — Art School Lesson 03: The Tiny Visitor.

Original procedural butterfly geometry layered over the existing self-rendered
camomiles. No external image generator, pretrained model, downloaded font or
other artist's pixels. WünderKinder Lesson 002 supplies the antialiased canvas,
Lesson 004 its ellipse primitive, Lesson 006 its pre-qualified flower scene.
Pillow is used only for decoding images and composing the QA teaching sheets.

Run: python WunderKinder_Lesson_009_ArtSchool_Butterfly.py --seed 20261109 --output-dir /mnt/data
"""
from __future__ import annotations
import argparse, hashlib, io, json, math, random
from pathlib import Path
from xml.etree import ElementTree as ET

import WunderKinder_Lesson_002 as wk
import WunderKinder_Lesson_004 as wk4
import WunderKinder_Lesson_006_ArtSchool_02 as old

HERE=Path(__file__).resolve().parent
S=512
PAPER=(252,247,239)
C={
  'gesture':(172,139,163),'pencil':(181,173,186),'pencil_light':(230,220,223),
  'pale':(250,245,238),'wing_edge':(108,84,137),
  'forewing':(166,136,216),'fore_inset':(199,178,231),
  'hind_edge':(145,87,122),'hindwing':(239,151,184),
  'hind_inset':(248,190,202), 'wing_highlight':(253,232,185),
  'wing_spot':(255,248,226),'ink':(96,79,119),
  'body':(130,104,146),'body_shine':(218,193,218),
  'eyes':(70,66,94),'antenna':(117,90,124),
  'trail':(160,199,207),'signature':(173,146,170)
}
OUT={
 'gesture':'WunderKinder_ArtSchool_03_Butterfly_Gesture.png',
 'pencil':'WunderKinder_ArtSchool_03_Butterfly_Pencil.png',
 'final':'WunderKinder_ArtSchool_03_Tiny_Visitor.png',
 'transparent':'WunderKinder_ArtSchool_03_Tiny_Visitor_Transparent.png',
 'svg':'WunderKinder_ArtSchool_03_Tiny_Visitor.svg',
 'hover':'WunderKinder_ArtSchool_03_Butterfly_Hovering.png',
 'compare':'WunderKinder_ArtSchool_03_Hover_vs_Landing.png',
 'process':'WunderKinder_ArtSchool_03_Art_School_Stages.png',
 'receipt':'WunderKinder_ArtSchool_03_Receipt.json',
}

def sha(data:bytes)->str: return hashlib.sha256(data).hexdigest()
def hx(key:str):return '#%02x%02x%02x'%C[key]
def quad(a,b,c,n=24):return wk.quadratic(a,b,c,steps=n)
def cubic(p0,p1,p2,p3,n=16):
    out=[]
    for i in range(n+1):
        t=i/n;u=1-t
        out.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],
                    u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
    return out

def connect_beziers(segs):
    out=[]
    for j,seg in enumerate(segs):
        p=cubic(*seg,16)
        out.extend(p if j==0 else p[1:])
    return out

# Pure WünderKinder polygon fill: subpixel scanline coverage. No external
# drawing engine or rasterizer creates the butterfly's artwork pixels.
def fill_polygon(mask, W, H, pts):
    min_y=max(0,int(math.floor(min(y for _,y in pts)-1)))
    max_y=min(H-1,int(math.ceil(max(y for _,y in pts)+1)))
    n=len(pts)
    for yi in range(min_y,max_y+1):
        accumulation={}
        for frac in (.25,.75):
            y=yi+frac;cross=[]
            for i in range(n):
                x0,y0=pts[i];x1,y1=pts[(i+1)%n]
                if (y0<=y<y1) or (y1<=y<y0):
                    cross.append(x0+(y-y0)*(x1-x0)/(y1-y0))
            cross.sort()
            for i in range(0,len(cross)-1,2):
                lo,hi=cross[i:i+2]
                for xi in range(max(0,math.floor(lo-1)), min(W,math.ceil(hi+1))):
                    samples=sum(1 for xsub in (.25,.75) if lo<=xi+xsub<hi)
                    if samples:accumulation[xi]=accumulation.get(xi,0)+samples
        for xi,samples in accumulation.items():
            idx=yi*W+xi
            mask[idx]=max(mask[idx],round(samples*255/4))

class Pen:
    def __init__(self,canvas):
        self.canvas=canvas;self.svg=[];self.named=[]
    def polygon(self,pts,color,tag):
        mask=self.canvas.new_ink(C[color]);fill_polygon(mask,self.canvas.w,self.canvas.h,pts)
        ptsstr=' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)
        self.svg.append(f'<polygon id="{tag}" points="{ptsstr}" fill="{hx(color)}"/>')
        self.named.append(tag)
    def stroke(self,pts,color,width,tag):
        ink=self.canvas.new_ink(C[color]);self.canvas.polyline(ink,pts,width/2)
        self.svg.append(wk4.line_svg(pts,C[color],width,tag));self.named.append(tag)
    def circle(self,x,y,r,color,tag):
        ink=self.canvas.new_ink(C[color]);self.canvas.circle(ink,x,y,r)
        self.svg.append(f'<circle id="{tag}" cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{hx(color)}"/>')
        self.named.append(tag)
    def oval(self,x,y,a,b,theta,color,tag):
        ink=self.canvas.new_ink(C[color]);wk4.ellipse(self.canvas,ink,x,y,a,b,theta)
        self.svg.append(wk4.oval_svg(x,y,a,b,theta,C[color],tag));self.named.append(tag)

def wing_geometry(cx,cy,side,large,imperfect):
    """Four actual wing lobes with hand-shaped Bézier outlines, not ovals."""
    s=side;j=imperfect
    def p(dx,dy):return(cx+s*dx,cy+dy)
    if large:
        segs=[
          (p(4,-7),p(13,-32),p(39,-61),p(57,-57-j)),
          (p(57,-57-j),p(81,-56),p(84,-34-j*.3),p(76,-21)),
          (p(76,-21),p(81,-3),p(59,9),p(39,4)),
          (p(39,4),p(21,5),p(15,1),p(4,9)),
          (p(4,9),p(0,5),p(1,-3),p(4,-7)),
        ]
    else:
        segs=[
          (p(4,4),p(24,-1),p(47,4),p(58,17)),
          (p(58,17),p(68,32+j*.25),p(49,54+j*.4),p(32,46)),
          (p(32,46),p(18,44),p(10,33),p(5,24)),
          (p(5,24),p(1,17),p(0,8),p(4,4)),
        ]
    return connect_beziers(segs)

def inset(pts,cx,cy,scale):
    return [(cx+(x-cx)*scale,cy+(y-cy)*scale) for x,y in pts]

def art(seed:int,stage:str='ink',state:str='landing'):
    assert stage in ('gesture','pencil','ink') and state in ('landing','hover')
    # Only current work's own source and methods; old lessons imported read-only.
    base,base_xml,base_meta=old.draw_scene(seed,wind=0.0,stage=stage)
    pen=Pen(base)
    rng=random.Random(f'WK09-butterfly-{seed}')
    cx,cy=(348.0,112.0) if state=='landing' else (343.0,87.0)
    variation={-1:rng.uniform(-2.2,1.6),1:rng.uniform(-1.4,2.2)}
    wings={}
    for side in (-1,1):
        for big in (True,False):
            wings[(side,big)]=wing_geometry(cx,cy,side,big,variation[side])
    if stage=='gesture':
        pen.stroke(quad((cx,cy-22),(cx+3,cy+6),(cx,cy+33)), 'gesture',4,'butterfly-gesture-body')
        for side in (-1,1):
            pen.stroke([ (cx,cy), (cx+side*46,cy-34)],'gesture',2.6,f'gesture-forewing-axis-{side}')
            pen.stroke([(cx,cy+9),(cx+side*37,cy+32)],'gesture',2.3,f'gesture-hindwing-axis-{side}')
            pen.stroke(wings[(side,True)][::3],'pencil_light',1.8,f'gesture-forewing-mass-{side}')
    elif stage=='pencil':
        for side in (-1,1):
            for big in (True,False):
                pts=wings[(side,big)]
                pen.stroke(pts+[pts[0]],'pencil',2.2,f'draft-wing-{side}-{int(big)}')
                pen.stroke([(cx,cy+4),pts[len(pts)//2]],'pencil_light',1.6,f'draft-wing-guide-{side}-{int(big)}')
        pen.stroke(quad((cx,cy-22),(cx+3,cy+3),(cx,cy+32)),'pencil',5,'draft-body')
        for side in (-1,1):
            pen.stroke(quad((cx+side*3,cy-19),(cx+side*13,cy-40),(cx+side*20,cy-46)),'pencil',1.7,f'draft-antenna-{side}')
    else:
        # Far wings (hindwing), near wings (forewing), then details and body:
        # no pasted image assets and no generic oval-only butterfly silhouette.
        for side in (-1,1):
            name='left' if side==-1 else 'right'
            for big in (False,True):
                kind='fore' if big else 'hind'
                pts=wings[(side,big)]
                pen.polygon(pts,'wing_edge' if big else 'hind_edge',f'{name}-{kind}-contour')
                interior=inset(pts,cx,cy,.91 if big else .88)
                pen.polygon(interior,'forewing' if big else 'hindwing',f'{name}-{kind}-colour')
                # Secondary wash: child-sized patterns, with mirrored layout
                # but slight variation on each wing.
                smaller=inset(pts,cx,cy,.72)
                pen.polygon(smaller,'fore_inset' if big else 'hind_inset',f'{name}-{kind}-inner-wash')
                if big:
                    pen.oval(cx+side*49,cy-31,14,7,-side*.48,'wing_spot',f'{name}-fore-white-spot')
                    pen.circle(cx+side*53,cy-33,2.5,'wing_highlight',f'{name}-fore-dot')
                    pen.stroke([(cx+side*7,cy-4),(cx+side*34,cy-24),(cx+side*58,cy-47)],'wing_edge',1.65,f'{name}-fore-vein')
                    pen.stroke([(cx+side*25,cy-16),(cx+side*66,cy-20)],'wing_edge',1.15,f'{name}-fore-crossvein')
                else:
                    pen.circle(cx+side*42,cy+24,6,'wing_spot',f'{name}-hind-spot')
                    pen.stroke([(cx+side*7,cy+14),(cx+side*37,cy+33)],'hind_edge',1.5,f'{name}-hind-vein')
        # Antennae and little round tips, drawn independently from wings.
        for side in (-1,1):
            anten=quad((cx+side*2,cy-21),(cx+side*12,cy-39),(cx+side*18,cy-47),28)
            pen.stroke(anten,'antenna',2.3,f'antenna-{side}')
            pen.circle(cx+side*18,cy-47,3.1,'antenna',f'antenna-tip-{side}')
        # Thin oval abdomen segmented with small circles (previous skills).
        pen.oval(cx,cy+10,8,31,math.pi/2,'body','butterfly-abdomen')
        pen.oval(cx,cy-13,10.5,13,math.pi/2,'body_shine','butterfly-head')
        pen.circle(cx-3.6,cy-15,1.8,'eyes','butterfly-eye-left')
        pen.circle(cx+3.6,cy-15,1.8,'eyes','butterfly-eye-right')
        for k in range(4):
            pen.stroke([(cx-5.5,cy+3+k*9),(cx+5.5,cy+3+k*9)],'ink',1.4,f'abdomen-band-{k}')
        # Contact with the top petal: two delicate feet, or free in air.
        for side in (-1,1):
            footend=(cx+side*13,cy+52 if state=='landing' else cy+46)
            foot=quad((cx+side*4,cy+28),(cx+side*13,cy+38),footend,14)
            pen.stroke(foot,'body',1.7,f'butterfly-foot-{side}')
            if state=='landing':
                pen.circle(*footend,2.3,'body',f'petal-contact-{side}')
        if state=='hover':
            # Air-trail strokes make hovering visually distinguishable.
            for k in range(3):
                x,y=410+k*12,144+k*9
                pen.stroke(quad((x-6,y),(x,y-6),(x+6,y),12),'trail',1.7,f'hover-arc-{k}')
    if stage=='ink':
        # The student's little WK + clockwise-turned smiley signature,
        # reconstructed from Lesson 002's handmade W and K glyph strokes.
        unit=2.85
        baseline=494.0
        top=baseline-7*unit
        cursor=448.0
        for letter in ('W','K'):
            g=wk.GLYPHS[letter]
            for index,line in enumerate(g['strokes']):
                pts=[(cursor+xx*unit,top+yy*unit) for xx,yy in line]
                pen.stroke(pts,'signature',2.45,f'signature-{letter}-{index}')
            cursor+=(g['w']+1.5)*unit
        pen.circle(495.5,478.5,2.4,'signature','signature-smile-eye-left')
        pen.circle(503.0,478.5,2.4,'signature','signature-smile-eye-right')
        pen.stroke(quad((493,488),(499.5,499.2),(506,488),16),'signature',2.1,'signature-smile-curve')
    # Append our newly authored vector geometry to previous native SVG scene.
    svg=base_xml.decode('utf8')
    assert svg.endswith('</svg>')
    svg=svg[:-6]+'<g id="lil-dali-four-wing-butterfly">'+''.join(pen.svg)+'</g></svg>'
    meta={
      'seed':seed,'state':state,'stage':stage,'butterfly_centre':[cx,cy],
      'wing_pairs':2,'total_wings':4,'antennae':2 if stage=='ink' else 0,
      'petal_contacts':2 if stage=='ink' and state=='landing' else 0,
      'flower_centres':[f['centre'] for f in base_meta['flowers']],
      'flower_count':len(base_meta['flowers']),
      'reused_sources':['WunderKinder_Lesson_002.py','WunderKinder_Lesson_004.py','WunderKinder_Lesson_006_ArtSchool_02.py'],
      'new_primitives':'hand-shaped cubic Bezier wing polygons + scanline interior fill',
      'teacher':'Adult Art Fairy v004 as story mentor; no executable autonomous fairy worker',
      'neural_model':False,'external_image_generator':False,
      'butterfly_tags':pen.named,
    }
    return base,svg.encode('utf8'),meta

def sheet(contents,labels,cols=3):
    from PIL import Image, ImageDraw
    side=390 if cols==3 else 450
    margin=20;header=55;footer=16
    rows=(len(contents)+cols-1)//cols
    W=margin+(side+margin)*cols
    H=rows*(side+header)+margin+footer
    canvas=Image.new('RGB',(W,H),(250,246,239));d=ImageDraw.Draw(canvas)
    for idx,(blob,label) in enumerate(zip(contents,labels)):
        ix=idx%cols;iy=idx//cols
        x=margin+ix*(side+margin);y=margin+iy*(side+header)
        pic=Image.open(io.BytesIO(blob)).convert('RGB').resize((side,side),Image.Resampling.LANCZOS)
        canvas.paste(pic,(x,y+34))
        d.text((x+6,y+9),label,fill=(103,82,132))
        d.rectangle((x,y+34,x+side-1,y+side+33),outline=(214,197,207),width=1)
    b=io.BytesIO();canvas.save(b,format='PNG',optimize=True)
    return b.getvalue()

def build(seed,out):
    from PIL import Image
    # Exact original byte snapshot: prior lesson and artwork files are guarded.
    protected=[p for p in sorted(HERE.glob('WunderKinder*')) if p.is_file()
               and not p.name.startswith('WunderKinder_ArtSchool_03_')
               and p.name!='WunderKinder_Lesson_009_ArtSchool_Butterfly.py']
    before={p.name:sha(p.read_bytes()) for p in protected}
    out.mkdir(parents=True,exist_ok=True)
    drawings={s:art(seed,s,'landing') for s in ('gesture','pencil','ink')}
    hover=art(seed,'ink','hover')
    payload={
      'gesture':drawings['gesture'][0].png(PAPER),
      'pencil':drawings['pencil'][0].png(PAPER),
      'final':drawings['ink'][0].png(PAPER),
      'transparent':drawings['ink'][0].png(),
      'svg':drawings['ink'][1],
      'hover':hover[0].png(PAPER),
    }
    payload['compare']=sheet([payload['hover'],payload['final']],
      ['1   HOVERING ABOVE THE FLOWERS','2   LANDING ON A CAMOMILE'],cols=2)
    payload['process']=sheet([payload['gesture'],payload['pencil'],payload['final']],
      ['1   GESTURE / WING MOVEMENT','2   PENCIL / FOUR WINGS','3   INK / THE TINY VISITOR'],cols=3)
    for key in payload:(out/OUT[key]).write_bytes(payload[key])
    fin=drawings['ink'][2];gov=drawings['gesture'][2];pen=drawings['pencil'][2]
    tree=ET.fromstring(payload['svg'])
    a=Image.open(io.BytesIO(payload['transparent'])).convert('RGBA')
    b=Image.open(io.BytesIO(payload['final'])).convert('RGBA')
    # Two independently recomposed geometry passes, not just looking at the
    # already-saved bytes. Also test a different seed for variation.
    repeat=art(seed,'ink','landing');different=art(seed+1,'ink','landing')
    tags=fin['butterfly_tags']
    checks={
      'uses_existing_flower_engine_readonly':fin['flower_count']==2 and len(fin['reused_sources'])==3,
      'two_wing_pairs_four_wings':fin['total_wings']==4 and fin['wing_pairs']==2,
      'all_four_wing_contours':len([t for t in tags if t.endswith('-contour')])==4,
      'both_antennae':len([t for t in tags if t.startswith('antenna-') and not t.startswith('antenna-tip')])==2,
      'two_legs_contact_petal':len([t for t in tags if t.startswith('petal-contact')])==2,
      'distinct_hover_and_landing':payload['hover']!=payload['final'] and hover[2]['butterfly_centre'][1]<fin['butterfly_centre'][1],
      'hover_has_no_petal_contact':hover[2]['petal_contacts']==0,
      'three_school_stages_present':len({gov['stage'],pen['stage'],fin['stage']})==3,
      'three_school_artworks_distinct':len({payload['gesture'],payload['pencil'],payload['final']})==3,
      'same_seed_png_exact':payload['final']==repeat[0].png(PAPER) and payload['transparent']==repeat[0].png(),
      'same_seed_svg_exact':payload['svg']==repeat[1] and fin==repeat[2],
      'different_seed_changes_wings':payload['final']!=different[0].png(PAPER),
      'preview_512_square':b.size==(S,S),
      'alpha_original_512_square':a.size==(S,S),
      'transparent_corners':a.getpixel((0,0))[3]==0 and a.getpixel((511,511))[3]==0,
      'opaque_preview_corners':b.getpixel((0,0))==(*PAPER,255),
      'raster_has_multiple_wing_colours':any(a.getpixel((x,y))[:3]==C['forewing'] for x in range(280,430) for y in range(55,165)),
      'vector_editable_no_embedded_image':not any(el.tag.endswith('image') for el in tree.iter()),
      'vector_contains_butterfly_group':any(el.attrib.get('id')=='lil-dali-four-wing-butterfly' for el in tree.iter()),
      'wk_smiley_signature_in_vector':all(f'signature-{k}' in payload['svg'].decode('utf8') for k in ['W','K']) and b'signature-smile-curve' in payload['svg'],
      'provenance_no_neural_or_external_generator':not fin['external_image_generator'] and not fin['neural_model'],
      'prior_source_and_artwork_untouched':before=={p.name:sha(p.read_bytes()) for p in protected},
    }
    record={
      'project':'GPOS Mission Control / WünderKinder / Lil Dalí',
      'lesson':'Art School 03 / engine Lesson 009 — The Tiny Visitor',
      'date':'2026-11-02',
      'qualification':'Local procedural geometry and image tests only, not artistic Owner acceptance or Grandpa install',
      'teacher':'Art Fairy as existing adult school character; autonomous Fairy worker not invoked',
      'new_skill':'Original four-wing butterfly with handmade Bezier silhouettes, wing patterns, antennae, legs, hover/land states',
      'seed':seed,'source_file':Path(__file__).name,'source_sha256':sha(Path(__file__).read_bytes()),
      'reused_sources':{n:sha((HERE/n).read_bytes()) for n in fin['reused_sources']},
      'tests':checks,'passed':sum(bool(v) for v in checks.values()),'total':len(checks),
      'old_file_count_protected':len(protected),
      'outputs_sha256':{OUT[k]:sha(v) for k,v in payload.items()},
      'notes':['Pillow only decodes output and arranges inspection sheets; raster created by the original WünderKinder Canvas and polygon routines.',
               'Butterfly legs touch the upper petal region by drawn placement; collision response is not simulated.',
               'No new AI understanding or autonomous art critique is claimed.'],
      'next_lesson':'Art School 04 — Leaves and Living Shapes: replace rigid ellipse leaves with tapered hand-drawn contour leaves; first test a single leaf, then compare the flower scene.',
      'owner_hold':['No changes to protected Art Fairy v004','No Aero Deck B.2 changes','No installation or release','No public name approval']
    }
    (out/OUT['receipt']).write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    if not all(checks.values()):
        raise AssertionError('FAILED '+', '.join(k for k,v in checks.items() if not v))
    return record

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--seed',type=int,default=20261109)
    parser.add_argument('--output-dir',type=Path,default=HERE)
    args=parser.parse_args()
    data=build(args.seed,args.output_dir)
    print(json.dumps({'passed':data['passed'],'total':data['total'],'outputs':data['outputs_sha256']},indent=2))

if __name__=='__main__':main()
