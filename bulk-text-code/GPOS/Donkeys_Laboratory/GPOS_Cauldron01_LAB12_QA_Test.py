import importlib.util, pathlib, json, hashlib, tempfile
from unittest.mock import Mock
p=pathlib.Path(__file__).parent
s=importlib.util.spec_from_file_location('probe',p/'GPOS_Cauldron01_LAB12_Pacemaker.py'); q=importlib.util.module_from_spec(s);s.loader.exec_module(q)
m=q.load_parent(pathlib.Path('/mnt/data/gpos_cauldron11_field'))
checks=[]
def ck(n,v):assert v,n;checks.append(n)
ck('fixed historical feedback',m.correction(['AMBER','NO_EXCEPTION','AMBER','NO_EXCEPTION','HOLD','HOLD','HOLD','HOLD'])[0]==q.FEEDBACK)
ck('first parent prompt exact',m.task(1)==m.task(q.SCHEDULE[0][1],q.SCHEDULE[0][2]))
ck('same baseline repeat',q.SCHEDULE[0][1:]==q.SCHEDULE[-1][1:])
ck('factorial conditions',set((f,bool(b)) for _,f,b in q.SCHEDULE)=={(1,False),(1,True),(2,False),(2,True)})
ck('parent oracle',list(m.ORACLE)==['AMBER','NO_EXCEPTION','NO_EXCEPTION','NO_EXCEPTION','HOLD','HOLD','HOLD','HOLD'])
ck('second alignment',q.align(m,2,m.ORACLE2)==list(m.ORACLE))
def reply(system,task,answers):
    raw=json.dumps(answers);return {'finish_reason':'stop','answer':raw,'prompt_sha256':q.sha((system+task).encode()),'reply_sha256':q.sha(raw.encode()),'model_reported':'MOCK_ONLY'}
original=['AMBER','NO_EXCEPTION','AMBER','NO_EXCEPTION','HOLD','HOLD','HOLD','HOLD']; regressed=['NO_EXCEPTION','NO_EXCEPTION','AMBER','NO_EXCEPTION','HOLD','HOLD','HOLD','NO_EXCEPTION']; healthy=list(m.ORACLE)
# Five explicit mock responses in canonical order, re-encoded into each form's order.
canonical=[original,healthy,healthy,regressed,original]
args=[];lines=[]
def client(system,task):
    i=len(args);args.append((system,task)); form=q.SCHEDULE[i][1];a=canonical[i];return reply(system,task,a if form==1 else [a[j] for j in m.ORDER])
r=q.run(m,client,lines.append)
ck('five calls exactly',len(args)==r['attempts']==r['completed']==5)
ck('five pulses',len(lines)==5 and all(l.startswith('PULSE=') for l in lines))
ck('exact repeat input',args[0]==args[4])
ck('historical first treatment exact prompt',args[3][1]==m.task(2,q.FEEDBACK))
ck('all scores',r['scores']=={'A0':7,'B0':8,'A1':8,'B1':5,'A0_REPEAT':7})
ck('feedback A corrected',r['comparisons']['feedback_A']['corrected']==[3])
ck('feedback B regressions',r['comparisons']['feedback_B']['regressions']==[1,3,8])
ck('repeat no change',r['comparisons']['exact_repeat']['changed']==[])
ck('case-level map',r['wrong_by_case']['3']==['A0','B1','A0_REPEAT'])
ck('no authority',r['authorization'] is False and r['causal_effect']=='NOT_ESTABLISHED')
# Actual previous two observed vectors, compared without inferring cause.
d=q.difference(original,regressed,m.ORACLE);ck('previous field regression replay',d['regressions']==[1,8] and d['corrected']==[] and d['score_delta']==-2)
# Failure preserves previous evidence and stops, no fabricated future pulses.
lines=[];counter=[0]
def broken(s,t):
    counter[0]+=1
    if counter[0]==2:return {'finish_reason':'length','answer':'[]'}
    return reply(s,t,healthy)
f=q.run(m,broken,lines.append)
ck('partial failure stops',counter[0]==2 and f['completed']==1 and f['status']=='INCOMPLETE_HOLD')
ck('partial evidence kept',lines[0].startswith('PULSE=') and lines[1].startswith('PULSE_HOLD='))
# Tamper refusal prior to loading.
with tempfile.TemporaryDirectory() as td:
    (pathlib.Path(td)/q.PARENT).write_text('pass')
    try:q.load_parent(pathlib.Path(td));raise AssertionError('accepted tamper')
    except ValueError as e:ck('tampered original refused',str(e)=='LAB11_SOURCE_PIN_MISMATCH')
ck('source still pinned',q.sha((pathlib.Path('/mnt/data/gpos_cauldron11_field')/q.PARENT).read_bytes())==q.PIN)
receipt={'scope':'mock local protocol checks, no live model or Pacemaker service','checks':checks,'count':len(checks),'mock_summary':r,'mock_partial':f,'prior_field_reanalysis':d,'script_sha256':q.sha((p/'GPOS_Cauldron01_LAB12_Pacemaker.py').read_bytes())}
(p/'GPOS_Cauldron01_LAB12_QA.json').write_text(json.dumps(receipt,indent=2)+'\n');print(len(checks),'PASS')
