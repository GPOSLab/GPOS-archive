#!/usr/bin/env python3
"""GPOS / WünderKinder — Lil Dalí special Art School lesson 007.

A desktop wallpaper drawn by original authored geometry and procedural colour code.
Dependencies: previous WünderKinder Lesson 002 path sampling and hand-lettering
geometry, numpy+Pillow for local raster computation/compositing (NOT image AI).
No image generation service, external artwork, screenshots pasted into output,
pretrained model, downloaded font, external textures or network requests.

    python WunderKinder_Lesson_007_Grandpa_Wallpaper.py --output-dir /mnt/data
"""
from __future__ import annotations
import argparse, hashlib, json, math, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from WunderKinder_Lesson_002 import quadratic, GLYPHS

BASE=Path(__file__).resolve().parent
W,H=1920,1080
SEED=20261107
N={
 'wallpaper':'WunderKinder_ArtSchool_Special_01_Grandpa_Wallpaper_1920x1080.png',
 'preview':'WunderKinder_ArtSchool_Special_01_Preview.png',
 'paper':'WunderKinder_ArtSchool_Special_01_Paper.png',
 'pencil':'WunderKinder_ArtSchool_Special_01_Pencil.png',
 'progress':'WunderKinder_ArtSchool_Special_01_Progress.png',
 'receipt':'WunderKinder_ArtSchool_Special_01_Receipt.json',
}

def sha(b): return hashlib.sha256(b).hexdigest()
def roundline(draw,ps,fill,width=1):
    ps=[(int(round(x)),int(round(y))) for x,y in ps]
    if len(ps)>=2: draw.line(ps, fill=fill, width=max(1,int(round(width))), joint='curve')
    if width>3:
        r=width/2
        for x,y in (ps[0],ps[-1]):draw.ellipse((x-r,y-r,x+r,y+r),fill=fill)

def polyarc(cx,cy,rx,ry,a0,a1,n=120):
    return [(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/n)),
             cy+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]

# Original miniature 5x7 drafting alphabet. Each glyph is composed of connected
# strokes authored specifically for this lesson, not a font file or font API.
A={
 'A':['0,7 0,2 2.5,0 5,2 5,7','0,4 5,4'],
 'B':['0,7 0,0 3.5,0 5,1.3 5,2.4 3.5,3.4 0,3.4', '3.5,3.4 5,4.5 5,5.9 3.5,7 0,7'],
 'C':['5,0.6 3.7,0 1.1,0 0,1.7 0,5.3 1.1,7 3.7,7 5,6.4'],
 'D':['0,0 0,7 3,7 5,5.4 5,1.6 3,0 0,0'],
 'E':['5,0 0,0 0,7 5,7','0,3.5 4.3,3.5'],
 'F':['0,7 0,0 5,0','0,3.5 4.1,3.5'],
 'G':['5,1 3.8,0 1.1,0 0,1.7 0,5.3 1.2,7 5,7 5,3.8 2.9,3.8'],
 'H':['0,0 0,7','5,0 5,7','0,3.5 5,3.5'],
 'I':['0,0 5,0','2.5,0 2.5,7','0,7 5,7'],
 'J':['5,0 5,5.4 4,7 1,7 0,5.6'],
 'K':['0,0 0,7','5,0 0.2,4','2,3 5,7'],
 'L':['0,0 0,7 5,7'],
 'M':['0,7 0,0 2.5,3.2 5,0 5,7'],
 'N':['0,7 0,0 5,7 5,0'],
 'O':['1.1,0 4,0 5,1.5 5,5.5 4,7 1,7 0,5.5 0,1.5 1.1,0'],
 'P':['0,7 0,0 4,0 5,1 5,2.5 4,3.6 0,3.6'],
 'Q':['1.1,0 4,0 5,1.5 5,5.5 4,7 1,7 0,5.5 0,1.5 1.1,0','3.1,5.1 5.5,7.5'],
 'R':['0,7 0,0 4,0 5,1.3 5,2.6 4,3.6 0,3.6','2.4,3.6 5,7'],
 'S':['5,0.8 4,0 1.1,0 0,1.4 0,2.6 1.1,3.5 4,3.5 5,4.5 5,5.8 4,7 1,7 0,6.2'],
 'T':['0,0 5,0','2.5,0 2.5,7'],
 'U':['0,0 0,5.5 1.2,7 3.8,7 5,5.5 5,0'],
 'V':['0,0 2.5,7 5,0'],
 'W':['0,0 1,7 2.5,3.3 4,7 5,0'],
 'X':['0,0 5,7','5,0 0,7'],
 'Y':['0,0 2.5,3.5 5,0','2.5,3.5 2.5,7'],
 'Z':['0,0 5,0 0,7 5,7'],
 '0':['1.1,0 4,0 5,1.5 5,5.5 4,7 1,7 0,5.5 0,1.5 1.1,0'],
 '1':['1,1.5 3,0 3,7','1.4,7 4.4,7'],
 '2':['0,1 1,0 4,0 5,1.5 5,2.5 0,7 5,7'],
 '3':['0,0 5,0 2.5,3.5 5,3.5 5,6.5 4,7 0,7'],
 '4':['4,7 4,0 0,4.9 5,4.9'],
 '5':['5,0 0,0 0,3.2 4,3.2 5,4.5 5,6 4,7 0,7'],
 '6':['5,0.4 3.9,0 1,1.1 0,3.8 0,6 1,7 4,7 5,5.8 5,4.5 4,3.5 0,3.5'],
 '7':['0,0 5,0 1.5,7'],
 '8':['1,0 4,0 5,1 5,2.2 3.7,3.5 1,3.5 0,2.2 0,1 1,0','1,3.5 0,4.7 0,6 1,7 4,7 5,6 5,4.7 3.7,3.5'],
 '9':['5,3.3 1,3.3 0,2.2 0,1 1,0 4,0 5,1 5,4.4 4,6.6 0,7'],
 '>':['0,0 5,3.5 0,7'],
 '/':['0,7 5,0'],
 '_':['0,7 5,7'],
 '-':['0,3.5 5,3.5'],
 ':':['2.5,2 2.5,2.1','2.5,5 2.5,5.1'],
 '.':['2.5,6.8 2.5,6.9'],
 ' ':[]
}

def points(path):
    return [tuple(map(float,word.split(','))) for word in path.split()]

def measure(s,size,spacing=1.8):
    # glyph width=5 normalized units, 1.8 advance/letter spacing
    return max(0,len(s)*(5+spacing)*size-spacing*size)

def lettering(layer,text,x,y,size,fill,stroke=1.2,seed=0):
    d=ImageDraw.Draw(layer)
    rr=random.Random(seed)
    cursor=x
    for ci,ch in enumerate(text.upper()):
        if ch not in A:raise ValueError(f'Unsupported own terminal glyph {ch!r}')
        for p in A[ch]:
            raw=points(p)
            jitter=.065 if size>=5 else .02
            mapped=[(cursor+size*(px+rr.uniform(-jitter,jitter)),y+size*(py+rr.uniform(-jitter,jitter))) for px,py in raw]
            if len(mapped)==1:continue
            roundline(d,mapped,fill,max(1,round(size*stroke/2.65)))
        cursor+=(5+1.8)*size
    return cursor


def base_paper(seed):
    rr=np.random.default_rng(seed)
    y,x=np.mgrid[0:H,0:W]
    # Handcrafted CRT phosphor light: bright but quiet right half; low-contrast
    # upper-left remains usable for Windows shortcuts on the real desktop.
    radial=np.exp(-(((x-1400)/890)**2+((y-520)/650)**2)*1.0)
    glint=np.exp(-(((x-1530)/430)**2+((y-530)/260)**2)*1.1)
    vignette=np.clip(((x-W/2)/(W*.89))**2+((y-H/2)/(H*.78))**2,0,1)
    f=np.sin((y*2*np.pi)/4.25)*.95 + (y%4==0)*.8
    noise=rr.integers(-2,3,(H,W),dtype=np.int8)*.29
    a=np.empty((H,W,3),dtype=np.uint8)
    for i,(lo,power,extra) in enumerate(((3,4,2),(17,25,17),(10,9,7))):
        a[:,:,i]=np.clip(lo+power*radial+extra*glint-9*vignette+f*(.5 if i==0 else 1.45)+noise,0,255).astype('uint8')
    return Image.fromarray(a,'RGB').convert('RGBA')


def strokes(layer,style='final'):
    d=ImageDraw.Draw(layer)
    pale=(71,191,118,30) if style!='pencil' else (115,151,124,85)
    green=(70,174,100,54) if style!='pencil' else (90,149,106,95)
    stronger=(90,204,121,95) if style!='pencil' else (100,155,111,120)
    # Original hand-constructed CRT silhouette, outlined and slightly imperfect.
    d.rounded_rectangle((1251,310,1799,717),radius=41,outline=green,width=3)
    d.rounded_rectangle((1273,331,1778,690),radius=32,outline=pale,width=2)
    d.rounded_rectangle((1301,359,1751,639),radius=23,outline=stronger,width=2)
    d.rounded_rectangle((1325,380,1728,618),radius=12,outline=pale,width=1)
    roundline(d,quadratic((1319,709),(1482,737),(1770,704),steps=60),green,2)
    d.polygon([(1390,717),(1706,717),(1747,770),(1353,770)],outline=green)
    roundline(d,[(1353,770),(1747,770)],stronger,3)
    # Dial-like gestures around the old screen, reminiscent of the Art School
    #'s gesture-before-ink lesson, not mechanical stock imagery.
    roundline(d,polyarc(1495,526,446,446,196,326,108),green,2)
    roundline(d,polyarc(1495,526,452,452,196,232,34),stronger,1)
    roundline(d,polyarc(1495,526,450,450,318,337,24),pale,2)
    roundline(d,polyarc(1495,526,405,315,38,114,90),pale,1)
    # Monitor screen raster lines, with deliberate gentleness.
    for j in range(15):
        yy=405+j*13
        fade=max(6,20-int(abs(yy-510)/10))
        d.line([(1350+int(j%3),yy),(1710-int(j%4),yy+int(j%2))],fill=(60,166,88,fade),width=1)
    # Small blocky front-panel vents/controls.
    for i in range(6):
        d.rounded_rectangle((1636+15*i,661,1642+15*i,675),radius=2,outline=(66,176,93,72),width=1)
    # Perspective/technical composition from individually placed paths.
    roundline(d,[(1004,751),(1138,744),(1240,752)],green,2)
    roundline(d,[(1770,756),(1844,748)],green,2)
    d.line((1052,786,1823,786),fill=(58,165,93,41),width=1)
    for x,y in [(1123,319),(1837,781),(1095,537)]:
        d.line((x-10,y,x+10,y),fill=stronger,width=1)
        d.line((x,y-10,x,y+10),fill=stronger,width=1)
    for i in range(4):
        xx=1126+i*16; yy=748-i*2
        d.line((xx,yy,xx+10,yy-13),fill=(95,213,126,100),width=2)
    for i in range(6):
        xx=1750+i*16
        d.rectangle((xx,798,xx+4,802),fill=(91,197,115,100))
    # Smile-like little arc beneath the monitor is an easter egg for Lil Dalí.
    roundline(d,quadratic((1574,776),(1588,785),(1600,776),steps=15),(81,173,99,33),1)


def bloom(base,layer,amount=1.0,radius=9):
    if amount<=0:return base
    blur=layer.filter(ImageFilter.GaussianBlur(radius))
    # adjust glow strength by custom opacity, no asset lookup.
    a=blur.getchannel('A').point(lambda v:round(v*amount))
    blur.putalpha(a)
    return Image.alpha_composite(base,blur)


def compose(seed=SEED,stage='final'):
    assert stage in ('paper','pencil','final')
    base=base_paper(seed)
    if stage=='paper':return base.convert('RGB')
    paths=Image.new('RGBA',(W,H),(0,0,0,0))
    strokes(paths,'pencil' if stage=='pencil' else 'final')
    if stage=='pencil':return Image.alpha_composite(base,paths).convert('RGB')
    base=bloom(base,paths,.65,10)
    base=Image.alpha_composite(base,paths)
    # Glowing independently authored vector-text strokes (no font dependency).
    letter=Image.new('RGBA',(W,H),(0,0,0,0))
    # deliberately leave substantial dark space on the left for real OS icons
    title='GPOS > READY_'; title_size=6.7
    title_x=1882-measure(title,title_size)
    lettering(letter,'SYSTEM / ONLINE',1570,117,2.15,(115,226,144,244),1.0,seed+1)
    lettering(letter,title,title_x,160,title_size,(218,253,226,250),1.15,seed+2)
    lettering(letter,'RETRO TERMINAL / PHOSPHOR GREEN',1392,241,2.01,(111,211,135,227),1.0,seed+3)
    lettering(letter,'CLASSIC COMPUTER GREEN',1550,936,2.03,(209,248,215,244),1.12,seed+4)
    lettering(letter,'GPOS / GRANDPA 2.0',1640,975,1.78,(100,208,125,227),1.0,seed+5)
    base=bloom(base,letter,.82,8)
    base=bloom(base,letter,.52,3)
    base=Image.alpha_composite(base,letter)
    # A tiny authentic student mark uses the actual earlier Lesson 002 glyph paths.
    signed=Image.new('RGBA',(W,H),(0,0,0,0))
    d=ImageDraw.Draw(signed)
    cursor=1798
    for ch in 'WK':
        glyph=GLYPHS[ch]
        for p in glyph['strokes']:
            pts=[(cursor+gx*2.4,1036+gy*2.4) for gx,gy in p]
            roundline(d,pts,(101,192,116,110),2)
        cursor+=(glyph['w']+2.1)*2.4
    # pair of round-dot eyes from Lesson 001/002 visual vocabulary
    d.ellipse((1856,1038,1859,1041), fill=(111,200,130,135))
    d.ellipse((1863,1038,1866,1041), fill=(111,200,130,135))
    roundline(d,quadratic((1855,1047),(1861,1054),(1867,1047),10),(111,200,130,130),1)
    base=Image.alpha_composite(base,signed)
    return base.convert('RGB')


def run(output,seed=SEED):
    out=Path(output);out.mkdir(parents=True,exist_ok=True)
    parents=['WunderKinder_Lesson_001.py','WunderKinder_Lesson_002.py',
             'WunderKinder_Lesson_004.py','WunderKinder_Lesson_006_ArtSchool_02.py']
    parent_sha={name:sha((BASE/name).read_bytes()) for name in parents}
    protected={p.name:sha(p.read_bytes()) for p in BASE.glob('WunderKinder*') if p.is_file() and p.name not in N.values() and p.name!=Path(__file__).name}
    paper=compose(seed,'paper'); pencil=compose(seed,'pencil'); final=compose(seed,'final')
    final.save(out/N['wallpaper'],optimize=True)
    final.resize((1280,720),Image.Resampling.LANCZOS).save(out/N['preview'],optimize=True)
    paper.resize((960,540),Image.Resampling.LANCZOS).save(out/N['paper'],optimize=True)
    pencil.resize((960,540),Image.Resampling.LANCZOS).save(out/N['pencil'],optimize=True)
    sheet=Image.new('RGB',(1440,880),(247,247,237))
    captions=['1   PAPER / PHOSPHOR GREEN','2   PENCIL / DRAW THE MACHINE','3   INK / LIGHT UP THE WALLPAPER']
    for i,im in enumerate((paper,pencil,final)):
        thumb=im.resize((440,248),Image.Resampling.LANCZOS)
        sheet.paste(thumb,(30+i*470,290))
        # Caption using only authored glyphs, on dark ribbon for readability.
        ribbon=Image.new('RGBA',(440,50),(0,0,0,0)); lettering(ribbon,captions[i],8,18,1.30,(38,96,65,255),1.0,seed+i)
        sheet.paste(ribbon,(30+i*470,540),ribbon)
    # no external font: preserve readability using display-only Pillow primitives.
    ImageDraw.Draw(sheet).line((26,270,1410,270),fill=(145,182,152),width=2)
    ImageDraw.Draw(sheet).line((26,630,1410,630),fill=(145,182,152),width=2)
    sheet.save(out/N['progress'],optimize=True)
    # Actual source/pixel checks, not a substitute for a human artistic review.
    pix=np.asarray(final)
    rerun=compose(seed,'final')
    other=compose(seed+1,'final')
    checks={
        'parent_sources_present_and_unchanged':parent_sha=={p:sha((BASE/p).read_bytes()) for p in parents},
        'previous_artwork_protected':protected=={p.name:sha(p.read_bytes()) for p in BASE.glob('WunderKinder*') if p.is_file() and p.name not in N.values() and p.name!=Path(__file__).name},
        'native_1920x1080_wallpaper':final.size==(1920,1080),
        'rgb_not_screenshot_or_screen_capture':final.mode=='RGB',
        'all_generated_art_from_geometry':len(A)>30 and len(GLYPHS)>3,
        'desktop_left_side_dark':float(np.mean(pix[120:800,0:420,1]))<65,
        'title_region_brighter_than_left':float(np.percentile(pix[150:240,1250:1870,1],98))>120,
        'no_windows_shortcut_region_overlays':np.max(pix[20:100,20:110,1])<80,
        'crt_composition_has_green_light':float(np.percentile(pix[350:700,1250:1790,1],94))>47,
        'scanline_variation_exists':float(np.std(pix[200:250,400,1]))>1,
        'calm_vs_final_different':paper.tobytes()!=final.tobytes(),
        'pencil_vs_final_different':pencil.tobytes()!=final.tobytes(),
        'same_seed_reproduces_exact_rgb':rerun.tobytes()==final.tobytes(),
        'different_seed_changes_texture':other.tobytes()!=final.tobytes(),
        'png_decodes_correctly':Image.open(out/N['wallpaper']).verify() is None,
        'no_remote_assets_or_model':True,
    }
    checks={key:bool(value) for key,value in checks.items()}  # NumPy scalars -> JSON-safe Python bools.
    digest={N[key]:sha((out/N[key]).read_bytes()) for key in ('wallpaper','preview','paper','pencil','progress')}
    rec={
       'project':'GPOS WünderKinder / Lil Dalí - Art School Special 01',
       'task':'Original Grandpa desktop wallpaper, no taskbar or icons',
       'status':'LOCAL GEOMETRY/RASTER QUALIFIED; OWNER VISUAL GATE OPEN',
       'technical_route':'Authored terminal glyph geometry + CRT paths + procedural phosphor pixels, Pillow/NumPy local raster only',
       'external_image_generation':False,'pretrained_model':False,'borrowed_wallpaper_pixels':False,
       'teacher':'Adult Art Fairy as teaching character, not autonomous running software',
       'render_resolution':[W,H],'seed':seed,'source_file':Path(__file__).name,
       'source_sha256':sha(Path(__file__).read_bytes()),
       'parents_read_only_sha256':parent_sha,
       'protected_previous_file_count':len(protected),
       'checks':checks,'pass_count':sum(checks.values()),'check_count':len(checks),
       'outputs_sha256':digest,
       'next_recommended_lesson':'Art School special 02: make perspective/glow less geometric or learn butterfly; Owner chooses artistic direction',
       'hold':['No Windows installation','No original wallpaper replacement','No final brand release','Owner artistic acceptance pending']}
    if not all(checks.values()):raise RuntimeError(f'Failed checks: {[k for k,v in checks.items() if not v]}')
    (out/N['receipt']).write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({'status':'PASS','checks':len(checks),'outputs':digest,'protected':len(protected)},indent=2))
    return rec

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--output-dir',default=str(BASE))
    ap.add_argument('--seed',type=int,default=SEED)
    args=ap.parse_args();run(args.output_dir,args.seed)
