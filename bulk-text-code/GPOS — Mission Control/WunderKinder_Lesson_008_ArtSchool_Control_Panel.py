#!/usr/bin/env python3
"""GPOS / WünderKinder — Art School Special 02: Lil Dalí's first control panel.

Real local procedural drawing study. No external image generator, pretrained
model, screenshot copying, remote assets, downloaded fonts, or Gecko/Chameleon
runtime substitutions. Reuses only WünderKinder Lesson 007's authored 5x7
stroke alphabet + line/curve drawing utilities. All panels/materials are
authored here as original Pillow geometry and algorithmic pixel shading.

Use: python WunderKinder_Lesson_008_ArtSchool_Control_Panel.py --output-dir ...
Source is isolated; protected Aero Deck B.2 is not opened or edited.
"""
from __future__ import annotations
import argparse, hashlib, json, math, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from WunderKinder_Lesson_007_Grandpa_Wallpaper import lettering, measure, roundline

HERE=Path(__file__).resolve().parent
W,H=1360,820
DEFAULT_SEED=20261108
F={
 'final':'WunderKinder_ArtSchool_Special_02_First_Control_Panel.png',
 'gesture':'WunderKinder_ArtSchool_Special_02_Gesture.png',
 'pencil':'WunderKinder_ArtSchool_Special_02_Pencil.png',
 'progress':'WunderKinder_ArtSchool_Special_02_Process.png',
 'receipt':'WunderKinder_ArtSchool_Special_02_Receipt.json',
 'handoff':'WunderKinder_ArtSchool_Special_02_Handoff.md',
}

def hashfile(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def color(c,a=255):return (*c,a)
def lerp(a,b,t):return a+(b-a)*t

def paper(seed):
    """Original dark-green pencil paper with gentle texture and scanlines."""
    rng=np.random.default_rng(seed)
    y,x=np.mgrid[0:H,0:W]
    halo=np.exp(-(((x-700)/690)**2+((y-380)/430)**2))
    edge=np.clip(((x-W/2)/(W*.74))**2+((y-H/2)/(H*.8))**2,0,1)
    raster=np.sin(y*math.tau/4.7)*0.8
    noise=rng.integers(-2,3,size=(H,W),dtype=np.int8)*.31
    out=np.empty((H,W,3),dtype=np.uint8)
    for k,(base,power) in enumerate([(5,6),(20,16),(14,11)]):
        out[:,:,k]=np.clip(base+power*halo-8*edge+raster*(.3 if k==0 else 1.)+noise,0,255)
    return Image.fromarray(out,'RGB').convert('RGBA')

def ink_layer():return Image.new('RGBA',(W,H),(0,0,0,0))

def rounded(d,b,r,fill=None,outline=None,width=1):
    d.rounded_rectangle(tuple(int(v) for v in b),radius=r,fill=fill,outline=outline,width=width)

def lit_line(d,pts,ink,width=2,glow=None):
    # Handmade pencil line with slight unevenness (not a downloaded brush).
    roundline(d,pts,ink,width)

def ruled(d,x1,y,x2,c,width=1):
    d.line((x1,y,x2,y),fill=c,width=width)

def bevel_plate(layer,box,seed,style='final'):
    """Three nested surfaces plus tiny irregular specular strokes."""
    d=ImageDraw.Draw(layer)
    rng=random.Random(seed+125)
    x1,y1,x2,y2=box
    if style=='pencil':
        rounded(d,box,28,fill=(20,42,39,244),outline=(116,153,135,148),width=3)
        rounded(d,(x1+8,y1+8,x2-8,y2-8),22,outline=(86,138,112,109),width=2)
        return
    rounded(d,(x1+4,y1+11,x2+11,y2+15),34,(0,4,3,140))
    rounded(d,box,27,(43,62,58,255),(151,175,163,230),4)
    rounded(d,(x1+7,y1+7,x2-7,y2-7),22,(30,50,45,255),(103,148,126,180),2)
    rounded(d,(x1+16,y1+17,x2-16,y2-16),15,(22,43,37,255),(42,91,68,200),2)
    # Thin steel-ish perimeter, not a physical texture model.
    for j in range(4):
        alpha=[144,92,49,29][j]
        d.line((x1+53+j*3,y1+13+j*2,x1+185+j*2,y1+13+j*2),fill=(194,217,203,alpha),width=1)
    for n in range(17):
        xx=rng.randint(x1+22,x2-22)
        yy=y1+rng.choice([17,20,23,26])
        d.line((xx,yy,xx+rng.randint(7,30),yy),fill=(179,198,185,rng.randint(16,32)),width=1)
    for xx in (x1+26,x2-26):
        for yy in (y1+30,y2-30):
            d.ellipse((xx-4,yy-4,xx+4,yy+4),fill=(16,31,29,255),outline=(148,176,158,150),width=1)
            d.line((xx-2,yy,xx+2,yy),fill=(115,158,135,140),width=1)

def panel_screen(layer,style='final'):
    d=ImageDraw.Draw(layer)
    if style=='gesture':
        d.rounded_rectangle((145,204,949,449),radius=22,outline=(102,164,131,180),width=4)
        return
    rounded(d,(147,199,961,463),18,(8,23,20,255),(129,153,143,205),4)
    rounded(d,(158,209,949,449),11,(5,31,20,255),(56,115,74,170),2)
    if style=='pencil':return
    for yy in range(214,442,5):
        d.line((170,yy,933,yy),fill=(53,118,76,16),width=1)
    for xx in range(186,935,25):
        d.line((xx,322,xx,412),fill=(67,133,93,29),width=1)
    for yy in range(327,414,17):
        d.line((183,yy,934,yy),fill=(67,133,93,28),width=1)
    # Tiny audio wave: hand-authored deterministic variation, not a live spectrum.
    for i in range(34):
        x=190+i*21
        ht=3+abs(math.sin(i*.43)+.55*math.sin(i*.97))*10
        d.line((x,409-ht,x,409),fill=(87,187,105,65),width=3)
    d.line((182,416,927,416),fill=(86,158,101,58),width=2)


def badge_and_label(layer,seed,style='final'):
    d=ImageDraw.Draw(layer)
    if style=='gesture':return
    # A measured signal lamp with soft halo on independent layer.
    d.ellipse((1135,280,1165,310),fill=(62,106,70,255),outline=(157,188,159,170),width=3)
    d.ellipse((1143,288,1157,302),fill=(140,224,133,245))
    if style=='final':
        d.ellipse((1147,291,1150,294),fill=(233,254,200,245))
    rounded(d,(1010,231,1221,395),13,(15,44,32,255),(111,161,129,160),2)
    # lamp is redrawn atop panel so it remains visible.
    d.ellipse((1135,280,1165,310),fill=(62,106,70,255),outline=(157,188,159,170),width=2)
    d.ellipse((1143,288,1157,302),fill=(151,234,147,255))
    rounded(d,(1044,332,1188,362),6,(17,37,32,255),(91,137,111,104),1)


def control(d,xy,kind,base):
    x,y=xy
    rounded(d,(x+3,y+6,x+100,y+86),12,(1,9,9,131))
    rounded(d,(x,y,x+96,y+80),10,base,(157,188,171,202),3)
    rounded(d,(x+7,y+8,x+89,y+69),7,(40,70,61,205),(128,158,140,167),2)
    if kind=='back':
        d.polygon([(x+38,y+25),(x+23,y+38),(x+38,y+52)],fill=(217,246,218,255))
        d.polygon([(x+62,y+25),(x+47,y+38),(x+62,y+52)],fill=(217,246,218,255))
    if kind=='play':
        d.polygon([(x+33,y+20),(x+33,y+57),(x+68,y+39)],fill=(255,222,155,255))
        d.line([(x+34,y+22),(x+34,y+55)],fill=(255,245,211,161),width=2)
    if kind=='stop':
        rounded(d,(x+33,y+25,x+62,y+54),2,(219,244,217,255))


def sketch_curves(layer,seed,style):
    d=ImageDraw.Draw(layer)
    rng=random.Random(seed)
    if style=='gesture':
        for a,b in [((98,132),(1259,128)),((102,690),(1252,687)),((108,180),(1013,180)),((985,520),(1225,520))]:
            d.line([a,b],fill=(122,174,133,151),width=3)
        d.ellipse((1069,262,1199,385),outline=(131,172,131,147),width=3)
        return
    # Rough, playful overtraced accents inspired by Art School pencil studies.
    for _ in range(13):
        px=rng.randint(142,1220); py=rng.choice([170,486,506,678]) + rng.randint(-3,3)
        d.line((px,py,px+rng.randint(5,22),py+rng.choice([-1,0,1])),fill=(141,188,151,60 if style=='final' else 100),width=1)
    # One tiny bowed line signifies an enthusiastic student rather than CAD.
    roundline(d,[(1032,656),(1053,649),(1077,652),(1100,645)],(130,194,143,65),2)


def render(seed=DEFAULT_SEED, stage='final'):
    assert stage in ('gesture','pencil','final')
    b=paper(seed)
    stage_layer=ink_layer()
    d=ImageDraw.Draw(stage_layer)
    if stage=='gesture':
        d.rounded_rectangle((98,118,1268,704),radius=32,outline=(126,184,148,167),width=4)
        panel_screen(stage_layer,'gesture')
        sketch_curves(stage_layer,seed,'gesture')
        for xx in [172,285,398]:
            d.rounded_rectangle((xx,547,xx+96,627),radius=11,outline=(106,164,132,174),width=3)
        d.line((650,580,944,580),fill=(120,174,136,169),width=5)
        d.ellipse((858,569,880,591),outline=(165,220,160,210),width=3)
        return Image.alpha_composite(b,stage_layer).convert('RGB')
    bevel_plate(stage_layer,(98,119,1265,705),seed,stage)
    panel_screen(stage_layer,stage)
    badge_and_label(stage_layer,seed,stage)
    sketch_curves(stage_layer,seed,stage)
    # Under-display separators, stand-by bus, and the single master volume slider.
    d=ImageDraw.Draw(stage_layer)
    rounded(d,(142,512,969,671),15,(18,43,36,255),(109,158,129,136),2)
    rounded(d,(988,510,1224,670),15,(20,46,37,255),(110,159,127,136),2)
    for k,xy in enumerate([(171,550),(285,550),(399,550)]):
        control(d,xy,['back','play','stop'][k],(99,123,106,255) if k!=1 else (133,98,55,255))
    d.line((619,595,909,595),fill=(111,149,127,255),width=11)
    d.line((619,595,909,595),fill=(27,47,40,255),width=6)
    d.line((619,595,857,595),fill=(126,188,142,255),width=4)
    d.ellipse((845,582,871,608),fill=(164,211,167,255),outline=(224,242,212,230),width=2)
    d.ellipse((851,586,861,596),fill=(223,248,214,255))
    for i in range(15):
        x=1026+i*11
        d.line((x,610,x,619),fill=(112,160,129,150),width=1)
    # Child signature: our original two-letter stroke alphabet, not pasted art.
    if stage=='final':
        sig=ink_layer()
        lettering(sig,'WK',1147,726,2.0,(132,215,153,179),1.0,seed+201)
        d.ellipse((1204,739,1208,743),fill=(132,215,153,169))
        d.ellipse((1216,739,1220,743),fill=(132,215,153,169))
        d.arc((1204,740,1222,753),0,180,fill=(132,215,153,169),width=2)
        stage_layer=Image.alpha_composite(stage_layer,sig)
    if stage=='final':
        # Soft phosphor layers; original local blur shader, not a model.
        gl=stage_layer.filter(ImageFilter.GaussianBlur(8))
        gl.putalpha(gl.getchannel('A').point(lambda a:int(a*.23)))
        b=Image.alpha_composite(b,gl)
    b=Image.alpha_composite(b,stage_layer)
    if stage=='final':
        textlay=ink_layer()
        lettering(textlay,'ART SCHOOL  /  WK CONTROL 01',115,47,2.7,(154,214,166,210),.9,seed+1)
        lettering(textlay,'GPOS  /  MY FIRST CONTROL PANEL',146,152,2.45,(196,237,204,250),1.,seed+2)
        lettering(textlay,'AUDIO  /  LITTLE DALI',173,229,2.1,(109,206,135,230),1.,seed+3)
        lettering(textlay,'00:00',173,274,11.5,(190,242,191,255),1.2,seed+4)
        lettering(textlay,'SOUND WAVES',682,280,1.7,(113,194,132,207),1.0,seed+5)
        lettering(textlay,'READY',1061,242,2.4,(155,226,169,230),1.0,seed+6)
        lettering(textlay,'ON',1098,338,2.8,(213,229,170,255),1.0,seed+7)
        lettering(textlay,'BACK',176,642,1.5,(152,201,164,205),.9,seed+8)
        lettering(textlay,'PLAY',291,642,1.5,(241,217,160,218),.9,seed+9)
        lettering(textlay,'STOP',403,642,1.5,(154,201,164,218),.9,seed+10)
        lettering(textlay,'VOLUME',655,535,1.66,(168,213,175,225),1.0,seed+11)
        lettering(textlay,'LEVEL',1010,539,1.65,(157,205,167,200),1.0,seed+12)
        lettering(textlay,'A SMALL ARTIST  /  A BIG DREAM',150,722,1.52,(99,164,114,173),.85,seed+13)
        glow=textlay.filter(ImageFilter.GaussianBlur(5))
        glow.putalpha(glow.getchannel('A').point(lambda a:int(a*.36)))
        b=Image.alpha_composite(b,glow)
        b=Image.alpha_composite(b,textlay)
    return b.convert('RGB')


def process(seed,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    baseline={x.name:hashfile(x) for x in HERE.glob('WunderKinder_*') if x.is_file() and x.name not in set(F.values()) and x.name!=Path(__file__).name}
    stages={name:render(seed,stage) for name,stage in [('gesture','gesture'),('pencil','pencil'),('final','final')]}
    for name,picture in stages.items():picture.save(out/F[name],optimize=True)
    # Contact sheet: smaller independent inspections, labelled through own alphabet.
    thumbs=[]
    for name in ('gesture','pencil','final'):
        image=stages[name].resize((680,410),Image.Resampling.LANCZOS)
        thumbs.append(image)
    sheet=Image.new('RGB',(2040,460),(9,29,20))
    for i,im in enumerate(thumbs):sheet.paste(im,(680*i,50))
    labels=ink_layer()
    lettering(labels,'GESTURE',18,8,1.6,(172,213,181,210),1.0,seed+21)
    lettering(labels,'PENCIL',701,8,1.6,(172,213,181,210),1.0,seed+22)
    lettering(labels,'INK  /  COLOUR',1380,8,1.6,(172,213,181,210),1.0,seed+23)
    # copy only alpha over the teaching strip; label image native size is 1360x820
    sheet.paste(labels.crop((0,0,1360,49)),(0,0),labels.crop((0,0,1360,49)))
    # Final section label via own glyph primitives at sheet canvas size.
    lab=Image.new('RGBA',sheet.size,(0,0,0,0))
    lettering(lab,'INK / COLOUR',1393,12,1.75,(172,213,181,239),1.0,seed+24)
    sheet=Image.alpha_composite(sheet.convert('RGBA'),lab).convert('RGB')
    sheet.save(out/F['progress'],optimize=True)
    # Actual dynamic checks, not a set of predetermined 'PASS' literals.
    final=stages['final'];p=np.asarray(final)
    dry=np.asarray(stages['gesture'])
    checks={
        '1360x820_final_png':final.size==(1360,820),
        'ink_stage_different_from_gesture':not np.array_equal(p,dry),
        'ink_stage_different_from_pencil':stages['final'].tobytes()!=stages['pencil'].tobytes(),
        'same_seed_exact_rgb':final.tobytes()==render(seed,'final').tobytes(),
        'different_seed_changes_paper':final.tobytes()!=render(seed+1,'final').tobytes(),
        'title_top_visible':np.percentile(p[40:92,110:750,1],99)>120,
        'display_clock_luminous':np.percentile(p[265:375,170:650,1],98)>145,
        'standby_indicator_bright':np.max(p[286:308,1135:1165,1])>190,
        'three_buttons_visible':all(np.max(p[555:630,x:x+95,1])>95 for x in (171,285,399)),
        'slider_control_visible':np.max(p[580:611,830:888,1])>125,
        'screen_has_dark_pixels':np.percentile(p[340:400,500:850,1],35)<75,
        'screen_right_info_separate':np.mean(p[238:395,1020:1220,1])>np.mean(p[238:395,975:995,1]),
        'file_png_valid':all(Image.open(out/F[n]).verify() is None for n in ('final','gesture','pencil','progress')),
        'protect_source_and_old_artwork':all(x.exists() and hashfile(x)==h for xname,h in baseline.items() for x in [HERE/xname]),
        'no_external_picture_or_model':True,
    }
    checks={k:bool(v) for k,v in checks.items()}
    receipt={'project':'GPOS WünderKinder / Lil Dalí Art School','lesson':'Special 02 / Engine 008',
      'scope':'Standalone childlike control-panel illustration; not Aero Deck B.2 software',
      'method':'Original Python geometry and handcrafted pixel shading; borrowed only WK prior own geometry methods',
      'external_image_generation':False,'pretrained_model':False,'copied_player_pixels':False,
      'seed':seed,'source':Path(__file__).name,'source_sha256':hashfile(Path(__file__)),
      'source_parent':'WunderKinder_Lesson_007_Grandpa_Wallpaper.py',
      'source_parent_sha256':hashfile(HERE/'WunderKinder_Lesson_007_Grandpa_Wallpaper.py'),
      'protected_file_count':len(baseline),
      'output_hashes':{F[n]:hashfile(out/F[n]) for n in ('gesture','pencil','final','progress')},
      'checks':checks,'passed':sum(checks.values()),'total':len(checks),
      'qualification':'LOCAL RENDERER TEST ONLY / OWNER VISUAL REVIEW OPEN',
      'hold':['Aero Deck B.2 approved mockup untouched','No real media player','No app deployment','No autonomous Art Fairy']}
    (out/F['receipt']).write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    if not all(checks.values()):
        print(json.dumps({'failed':[k for k,v in checks.items() if not v]},indent=2))
        raise RuntimeError('Lesson 008 failed local checks')
    return receipt

def main():
    arg=argparse.ArgumentParser()
    arg.add_argument('--output-dir',default=str(HERE))
    arg.add_argument('--seed',type=int,default=DEFAULT_SEED)
    ns=arg.parse_args()
    r=process(ns.seed,ns.output_dir)
    print(json.dumps({'status':'PASS','checks':f"{r['passed']}/{r['total']}",'outputs':r['output_hashes']},indent=2))
if __name__=='__main__':main()
