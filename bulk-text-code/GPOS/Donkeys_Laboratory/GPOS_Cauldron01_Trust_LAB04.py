"""Offline same-specimen experiment. Usage: python script.py donor_dir LAB03.py output_dir."""
import hashlib,json,sys,ast
from pathlib import Path
import numpy as np
import cv2
sha=lambda b:hashlib.sha256(b).hexdigest()
p,parent,out=map(Path,sys.argv[1:]);out.mkdir(parents=True,exist_ok=True)
parent_pin='89221076adabb3ee4aa21c44634b3d3155ca52b7b90aca46a03af3fb8ee158f1'
assert sha(parent.read_bytes())==parent_pin
# Recover exact executable donor setup and specimen definitions; no duplicate policy.
s=parent.read_text();anchor='rows=[]\nfor n,a,b,expected in fixtures:'
assert s.count(anchor)==1
old=sys.argv;sys.argv=[str(parent),str(p),str(out)]
lab={};exec(compile(s.split(anchor)[0],str(parent),'exec'),lab);sys.argv=old
checks=[]
def ck(n,x):
 assert x,n
 checks.append(n)
ck('original parent pin',sha(parent.read_bytes())==parent_pin)
# Direct source witness; independent coordinate arithmetic, shared OpenCV contour implementation.
def reference(j,m):
 y,x=np.nonzero(m)
 if j==0:
  contours,_=cv2.findContours(m.copy(),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
  if len(contours)!=1:raise ValueError('reference topology')
  return (len(x)//2,round(cv2.arcLength(contours[0],True)*10),int(x.min()),int(y.min()),int(x.max()-x.min()+1),int(y.max()-y.min()+1))
 if j in (1,2):
  t=x if j==1 else y;return (round(10*int(t.sum())/len(t)),)
 mx=int(x.min())+int(x.max()-x.min()+1)//2;my=int(y.min())+int(y.max()-y.min()+1)//2
 return tuple(int(np.count_nonzero((x<mx if col==0 else x>=mx)&(y<my if row==0 else y>=my))) for row in range(2) for col in range(2))

def compare(a,b,guard,fault=None):
 # Immutable local snapshots, per-run identity, packet producer not a remote authenticated party.
 a,b=a.copy(),b.copy();a.flags.writeable=False;b.flags.writeable=False
 expected=[sha(x.tobytes()) for x in (a,b)];records=[];admitted=[];status=[]
 def read(j,aa,bb):
  if j==0:admitted[:]=[lab['base'](aa),lab['base'](bb)]
  values=[admitted[k] if j==0 else lab['extra'](j,m,admitted[k]) for k,m in enumerate((aa,bb))]
  packets=[]
  for k,v in enumerate(values):
   ident=expected[k];reading=tuple(v);inst=j
   if fault and k==1:
    if fault=='stale_source' and j==0:ident=sha(lab['B'].tobytes());reading=lab['base'](lab['B'])
    if fault=='wrong_stage' and j==0:inst=3
    if fault=='coherent_wrong_base' and j==0:reading=lab['base'](lab['B'])
    if fault=='coherent_wrong_quadrant' and j==3:reading=(reading[0]+1,*reading[1:])
    if fault=='masked_difference' and j==0:reading=tuple(values[0])
    if fault=='outage' and j==0:raise RuntimeError('injected unavailable instrument')
   decoded,digest=lab['wire'](reading)
   packet={'source_sha256':ident,'instrument':inst,'reading':decoded,'pcm_sha256':digest}
   packets.append(packet)
  rec={'instrument':lab['NAMES'][j],'packets':packets};records.append(rec)
  if guard:
   for k,m in enumerate((aa,bb)):
    q=packets[k]
    if q['source_sha256']!=expected[k] or q['instrument']!=j:
     status.append('INSTRUMENT_IDENTITY_MISMATCH');raise ValueError(status[-1])
    if q['reading']!=reference(j,m):
     status.append('INSTRUMENT_VALUE_MISMATCH');raise ValueError(status[-1])
  va,vb=[q['reading'] for q in packets];return ('BASE_DIFF' if va!=vb else 'BASE_SAME') if j==0 else va!=vb
 r=lab['route'](a,b,'adaptive',reader=read)
 verdict='INSTRUMENT_HOLD' if r['error'] else ('DISTINGUISHED' if r['result']=='DISTINGUISHED' else 'INFORMATION_HOLD')
 return {'verdict':verdict,'route':r,'records':records,'witness_reason':status,'source_sha256':expected}

rows=[]
for name,a,b,want in lab['fixtures']:
 expected='DISTINGUISHED' if want=='DISTINGUISHED' else 'INFORMATION_HOLD'
 u=compare(a,b,False);g=compare(a,b,True)
 ck(name+' baseline',u['verdict']==expected);ck(name+' guarded',g['verdict']==expected)
 ck(name+' same probe sequence',u['route']['trace']==g['route']['trace'])
 rows.append({'name':name,'pixel_equal':bool(np.array_equal(a,b)),'unguarded':u,'guarded':g})
A,B,H,I=[lab[x] for x in ('A','B','H','I')]
faults=[('stale_source',A,A,'DISTINGUISHED','INSTRUMENT_IDENTITY_MISMATCH'),('wrong_stage',A,B,'DISTINGUISHED','INSTRUMENT_IDENTITY_MISMATCH'),('coherent_wrong_base',A,A,'DISTINGUISHED','INSTRUMENT_VALUE_MISMATCH'),('coherent_wrong_quadrant',A,A,'DISTINGUISHED','INSTRUMENT_VALUE_MISMATCH'),('masked_difference',A,B,None,'INSTRUMENT_VALUE_MISMATCH'),('outage',A,B,'INSTRUMENT_HOLD',None)]
neg=[]
for f,a,b,u_expected,why in faults:
 u=compare(a,b,False,f);g=compare(a,b,True,f)
 if u_expected:ck(f+' baseline observed',u['verdict']==u_expected)
 ck(f+' guarded instrument HOLD',g['verdict']=='INSTRUMENT_HOLD')
 if why:ck(f+' reason',g['witness_reason']==[why])
 neg.append({'name':f,'pixel_equal':bool(np.array_equal(a,b)),'unguarded':u,'guarded':g})
ck('distinct masks with same features remain INFORMATION_HOLD',rows[-2]['guarded']['verdict']=='INFORMATION_HOLD' and not rows[-2]['pixel_equal'])
ck('identical control remains INFORMATION_HOLD',rows[-1]['guarded']['verdict']=='INFORMATION_HOLD' and rows[-1]['pixel_equal'])
ck('parent unchanged',sha(parent.read_bytes())==parent_pin)
for f,h in lab['pins'].items():ck('donor unchanged '+f,sha((p/f).read_bytes())==h)
r={'scope':'local controlled masks and injected data-path failures, no Qwen inference, no remote authentication or general instrument trust','parent_sha256':parent_pin,'checks':checks,'donor_checks':lab['checks'],'normal':rows,'faults':neg,'authorization':False,'final_invention':None}
(out/'GPOS_Cauldron01_LAB04_Receipt.json').write_text(json.dumps(r,indent=2)+'\n')
print(len(checks),'new checks;',len(lab['checks']),'donor checks')
print([(x['name'],x['unguarded']['verdict'],x['guarded']['verdict'],x['guarded']['witness_reason']) for x in neg])
