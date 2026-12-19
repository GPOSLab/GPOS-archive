from lxml import etree as E
from pathlib import Path
import hashlib, copy, cairosvg
from PIL import Image
P=Path('/mnt/data'); src=P/'GPOS_GENESIS_Schematic_2026-12-07.svg'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(src)=='0b555def36f12f42b769f6b11bae7ef902b81505823016f8fde7956fea8b2599'
ns='http://www.w3.org/2000/svg'; N='{'+ns+'}'
orig=E.parse(str(src)).getroot(); r=E.Element(N+'svg',nsmap={None:ns},width='2580',height='1750',viewBox='0 0 2580 1750')
def add(p,tag,**attrs): return E.SubElement(p,N+tag,{k.replace('_','-'):str(v) for k,v in attrs.items()})
def rect(p,x,y,w,h,fill,stroke='none',sw=1,rx=3): return add(p,'rect',x=x,y=y,width=w,height=h,fill=fill,stroke=stroke,stroke_width=sw,rx=rx)
def path(p,d,stroke,w=2,fill='none'):return add(p,'path',d=d,stroke=stroke,stroke_width=w,fill=fill,stroke_linejoin='round',stroke_linecap='round')
def circ(p,x,y,rad,fill,stroke='none',w=1):return add(p,'circle',cx=x,cy=y,r=rad,fill=fill,stroke=stroke,stroke_width=w)
def tx(p,x,y,s,size=14,col='#c8d4bd',anchor='start',weight='normal'):add(p,'text',x=x,y=y,fill=col,font_size=size,font_family='DejaVu Sans',text_anchor=anchor,font_weight=weight).text=s
add(r,'title').text='GENESIS motherboard — procedural PCB appearance, December 7 2026'
add(r,'desc').text='Exact prior schematic text and functional arrows preserved. Physical packages are conceptual depictions, not an electrical design or installed system.'
defs=copy.deepcopy(orig[2]);r.append(defs)
def grad(id,stops,x2='0%',y2='100%'):
 g=add(defs,'linearGradient',id=id,x1='0%',y1='0%',x2=x2,y2=y2)
 for off,c in stops:add(g,'stop',offset=off,stop_color=c)
grad('pcb',[(0,'#254e3d'),(.35,'#12392b'),(1,'#09291f')], '100%','100%')
grad('chip',[(0,'#37413d'),(.07,'#242d2c'),(.6,'#141c1b'),(1,'#0e1515')])
grad('gold',[(0,'#fff3ae'),(.22,'#d7b45a'),(.55,'#8c632b'),(.8,'#d9ae56'),(1,'#f6db86')])
grad('steel',[(0,'#f0f0e8'),(.28,'#89978e'),(.55,'#c9d3cb'),(1,'#52615c')])
grad('ceramic',[(0,'#ead2a1'),(.5,'#b68d54'),(1,'#6c4b2b')])
grad('black',[(0,'#4d5654'),(.4,'#232b2b'),(1,'#111818')])
grad('cap',[(0,'#142424'),(.24,'#6e8b83'),(.48,'#bccac3'),(.74,'#506c66'),(1,'#1a2d2c')], '100%','0%')
rect(r,0,0,2580,1750,'#090f10',rx=0)
rect(r,18,17,2544,1715,'#080d0c','#647768',3,28)
rect(r,25,24,2530,1700,'url(#pcb)','#63876a',3,24)
# existing diagram coordinates offset within PCB
b=add(r,'g',transform='translate(38,34)')
# background retains the exact source panels; selected panel fills updated only
for i,e0 in enumerate(orig):
 if i<3:continue
 e=copy.deepcopy(e0);tag=e.tag.split('}')[-1]; f=e.get('fill','')
 if i==3:e.set('fill','url(#pcb)')
 if i==20:e.set('fill','url(#pcb)')
 if i==21:e.set('opacity','0.33')
 if i in (405,467):e.set('fill','#102e25')
 if tag=='rect' and f=='#c9a76b':e.set('fill','url(#gold)');e.set('stroke','none')
 if tag=='rect' and f in ('#102526','#15332d'):
  x,y,w,h=[float(e.get(k)) for k in ('x','y','width','height')]; col=e.get('stroke');g=add(b,'g')
  rect(g,x+4,y+7,w,h,'#060e0b',rx=8)
  # Gullwing leads: top/bottom rows of tightly spaced metallic pins. No netlist assigned.
  pitch=15 if h>80 else 13; count=int((w-28)/pitch)
  for j in range(count):
   xx=x+14+j*pitch
   for yy in [y-7,y+h-1]:
    rect(g,xx-1,yy,9,10,'#68491e',rx=1);rect(g,xx,yy,7,8,'url(#gold)',rx=1)
  # pin-1 dot and bevel on molded package
  e.set('fill','url(#chip)'); e.set('stroke',col); e.set('stroke-width','2');g.append(e)
  path(g,f'M{x+6} {y+h-7} V{y+7} H{x+w-7}', '#69766a',1.4)
  path(g,f'M{x+7} {y+h-5} H{x+w-5} V{y+7}', '#060d0c',2)
  circ(g,x+w-12,y+12,3,'#81928b');circ(g,x+w-12,y+12,1.5,'#26332d')
  continue
 if tag=='rect' and f=='#0d1d20':e.set('fill','url(#chip)')
 if i==321:e.set('fill','#1b382c')
 b.append(e)
# edge connector under main board, illustrative only and isolated from functional lines
for j in range(70):
 x=100+j*22
 rect(b,x,1637,14,21,'#473916',rx=1);rect(b,x+1,1637,12,20,'url(#gold)',rx=1)
tx(b,1715,1652,'EDGE CONTACTS  •  PACKAGE ART ONLY',15,'#c9d8c3')
# right component sample column, physically rendered illustrative parts
s=add(r,'g',transform='translate(2354,194)')
rect(s,0,0,192,1128,'#133629','#63876a',2,13)
tx(s,96,26,'PCB PACKAGES',16,'#e1ead6','middle','bold');tx(s,96,45,'Illustrative only',12,'#b8c7ae','middle')
for idx in range(8):
 y=103+126*idx; g=add(s,'g',transform=f'translate(96,{y})')
 # isolated pads below packages, never connecting to logical traces
 rect(g,-63,-29,126,64,'#123023','#345845',1,8)
 if idx==0: # axial resistor
  path(g,'M-56 0 H56','#b9bdb0',5);rect(g,-38,-13,76,26,'url(#ceramic)','#674e34',1,10)
  for x,c in [(-25,'#7d422a'),(-13,'#292721'),(6,'#bc422d'),(24,'#d9b94f')]:rect(g,x,-12,6,24,c,rx=1)
 elif idx==1: # electrolytic can
  rect(g,-28,-19,56,45,'url(#cap)','#0a1b19',1,5); add(g,'ellipse',cx=0,cy=-17,rx=28,ry=12,fill='url(#steel)',stroke='#52615b');path(g,'M-10 -17 H10 M0 -24 V-10','#354b43',2);rect(g,18,-6,7,27,'#dae0cf',rx=1)
 elif idx==2:
  path(g,'M-56 0 H56','#c4ccc1',5);rect(g,-37,-14,74,28,'url(#black)','#081110',1,6);rect(g,19,-13,8,26,'url(#steel)',rx=1)
 elif idx==3:
  rect(g,-53,-13,106,26,'#78928a','#a9c9bd',1,8);rect(g,-49,-13,20,26,'url(#steel)',rx=3);rect(g,29,-13,20,26,'url(#steel)',rx=3);path(g,'M-29 0 Q0 -6 29 0','#d4b56f',2)
 elif idx==4:
  rect(g,-48,-20,96,40,'url(#steel)','#4e6259',1,9);tx(g,0,5,'XTAL',13,'#25352d','middle','bold')
 elif idx==5:
  for j in range(3):
   xx=-40+40*j;rect(g,xx-16,-12,32,24,'url(#ceramic)','#9c784b',1,2);rect(g,xx-16,-12,7,24,'url(#steel)',rx=1);rect(g,xx+9,-12,7,24,'url(#steel)',rx=1)
 elif idx==6:
  for xx in [-22,0,22]:rect(g,xx-4,9,8,21,'url(#steel)',rx=1)
  rect(g,-35,-23,70,43,'url(#black)','#0b1312',1,5);tx(g,0,2,'Q',15,'#c0c9b7','middle')
 else:
  for j in range(8):
   xx=-42+j*12;rect(g,xx,-25,6,12,'url(#gold)',rx=1);rect(g,xx,13,6,12,'url(#gold)',rx=1)
  rect(g,-52,-16,104,32,'url(#chip)','#091411',1,4);tx(g,0,5,'BUS',13,'#c9d3c2','middle')
 tx(g,0,51,['R  •  resistor','C  •  capacitor','D  •  diode','F  •  fuse','Y  •  oscillator','L/C  •  filter','Q  •  transistor','U  •  transceiver'][idx],13,'#dce6d1','middle')
# mounting screw heads outside semantic schematic
for x,y in [(48,47),(2531,47),(48,1696),(2531,1696)]:
 circ(r,x,y,12,'#07110e','#c4a86c',2);circ(r,x,y,8,'url(#steel)');path(r,f'M{x-4} {y} H{x+4} M{x} {y-4} V{y+4}','#3b4a43',2)
# no new functional labels other than artwork qualification; verify all source text unchanged
old=[e.text for e in orig.iter(N+'text')]; new=[e.text for e in b.iter(N+'text')];assert new[:len(old)]==old
out=P/'GPOS_GENESIS_PCB_Motherboard_2026-12-07.svg';out.write_bytes(E.tostring(r,encoding='utf-8',xml_declaration=True))
png=P/'GPOS_GENESIS_PCB_Motherboard_2026-12-07.png';cairosvg.svg2png(url=str(out),write_to=str(png),output_width=3870,output_height=2625)
im=Image.open(png);im.verify();im=Image.open(png);im.resize((1548,1050)).save(P/'genesis_pcb_preview.png');assert sha(src)=='0b555def36f12f42b769f6b11bae7ef902b81505823016f8fde7956fea8b2599'
print('Preserved source labels:',len(old),'PNG:',im.size,'SVG:',sha(out),'PNG:',sha(png))
