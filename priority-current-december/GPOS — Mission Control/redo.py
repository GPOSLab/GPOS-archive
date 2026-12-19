from pathlib import Path
import sys, json, hashlib, math, zipfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import vtk
P=Path(__file__).resolve().parent
D=P.parent/'redo_donors/core'
sys.path.insert(0,str(D)); import core
core.O=P
BR='#c49a55';GOLD='#e8c77b';DARK='#254b49';EM='#397d68';WOOD='#684732';CREAM='#efe1b2';INK='#192c32'
items=[]
def actor(n,poly,c,rough=.5):
 m=vtk.vtkPolyDataMapper();m.SetInputData(poly);a=vtk.vtkActor();a.SetMapper(m);p=a.GetProperty();p.SetColor(*core.rgb(c));p.SetAmbient(.25);p.SetDiffuse(.8);p.SetSpecular(.45 if rough<.4 else .14);p.SetSpecularPower(35 if rough<.4 else 15);items.append((n,poly,a));return a
def src(n,s,c,rough=.5):
 s.Update();return actor(n,s.GetOutput(),c,rough)
def box(n,pos,dim,c,rough=.6,angle=0):
 s=vtk.vtkCubeSource();s.SetXLength(dim[0]);s.SetYLength(dim[1]);s.SetZLength(dim[2]);a=src(n,s,c,rough);a.SetPosition(*pos);a.RotateY(angle);return a
def cyl(n,pos,r,h,c,rough=.35,res=64):
 s=vtk.vtkCylinderSource();s.SetRadius(r);s.SetHeight(h);s.SetResolution(res);a=src(n,s,c,rough);a.SetPosition(*pos);return a
def rod(n,a,b,r,c):
 a=np.array(a);b=np.array(b);d=b-a;s=vtk.vtkLineSource();s.SetPoint1(*a);s.SetPoint2(*b);t=vtk.vtkTubeFilter();t.SetInputConnection(s.GetOutputPort());t.SetRadius(r);t.SetNumberOfSides(12);t.CappingOn();return src(n,t,c,.3)
def ring(n,center,R,r,c,plane='xz',start=0,end=360):
 pts=vtk.vtkPoints();line=vtk.vtkPolyLine();N=96;line.GetPointIds().SetNumberOfIds(N+1)
 for i,t in enumerate(np.linspace(start,end,N+1)*np.pi/180):
  x,y,z=center;pt=(x+R*np.cos(t),y,z+R*np.sin(t)) if plane=='xz' else (x+R*np.cos(t),y+R*np.sin(t),z);pts.InsertNextPoint(*pt);line.GetPointIds().SetId(i,i)
 cells=vtk.vtkCellArray();cells.InsertNextCell(line);pd=vtk.vtkPolyData();pd.SetPoints(pts);pd.SetLines(cells);t=vtk.vtkTubeFilter();t.SetInputData(pd);t.SetRadius(r);t.SetNumberOfSides(12);t.CappingOn();return src(n,t,c,.29)
def lathe(n,profile,c):
 pts=vtk.vtkPoints();cells=vtk.vtkCellArray();N=96
 for y,r in profile:
  for a in np.arange(N)*2*np.pi/N:pts.InsertNextPoint(r*np.cos(a),y,r*np.sin(a))
 for j in range(len(profile)-1):
  for i in range(N):
   q=vtk.vtkQuad();
   for k,v in enumerate([j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i]):q.GetPointIds().SetId(k,v)
   cells.InsertNextCell(q)
 pd=vtk.vtkPolyData();pd.SetPoints(pts);pd.SetPolys(cells);nn=vtk.vtkPolyDataNormals();nn.SetInputData(pd);nn.ConsistencyOn();nn.AutoOrientNormalsOn();nn.Update();return actor(n,nn.GetOutput(),c,.30)
def ball(n,pos,r,c):
 # original CORE01 implicit mesh generator, not a flat illustration
 s=core.Scene();s.e(n,pos,r,c,rough=.38,step=max(.008,min(r)/8));items.extend(s.bake())
# Stage 1: genuine 3D reconstruction, not exact lost lantern source
lathe('base',[(0,0),(.0,1.57),(.13,1.72),(.24,1.72),(.36,1.53),(.46,1.45),(.47,0)],DARK)
for y,r in [(.14,1.71),(.35,1.53),(.46,1.46)]:ring('base_trim'+str(y),(0,y,0),r,.034,BR)
cyl('wood_floor',(0,.51,0),1.39,.13,WOOD)
# back polygon wall panels with teal trim, cut away front 150 degrees
for i,theta in enumerate([135,180,225,270,315]):
 a=math.radians(theta);x,z=1.38*math.cos(a),1.38*math.sin(a)
 box('backpanel'+str(i),(x,2.06,z),(.99,3.0,.07),DARK,angle=90-theta)
# columns at sides and back, front unobstructed
for i,theta in enumerate([12,105,180,255,348]):
 a=math.radians(theta);x,z=1.48*math.cos(a),1.48*math.sin(a)
 cyl('pillar'+str(i),(x,2.10,z),.047,3.22,BR)
 for y in [.58,3.57]:cyl('capital'+str(i)+str(y),(x,y,z),.095,.12,GOLD)
# roof in lathed sections
lathe('roof',[(3.62,0),(3.62,1.54),(3.72,1.58),(3.83,1.43),(4.10,1.06),(4.39,.72),(4.47,.63),(4.58,.56),(4.59,0)],DARK)
for y,r in [(3.63,1.54),(3.77,1.52),(4.39,.72),(4.56,.56)]:ring('rooftrim'+str(y),(0,y,0),r,.035,GOLD)
cyl('cap',(0,4.73,0),.53,.29,BR);cyl('caplip',(0,4.9,0),.63,.08,DARK);ring('handle',(0,5.12,0),.43,.066,GOLD,'xy',0,360)
# left cabinet at back: 24 books, shelves and individual spines
for i,y in enumerate([.75,1.37,1.99,2.61,3.23]):box('shelf'+str(i),(-.56,y,-.82),(1.26,.072,.52),WOOD)
for x in [-1.19,.07]:box('shelfside'+str(x),(x,1.99,-.82),(.075,2.56,.54),WOOD)
colors=['#9a513b','#325e68','#b49454','#52755a','#8b5f62','#ded0a4']
for row in range(4):
 for j in range(6):
  x=-1.065+j*.184;y=.80+row*.62;h=.32+.065*((j+2*row)%3);w=.145+.013*(j%2)
  box(f'book{row}_{j}',(x,y+h/2,-.62),(w,h,.31),colors[(j+row)%6]);box(f'band{row}_{j}',(x,y+h*.75,-.459),(w*.78,.025,.009),GOLD)
# writing desk right front, chair, lamp and rug
box('rug',(0,.595,.20),(1.68,.025,1.48),'#8c5543');box('rug_inset',(0,.61,.20),(1.45,.015,1.25),'#b08b62');box('rug_inner',(0,.62,.20),(1.29,.01,1.09),'#42645b')
box('desk_top',(.70,1.30,-.06),(1.08,.095,.62),WOOD)
for x in [.28,1.12]:
 for z in [-.29,.19]:box('deskleg'+str(x)+str(z),(x,.96,z),(.075,.64,.075),WOOD)
box('deskdrawer',(.70,1.17,.18),(.86,.16,.12),WOOD);ball('drawer_handle',(.7,1.17,.26),(.065,.035,.035),BR)
box('chair_seat',(.62,.91,.66),(.49,.08,.43),WOOD)
for x in [.42,.82]:
 for z in [.48,.82]:box('chair_leg'+str(x)+str(z),(x,.76,z),(.048,.28,.048),WOOD)
for x in [.43,.81]:box('chairback'+str(x),(x,1.18,.86),(.05,.55,.055),WOOD)
box('chairrail',(.62,1.39,.86),(.44,.12,.06),WOOD)
cyl('lamp_base',(.91,1.38,-.17),.11,.07,BR);cyl('lamp_stem',(.91,1.56,-.17),.025,.36,BR)
# use core curved shape for actual lamp shade
ball('lampshade',(.91,1.80,-.17),(.23,.135,.23),CREAM)
box('deskbook',(.48,1.38,-.02),(.33,.045,.24),'#32646a')
# fine detail: bookcase arch, cutaway front
ring('back_arch',(.37,2.33,-1.17),.68,.035,BR,'xy',0,180)
base_count=len(items);base=list(items)
# Stage 2: inherited geometry plus a miniature nested observatory, contrasting aperture, echo geometry
for x in [-.06,.75]:rod('arch_column'+str(x),(x,2.04,-.94),(x,2.82,-.94),.033,GOLD)
ring('portal_arch',(.345,2.81,-.94),.405,.037,GOLD,'xy',0,180)
box('portal_back',(.35,2.44,-1.14),(.77,.88,.04),INK)
# 3D globe nested in an arch, small moons
ball('nested_world',(.35,2.58,-.85),(.26,.26,.26),'#76a29a')
ring('globe_equator',(.35,2.58,-.85),.275,.013,GOLD)
ring('globe_meridian',(.35,2.58,-.85),.276,.013,CREAM,'xy')
for i,t in enumerate([.17,.32,.48]):ring('echo_wave'+str(i),(.35,2.58,-.54),t,.008,CREAM,'xy',20,160)
ball('tiny_moon',(.61,2.93,-.74),(.055,.055,.055),CREAM)
phase2=list(items)
# Stage 3: kinetic orrery on desk; analogical, time and metamorphic idea. Original furniture survives.
# orbit frame around suspended book-world in front of upper right, unobstructed from desk
cyl('orrery_pedestal',(.85,1.43,.09),.12,.16,BR);rod('orrery_support',(.85,1.47,.09),(.85,2.12,.09),.023,BR)
ball('orrery_core',(.85,2.19,.09),(.135,.135,.135),'#e6c18a')
for i,r in enumerate([.24,.37,.47]):ring('orrery_orbit'+str(i),(.85,2.19,.09),r,.014,GOLD if i!=1 else '#84bcb0','xz')
for i,(r,t) in enumerate([(.24,.9),(.37,2.6),(.47,4.2)]):ball('orbit_planet'+str(i),(.85+r*math.cos(t),2.19,.09+r*math.sin(t)),(.045+i*.01,)*3,['#b16b51','#83b7a4','#f0dba7'][i])
# visual door/controls as physical brass three medallions on front base, not a fake functional interface
for i,x in enumerate([-.70,0,.70]):
 rod('medallion_post'+str(i),(x,.31,1.28),(x,.31,1.47),.115,BR);ball('medallion'+str(i),(x,.31,1.48),(.10,.10,.035),['#719c87','#e9c477','#a66a4f'][i])
phase3=list(items)
# Original renderer uses true mesh depth and camera projections; change output location only.
S=(540,660); results=[]
for idx,scene in enumerate([base,phase2,phase3],1):
 name=f'phase{idx}';a,depth=core.render(scene,name,[0,2.62,0],2.94,10,8,size=S)
 assert depth.min()<depth.max() and np.isfinite(depth).all();assert len({n for n,_,_ in scene})==len(scene)
 results.append({'phase':idx,'groups':len(scene),'polys':sum(p.GetNumberOfPolys() for _,p,_ in scene),'depth_pixels':int((depth<.99999).sum()),'sha256':hashlib.sha256((P/(name+'.png')).read_bytes()).hexdigest()})
a,dep=core.render(phase3,'phase3_turn',[0,2.62,0],2.94,-25,13,size=S)
assert np.count_nonzero(np.any(a!=np.asarray(Image.open(P/'phase3.png')),axis=2))>1000
# freeze actual result comparison. No artistic success score.
board=Image.new('RGB',(3*S[0],S[1]+64),'#17272d');d=ImageDraw.Draw(board);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',23)
for i,t in enumerate(['01  Creative Mind','02  Four gifts','03  Five further gifts']):board.paste(Image.open(P/f'phase{i+1}.png'),(i*S[0],64));d.text((i*S[0]+20,20),t,fill='#f3ddb4',font=font)
board.save(P/'comparison.png');(P/'receipt.json').write_text(json.dumps({'original_core_sha256':hashlib.sha256((D/'core.py').read_bytes()).hexdigest(),'results':results,'parent_group_preservation':all(a is b for a,b in zip(base,phase2)) and all(a is b for a,b in zip(phase2,phase3)),'different_camera':True,'limits':'new reconstruction; exact prior lantern and Echo Prism raw bytes inaccessible; creative methods advisory, not integrated engine; 3D visual echo only; no audio or app interaction'},indent=2));print(json.dumps(results))
# Short motion witness: actual camera and orbiting actor positions, no interpolation of flat pixels.
frames=[];planets=[a for n,p,a in phase3 if n.startswith('orbit_planet')]
for i in range(12):
 t=2*np.pi*i/12
 for a,(rad,angle) in zip(planets,[(.24,.9),(.37,2.6),(.47,4.2)]):
  a.SetPosition(rad*(math.cos(angle+t)-math.cos(angle)),0,rad*(math.sin(angle+t)-math.sin(angle)))
 arr,_=core.render(phase3,f'motion{i:02d}',[0,2.62,0],2.94,10+20*np.sin(t),8+3*np.sin(t),size=(360,440));frames.append(Image.fromarray(arr))
assert len({hashlib.sha256(x.tobytes()).hexdigest() for x in frames})==12
frames[0].save(P/'phase3_motion.gif',save_all=True,append_images=frames[1:],duration=150,loop=0,disposal=2)
r=json.loads((P/'receipt.json').read_text());r['distinct_motion_frames']=12;r['motion']='actual camera and orbit actor transforms, no sound';(P/'receipt.json').write_text(json.dumps(r,indent=2))
