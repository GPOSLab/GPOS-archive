#!/usr/bin/env python3
"""GPOS PIT STOP PT logo | separate candidate | WK002 original procedural stroke reuse.

Creates two colourways and an optically drawn 16px micro version.
Never modifies the protected GPOS wordmark, WK source, installed app or other original.
No model-based/image-generator tools, browser, remote desktop or native app code.
"""
from __future__ import annotations
from pathlib import Path
import zipfile, hashlib, importlib.util, sys, io, json, math, textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT=Path('/mnt/data')
SRC=ROOT/'source_recovery/GPOS_WunderKinder_021ZD_Fantasy_Light_Kit_2026-11-10.zip'
INNER='WK_Lesson_21ZD_Fantasy_Light/recovery/WK_Lesson_21Z/recovery/WK_Lesson_21Y/source_21V/source_chain/source/'
PROOF='9fdf60bd8096e218c894ea4c1e988956e1073a2eeb54187ccd42a8819cbc8ce5'
WRK=ROOT/'gpos_pt_wk002_recovered_readonly'; WRK.mkdir(exist_ok=True)
with zipfile.ZipFile(SRC) as z:
    for name in ['WunderKinder_Lesson_001.py','WunderKinder_Lesson_002.py']:
        dest=WRK/name
        payload=z.read(INNER+name)
        if not dest.exists(): dest.write_bytes(payload)
        else: assert dest.read_bytes()==payload
assert hashlib.sha256((WRK/'WunderKinder_Lesson_002.py').read_bytes()).hexdigest()==PROOF
sys.path.insert(0,str(WRK))
import WunderKinder_Lesson_002 as wk002
assert hasattr(wk002,'Canvas') and hasattr(wk002,'quadratic')

N=512
C={
 'terminal':'#122A1E','console':'#285A37','phosphor':'#63B96F',
 'soft':'#B9D9AB','charcoal':'#262D29',
}
# Original PT letter paths: distinct from protected GPOS letter geometry.
# Purposefully sturdy, open shoulder P and bolted single-stem T.
def bezier(p,c1,c2,q,n=14):
    o=[]
    for i in range(n+1):
        t=i/n;u=1-t
        o.append((u*u*u*p[0]+3*u*u*t*c1[0]+3*u*t*t*c2[0]+t*t*t*q[0],
                  u*u*u*p[1]+3*u*u*t*c1[1]+3*u*t*t*c2[1]+t*t*t*q[1]))
    return o
P=[(119,359),(119,153),(206,153)]+bezier((206,153),(246,153),(265,177),(265,204))[1:]+bezier((265,204),(265,237),(243,254),(206,254))[1:]+[(119,254)]
T1=[(303,153),(416,153)]; T2=[(359.5,153),(359.5,359)]

def wk_ink():
    c=wk002.Canvas(N,N)
    rgb=(185,217,171)
    mask=c.new_ink(rgb)
    for path in [P,T1,T2]: c.polyline(mask,path,15.8)
    return Image.open(io.BytesIO(c.png())).convert('RGBA')
INK=wk_ink() # actual original WK002 stroke engine output, not a font

def svg(colourway):
    fam=colourway=='Family Green'
    top=C['console'] if fam else C['charcoal']
    base=C['terminal']
    rim='#4C9365' if fam else '#387451'
    groove='#153827' if fam else '#1C2622'
    return textwrap.dedent(f'''\
    <svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
      <title>GPOS PIT STOP — PT / {colourway} — concept only</title>
      <desc>Distinct PIT STOP PT monogram, original procedural strokes and pit-lane stopping bar. The original GPOS corporate logo is unchanged.</desc>
      <rect x="20" y="20" width="472" height="472" rx="94" fill="{base}"/>
      <rect x="35" y="35" width="442" height="442" rx="80" fill="{top}" stroke="{rim}" stroke-width="4"/>
      <path d="M93 113 H420" stroke="{C['soft']}" stroke-opacity="0.07" stroke-width="4" stroke-linecap="round"/>
      <g stroke="{C['soft']}" stroke-width="31.6" stroke-linecap="round" stroke-linejoin="round" fill="none">
        <path d="M119 359 V153 H206 C246 153 265 177 265 204 C265 237 243 254 206 254 H119"/>
        <path d="M303 153 H416"/>
        <path d="M359.5 153 V359"/>
      </g>
      <path d="M111 400 H400" stroke="{groove}" stroke-width="15" stroke-linecap="round"/>
      <path d="M111 400 H334" stroke="{C['soft']}" stroke-opacity="0.72" stroke-width="8" stroke-linecap="round"/>
      <path d="M366 400 H400" stroke="{C['phosphor']}" stroke-width="10" stroke-linecap="round"/>
    </svg>''')

def full(colourway):
    fam=colourway=='Family Green'
    base=C['terminal']; top=C['console'] if fam else C['charcoal']
    rim='#4C9365' if fam else '#387451'
    im=Image.new('RGBA',(N,N),(0,0,0,0))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((20,20,492,492),radius=94,fill=base)
    d.rounded_rectangle((35,35,477,477),radius=80,fill=top,outline=rim,width=4)
    d.line([(93,113),(420,113)],fill=(*bytes.fromhex(C['soft'][1:]),18),width=4)
    im.alpha_composite(INK) # WK002 strokes
    d=ImageDraw.Draw(im)
    d.line((111,400,400,400),fill=('#153827' if fam else '#1C2622'),width=15)
    d.line((111,400,334,400),fill='#91B99A',width=8)
    d.line((366,400,400,400),fill=C['phosphor'],width=10)
    return im

def micro(colourway):
    # Separate pixel-snapped 16x16 projection: 5x7 glyphs; no blur/glow.
    fam=colourway=='Family Green'
    im=Image.new('RGBA',(16,16),(0,0,0,0))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,15,15),radius=2,fill=C['terminal'])
    d.rounded_rectangle((1,1,14,14),radius=2,fill=C['console'] if fam else C['charcoal'])
    # 1 pixel thick five-column P and four-column T, drawn on original pixel grid.
    bright=C['soft']
    lines={
      3:'11110',4:'10001',5:'10001',6:'11110',7:'10000',8:'10000',9:'10000',10:'10000',11:'10000'
    }
    # left P columns x2..6 and T x9..13, rows 3..11
    for y,bits in lines.items():
        for x,val in enumerate(bits):
            if val=='1':d.point((x+2,y),fill=bright)
    for x in range(9,14): d.point((x,3),fill=bright)
    for y in range(4,12):d.point((11,y),fill=bright)
    d.line((2,13,10,13),fill='#91B99A',width=1)
    d.line((12,13,13,13),fill=C['phosphor'],width=1)
    return im

outputs={}
for key in ['Family Green','Industrial Graphite']:
    slug='family_green' if key=='Family Green' else 'industrial_graphite'
    s=svg(key); img=full(key);mi=micro(key)
    names={
      'svg':f'GPOS_PitStop_PT_{slug}_Concept.svg',
      'png':f'GPOS_PitStop_PT_{slug}_512.png',
      'micro':f'GPOS_PitStop_PT_{slug}_16.png',
      'ico':f'GPOS_PitStop_PT_{slug}_CANDIDATE.ico'
    }
    (ROOT/names['svg']).write_text(s,encoding='utf-8')
    img.save(ROOT/names['png'])
    mi.save(ROOT/names['micro'])
    imgs=[mi, img.resize((24,24),Image.Resampling.LANCZOS),img.resize((32,32),Image.Resampling.LANCZOS),img.resize((48,48),Image.Resampling.LANCZOS),img.resize((64,64),Image.Resampling.LANCZOS),img.resize((128,128),Image.Resampling.LANCZOS),img.resize((256,256),Image.Resampling.LANCZOS)]
    # Create a correctly sized multi-resource ICO with Pillow; use true 16px micro by replacing
    # ICO 16x16 via manual directory concatenation of PNG resource sections.
    import struct
    blobs=[]
    for ii in imgs:
        b=io.BytesIO();ii.save(b,format='PNG'); blobs.append(b.getvalue())
    header=struct.pack('<HHH',0,1,len(imgs))
    offset=6+len(imgs)*16
    directory=b''
    for ii,blob in zip(imgs,blobs):
        w=ii.width;h=ii.height
        directory+=struct.pack('<BBBBHHII',0 if w>=256 else w,0 if h>=256 else h,0,0,1,32,len(blob),offset)
        offset+=len(blob)
    (ROOT/names['ico']).write_bytes(header+directory+b''.join(blobs))
    outputs[slug]={k:{'path':names[k],'sha256':hashlib.sha256((ROOT/names[k]).read_bytes()).hexdigest()} for k in names}

# Simple comparison board with real images and true-sized micro rendering magnified without interpolation.
W,H=1280,840
sheet=Image.new('RGB',(W,H),'#E9ECE8')
d=ImageDraw.Draw(sheet)
try:
    fbig=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28)
    fmed=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
    fsmall=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
except OSError: fbig=fmed=fsmall=ImageFont.load_default()
d.text((45,24),'PIT STOP  /  PT PRODUCT IDENTITY',font=fbig,fill='#1D2B25')
d.text((46,68),'Same PT glyph. Two brand treatments. Original GPOS master untouched.',font=fmed,fill='#4B5D53')
for i,(key,slug) in enumerate([('A · FAMILY GREEN','family_green'),('B · INDUSTRIAL GRAPHITE','industrial_graphite')]):
    x=45+i*620
    d.rounded_rectangle((x,110,x+587,807),radius=20,fill='#F8F9F5',outline='#D0D8D1',width=2)
    d.text((x+26,134),key,font=fbig,fill='#233E2D')
    pic=Image.open(ROOT/f'GPOS_PitStop_PT_{slug}_512.png').convert('RGBA').resize((414,414),Image.Resampling.LANCZOS)
    sheet.paste(pic,(x+86,194),pic)
    d.text((x+30,641),'16px / actual pixels, enlarged 7×',font=fmed,fill='#34443B')
    small=Image.open(ROOT/f'GPOS_PitStop_PT_{slug}_16.png').convert('RGBA')
    mini=small.resize((112,112),Image.Resampling.NEAREST)
    sheet.paste(mini,(x+30,681),mini)
    d.text((x+166,685),'Windows taskbar study',font=fmed,fill='#34443B')
    d.text((x+166,716),'Square GPOS family geometry',font=fsmall,fill='#697D71')
    d.text((x+166,746),'NOT OWNER-FROZEN / NOT INSTALLED',font=fsmall,fill='#8C6A3C')
board=ROOT/'GPOS_PitStop_PT_TWO_WAY_Design_Taste_2026-11-13.png'
sheet.save(board)
outputs['comparison']={'path':board.name,'sha256':hashlib.sha256(board.read_bytes()).hexdigest()}
receipts={
 'name':'PIT STOP PT candidate / GPOS brand family','date':'2026-11-13',
 'recovered_WK002_source_sha256':PROOF,
 'source_recovery':str(SRC),
 'actual_execution':['recovered and verified protected WK002 stroke engine','WK002.Canvas rendered new P and T stroke geometry','authored separate SVG geometry from same control points','generated raster/micro-grid and Windows ICO candidates'],
 'NOT_executed':['GPOS installed Blue Dragon Electron engine','WünderKinder 21ZD illumination workflow','native Windows PIT STOP app or field tests','Material Factory','production release or Owner art freeze'],
 'source_unchanged':hashlib.sha256((WRK/'WunderKinder_Lesson_002.py').read_bytes()).hexdigest()==PROOF,
 'outputs':outputs,
 'review':'Two separate product logo studies. Original GPOS wordmark untouched. Test 16x16 concept visually; Owner decision pending.'
}
rp=ROOT/'GPOS_PitStop_PT_Design_Receipt_2026-11-13.json';rp.write_text(json.dumps(receipts,indent=2)+'\n')
print('Created:',board)
for k,v in outputs.items():print(k,v)
print('Source pin verified:',receipts['source_unchanged'])
