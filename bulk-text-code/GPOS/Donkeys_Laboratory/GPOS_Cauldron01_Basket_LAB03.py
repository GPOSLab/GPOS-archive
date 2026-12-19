"""Offline Cauldron01: adaptive measurement selection. No model/network/device calls.
Usage: python script.py donor_directory output_directory
"""
import ast,collections,functools,hashlib,itertools,json,sys,time,zipfile
from pathlib import Path
import numpy as np
sha=lambda b:hashlib.sha256(b).hexdigest()
P=Path(sys.argv[1]);O=Path(sys.argv[2]);O.mkdir(parents=True,exist_ok=True)
pins={'GPOS_WunderKinder_033_Artificial_Eye_2026-11-25.zip':'072383d7191379a5090d89c8358f9af25b80ebd6ab582aa034bb55f2b2fd9824','GPOS_Abominations_Technical_Transfer_PASS04_2026-11-26.zip':'12e45b96f0a0bdacdfcc23b0e3f9be295c4230f552d2db1de7c35be0af8390db'}
checks=[]
def check(n,v):
 if not v:raise AssertionError(n)
 checks.append(n)
for f,h in pins.items():check('pin '+f,sha((P/f).read_bytes())==h)
with zipfile.ZipFile(P/next(iter(pins))) as z:
 eye=z.read('artificial_eye.py');check('Eye CRC',z.testzip() is None)
with zipfile.ZipFile(P/list(pins)[1]) as z:
 sound=z.read('a2/acoustic_lab.py');basket=z.read('a1/diagnostic_lab/experiment.py');prices=json.loads(z.read('a1/diagnostic_lab/receipt.json'))['prices'];check('PASS04 CRC',z.testzip() is None)
check('historical modeled price table',prices==dict(zip(map(str,range(16)),[0,1,4,7,2,5,8,11,3,6,9,12,5,8,11,14])))
ns={};exec(compile(eye,'artificial_eye.py','exec'),ns)
wanted={'SR','N','AMP','BASE','FACTOR','T','ENV'};chunks=[]
for n in ast.parse(sound).body:
 if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in wanted for t in n.targets):chunks.append(n)
 elif isinstance(n,ast.Assign) and any(isinstance(t,ast.Subscript) and isinstance(t.value,ast.Name) and t.value.id=='ENV' for t in n.targets):chunks.append(n)
 elif isinstance(n,ast.FunctionDef) and n.name in ('tone','signal','frames','decode'):chunks.append(n)
env={'np':np};exec(compile(ast.Module(body=chunks,type_ignores=[]),'PASS04 acoustic slice','exec'),env)
# Separate target contract: 'different' requires actual differing measurement.
# All-equal available measurements HOLD, even if exact pixel oracle happens to agree.
models=[('DISTINGUISHED',('BASE_DIFF',*bits)) for bits in itertools.product((False,True),repeat=3)] + [('DISTINGUISHED' if any(bits) else 'HOLD',('BASE_SAME',*bits)) for bits in itertools.product((False,True),repeat=3)]
NAMES=('base_six','centroid_x','centroid_y','quadrant_counts');cost=lambda m:prices[str(m)]
valid=[m for m in range(1,16,2) if all(a[0]==b[0] or any(m&(1<<i) and a[1][i]!=b[1][i] for i in range(4)) for a,b in itertools.combinations(models,2))];fixed=min(valid,key=lambda m:(cost(m),m))
def measure(*args):raise ValueError('NO_NATIVE_READER')
bnodes=[n for n in ast.parse(basket).body if isinstance(n,ast.FunctionDef) and n.name in ('policy','route')]
check('two original Basket functions',len(bnodes)==2)
exec(compile(ast.Module(body=bnodes,type_ignores=[]),'PASS04 Basket slice','exec'),globals())
# Encode each requested field independently with original tone and FFT machinery.
# 10 fixed frames; nonnegative integer codes, max 3000. No acoustic robustness/authenticity claim.
def wire(values):
 if not 1<=len(values)<=6 or any(type(v)!=int or not 0<=v<=3000 for v in values):raise ValueError('FIELD_RANGE')
 f=(320,len(values)+330,*(400+v for v in values),*([350]*(8-len(values))))
 pcm=env['signal'](f);dec=env['decode'](pcm)
 if dec!=f or not np.array_equal(pcm,env['signal'](dec)):raise ValueError('PCM_ROUNDTRIP')
 return tuple(v-400 for v in dec[2:2+len(values)]),sha(pcm.tobytes())
def base(m):
 if not isinstance(m,np.ndarray) or m.shape!=(80,80) or m.dtype!=np.uint8 or not np.all((m==0)|(m==255)):raise ValueError('MASK_CONTRACT')
 v=ns['inspect_mask'](m,80,80);a=v['area_pixels'];x,y,w,h=v['bounds_xywh']
 if a%2:raise ValueError('ODD_AREA')
 return (a//2,round(v['perimeter_px']*10),x,y,w,h)
def extra(j,m,b):
 if j in (1,2):
  y,x=np.nonzero(m);return (round(float((x if j==1 else y).mean())*10),)
 x,y,w,h=b[2:];return tuple(int(np.count_nonzero(m[ys,xs])) for ys in (slice(y,y+h//2),slice(y+h//2,y+h)) for xs in (slice(x,x+w//2),slice(x+w//2,x+w)))
def runpair(a,b,kind,outage=None):
 admitted=[];records=[]
 def read(j,aa,bb):
  if j==outage:raise RuntimeError('injected instrument outage')
  if j==0:
   try:admitted[:]=[base(aa),base(bb)]
   except (ValueError,TypeError,cv2error):return 'INVALID'
   vals=admitted
  else:vals=[extra(j,aa,admitted[0]),extra(j,bb,admitted[1])]
  wa,ha=wire(vals[0]);wb,hb=wire(vals[1]);records.append({'instrument':NAMES[j],'a':wa,'b':wb,'pcm_sha256':[ha,hb]})
  return ('BASE_DIFF' if wa!=wb else 'BASE_SAME') if j==0 else wa!=wb
 r=route(a,b,kind,reader=read);r['measurements']=records;return r
import cv2
cv2error=cv2.error
def grid(rows,scale=4):
 g=np.array([[int(c) for c in row] for row in rows],np.uint8);h,w=g.shape;m=np.zeros((80,80),np.uint8);m[10:10+h*scale,10:10+w*scale]=np.kron(g,np.ones((scale,scale),np.uint8))*255;return m
def flip(m,axis):
 x,y,w,h=ns['inspect_mask'](m,80,80)['bounds_xywh'];o=np.zeros_like(m);o[y:y+h,x:x+w]=np.flip(m[y:y+h,x:x+w],axis);return o
A=grid(['11','11'],10);B=grid(['1111'],10);C=np.zeros_like(A);C[30:50,30:50]=255
D=grid(['10','11'],10);E=flip(D,1)
F=grid(['1100','0110','0110','0011']);G=flip(F,1)
H=grid(['101111','111110','111111','111111','011111','111101']);I=flip(H,1)
fixtures=[('square_rectangle',A,B,'DISTINGUISHED'),('translated_square',A,C,'DISTINGUISHED'),('horizontal_L',D,E,'DISTINGUISHED'),('vertical_L',D,flip(D,0),'DISTINGUISHED'),('diagonal_stair',F,G,'DISTINGUISHED'),('notched_square_mirror',H,I,'HOLD'),('identical_mask',A,A.copy(),'HOLD')]
rows=[]
for n,a,b,expected in fixtures:
 r={'name':n,'expected':expected,'pixel_equal_oracle':bool(np.array_equal(a,b)),'pixel_iou':float(np.count_nonzero((a>0)&(b>0))/np.count_nonzero((a>0)|(b>0))),'mask_sha256':[sha(a.tobytes()),sha(b.tobytes())]}
 for kind in ('full','fixed','adaptive'):
  r[kind]=runpair(a,b,kind);check(n+' '+kind,r[kind]['result']==expected)
  check(n+' '+kind+' no false difference',r[kind]['result']!='DISTINGUISHED' or not r['pixel_equal_oracle'])
 rows.append(r)
# Guarantee the intended different paths actually occurred; not just label agreement.
r={x['name']:x for x in rows}
for n in ('horizontal_L','vertical_L','diagonal_stair','notched_square_mirror'):
 check(n+' original six collide',r[n]['full']['trace'][0][1]=='BASE_SAME')
check('centroid resolves L',r['horizontal_L']['full']['trace'][1][1] is True)
check('both centroids fail stair',r['diagonal_stair']['full']['trace'][1][1] is False and r['diagonal_stair']['full']['trace'][2][1] is False)
check('quadrants resolve stair',r['diagonal_stair']['full']['trace'][3][1] is True)
check('all optional probes fail notched mirror',all(x[1] is False for x in r['notched_square_mirror']['full']['trace'][1:]) and not r['notched_square_mirror']['pixel_equal_oracle'])
neg=[]
hole=A.copy();hole[15:19,15:19]=0
for n,a,b,outage in [('blank',A,np.zeros_like(A),None),('hole',A,hole,None),('wrong_dtype',A,A.astype('int32'),None),('wrong_shape',A,A[:-1],None),('base_outage',A,B,0),('needed_probe_outage',H,I,2)]:
 z={'name':n}
 for kind in ('full','fixed','adaptive'):
  z[kind]=runpair(a,b,kind,outage);check(n+' '+kind,z[kind]['result']=='HOLD')
 neg.append(z)
for f,h in pins.items():check('unchanged '+f,sha((P/f).read_bytes())==h)
summary={k:{'inspections':sum(len(r[k]['trace']) for r in rows),'modeled_cost':sum(r[k]['cost'] for r in rows),'correct':sum(r[k]['result']==r['expected'] for r in rows)} for k in ('full','fixed','adaptive')}
receipt={'scope':'same-author controlled binary masks and exact digital PCM, not independent QA, no live Qwen, no product','donor_pins':pins,'donor_member_sha256':{'eye':sha(eye),'sound':sha(sound),'basket':sha(basket)},'prices_from_historical_pass04_receipt':prices,'fixed_mask':fixed,'checks':checks,'summary':summary,'rows':rows,'negative':neg,'authorization':False,'final_invention':None}
(O/'GPOS_Cauldron01_LAB03_Receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(len(checks),summary);print([(z['name'],z['adaptive']['trace'],z['pixel_iou']) for z in rows])
