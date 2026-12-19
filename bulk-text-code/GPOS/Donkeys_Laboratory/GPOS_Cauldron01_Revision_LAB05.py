'''Disposable LAB05: revision and bounded fallback. Usage: script.py donor_dir LAB03.py LAB04.py POIROT.zip out_dir'''
import ast,sys,json,hashlib,zipfile,types,dataclasses,copy
from pathlib import Path
import numpy as np
sha=lambda b:hashlib.sha256(b).hexdigest()
p,lab03,lab04,poirot,out=map(Path,sys.argv[1:]);out.mkdir(parents=True,exist_ok=True)
pump=p/'TOOL003_PUMPKIN_v2.0_GUARDED_EXECUTION_ISOLATED_CANDIDATE.zip'
pins={lab03:'89221076adabb3ee4aa21c44634b3d3155ca52b7b90aca46a03af3fb8ee158f1',lab04:'f2879eeb0d6dcc62a64dfc8f7abeb8108b5b5528daedaa9ffa7e3eb8bc79de71',poirot:'1b459a90f77f1547ccc5698187ffeadc584d4507515916409f79c1c1a9ec84fb',pump:'f0213bbbbe965f5eb639df9ae50bda142b6ff6c1604aeb22a0dfcbc417f0f17c'}
checks=[]
def ck(name,ok):
 if not ok:raise AssertionError(name)
 checks.append(name)
for f,h in pins.items():ck('pin '+f.name,sha(f.read_bytes())==h)
with zipfile.ZipFile(pump) as z:
 ck('Pumpkin CRC',z.testzip() is None);ps=z.read('legacy_v1_2/pumpkin_loop_breaker.py')
with zipfile.ZipFile(poirot) as z:
 ck('POIROT CRC',z.testzip() is None);ws=z.read('exp004_lab03/lab03.py')
mod=types.ModuleType('_lab05_pumpkin');sys.modules[mod.__name__]=mod;exec(compile(ps,'pumpkin_loop_breaker.py','exec'),mod.__dict__)
# Exact prior comparator and donor setup, no change to original guard.
s=lab04.read_text();anchor='rows=[]\nfor name,a,b,want in lab[\'fixtures\']:'
ck('LAB04 unique source anchor',s.count(anchor)==1)
old=sys.argv;sys.argv=[str(lab04),str(p),str(lab03),str(out)];parent={};exec(compile(s.split(anchor)[0],str(lab04),'exec'),parent);sys.argv=old
lab=parent['lab'];compare=parent['compare']
# Use original inspector only as advisory; hard recovery permission is explicit here.
def inspect(action,delta):
 return dataclasses.asdict(mod.inspect(candidate='Revise bounded local mask comparison',recent_assistant=[],resolved_questions=set(),candidate_questions=[],previous_failed_action='repeat original measurement route',proposed_action=action,material_delta=delta,continuity_required=True,state_anchor={'project':'Cauldron01','current_state':'INSTRUMENT_HOLD','last_verified':'LAB04 witness rejection','next_step':'bounded changed instrument or HOLD'},source_freshness_required=True,source_freshness_verified=True))
def run(a,b,fault=None,alternative='direct',budget=1):
 # In this lab the two input masks are trusted local fixture snapshots, not remote evidence.
 a,b=a.copy(),b.copy();a.flags.writeable=False;b.flags.writeable=False
 source=[sha(x.tobytes()) for x in (a,b)]
 initial=compare(a,b,False,fault);guarded=compare(a,b,True,fault)
 trace=[{'stage':'original_observation','verdict':initial['verdict'],'accepted':False}, {'stage':'guarded_reassessment','verdict':guarded['verdict']}]
 result=guarded['verdict']; attempts=0; gate=None
 if result=='INSTRUMENT_HOLD':
  trace.append({'stage':'retract_original','verdict':initial['verdict'],'reason':guarded['witness_reason'] or ['instrument error']})
  action='repeat original measurement route' if alternative=='repeat' else 'compare original local pixel snapshots directly'
  gate=inspect(action,None if alternative=='repeat' else 'independent pixel arithmetic, no failed PCM or feature reader')
  if budget!=1 or alternative=='repeat' or gate['status']!='PASS':
   trace.append({'stage':'STOP','reason':'budget or unchanged route'})
  else:
   attempts=1
   # No arbitrary instrument execution; only one fixed local fallback.
   try:
    if alternative=='unavailable':raise ValueError('ALTERNATIVE_UNAVAILABLE')
    aa,bb=a,b
    if alternative=='wrong_source':bb=lab['C'].copy()
    if [sha(x.tobytes()) for x in (aa,bb)]!=source:raise ValueError('ALTERNATIVE_SOURCE_MISMATCH')
    # Different algorithm from geometry/PCM path; compare all bytes, not meaning.
    differing=int(np.count_nonzero(aa!=bb)); claim=differing
    if alternative=='wrong_value':claim=differing+1
    if claim!=sum(x!=y for x,y in zip(aa.tobytes(),bb.tobytes())):raise ValueError('ALTERNATIVE_VALUE_MISMATCH')
    result='RECOVERED_PIXEL_DIFFERENCE' if claim else 'RECOVERED_EXACT_PIXEL_EQUALITY'
    trace.append({'stage':'alternative_verified','differing_pixels':claim,'verdict':result,'source_sha256':source})
   except ValueError as exc:trace.append({'stage':'STOP','reason':str(exc)})
 return {'original':initial['verdict'],'guarded':guarded['verdict'],'final':result,'trace':trace,'alternative_attempts':attempts,'pumpkin':gate,'source_sha256':source,'authorization':False}
rows=[]; expected={}
def case(name,a,b,fault,want,alternative='direct',budget=1):
 r=run(a,b,fault,alternative,budget);rows.append({'name':name,**r});expected[('mask',name)]=want
 ck(name+' final',r['final']==want);ck(name+' at most one alternative',r['alternative_attempts']<=1);ck(name+' no authorization',r['authorization'] is False)
 if r['guarded']=='INSTRUMENT_HOLD':ck(name+' rejected conclusion retained',any(t['stage']=='retract_original' and t['verdict']==r['original'] for t in r['trace']))
 else:ck(name+' no fallback on healthy route',r['alternative_attempts']==0)
 return r
for name,a,b,want in lab['fixtures']:case('healthy_'+name,a,b,None,'DISTINGUISHED' if want=='DISTINGUISHED' else 'INFORMATION_HOLD')
A,B=lab['A'],lab['B']
for f,a,b in [('stale_source',A,A),('wrong_stage',A,B),('coherent_wrong_base',A,A),('coherent_wrong_quadrant',A,A),('masked_difference',A,B),('outage',A,B)]:
 r=case('recover_'+f,a,b,f,'RECOVERED_EXACT_PIXEL_EQUALITY' if np.array_equal(a,b) else 'RECOVERED_PIXEL_DIFFERENCE');ck(f+' changed path',r['pumpkin']['status']=='PASS' and r['alternative_attempts']==1)
for alt in ['repeat','unavailable','wrong_source','wrong_value']:
 r=case('blocked_'+alt,A,A,'coherent_wrong_base','INSTRUMENT_HOLD',alt);ck(alt+' no accepted replacement',not any(t['stage']=='alternative_verified' for t in r['trace']))
 if alt=='repeat':ck('Pumpkin unchanged retry blocked',r['pumpkin']['status']=='HOLD_RECOVER' and r['alternative_attempts']==0)
case('budget_exhausted',A,A,'coherent_wrong_base','INSTRUMENT_HOLD',budget=0)
# Original POIROT exact witness function; new test oracle, all release false (no case named 'none').
raw=json.dumps(rows,sort_keys=True,separators=(',',':')).encode();wn=[n for n in ast.parse(ws).body if isinstance(n,ast.FunctionDef) and n.name=='witness'];ck('POIROT exact witness AST',len(wn)==1)
ctx={'sha':sha,'pin':sha(raw),'expected':expected};exec(compile(ast.Module(body=wn,type_ignores=[]),'original POIROT witness','exec'),ctx);w=ctx['witness']
report={'scope':'local synthetic','executed':True,'evidence':sha(raw),'checks':[{'job':'mask','fault':r['name'],'verdict':r['final'],'release':False} for r in rows]}
for name,want in [('healthy','PASS'),('omit','COVERAGE'),('duplicate','COVERAGE'),('wrong_claim','ORACLE'),('release','ORACLE'),('tamper','EVIDENCE'),('native','SCOPE')]:
 c=copy.deepcopy(report);b=raw
 if name=='omit':c['checks'].pop()
 if name=='duplicate':c['checks'][-1]=c['checks'][0]
 if name=='wrong_claim':c['checks'][-1]['verdict']='DISTINGUISHED'
 if name=='release':c['checks'][0]['release']=True
 if name=='tamper':b+=b' '
 if name=='native':c['scope']='native'
 ck('POIROT '+name,w(c,b)==want)
for f,h in pins.items():ck('unchanged '+f.name,sha(f.read_bytes())==h)
for f,h in lab['pins'].items():ck('unchanged '+f,sha((p/f).read_bytes())==h)
receipt={'scope':'same-author offline local mask fixtures; no live Qwen, no independent calibration or semantic equivalence','checks':checks,'donor_checks':lab['checks'],'rows':rows,'parent_pins':{x.name:h for x,h in pins.items()},'pumpkin_member_sha256':sha(ps),'poirot_member_sha256':sha(ws),'evidence_sha256':sha(raw),'authorization':False,'final_invention':None}
(out/'GPOS_Cauldron01_LAB05_Receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(len(checks),'new assertions;',len(lab['checks']),'donor checks;',len(rows),'cases');print([(r['name'],r['original'],r['guarded'],r['final']) for r in rows])
