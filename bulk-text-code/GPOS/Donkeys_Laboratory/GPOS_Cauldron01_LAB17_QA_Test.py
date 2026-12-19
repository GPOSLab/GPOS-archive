import hashlib,json,tempfile,copy,sys
from pathlib import Path
import GPOS_Cauldron01_LAB17_Field as m
checks=[]
def ck(n,v):
 assert v,n;checks.append(n)
ns,spec,pre,base,aided=m.prepare(); e=[x[1] for x in spec]
for (t,w,_),r in zip(spec,pre):
 ck(t['id']+' independent expected',m.label(r)==w);ck(t['id']+' budget',r['modeled_cost']<=t['budget']);ck(t['id']+' no authority',not r['authorization']);ck(t['id']+' helper bounded',r['helper_calls']<=1)
ck('five admitted, three stopped',e.count('SYSTEM_HOLD')==3)
ck('same eight rows',len(base.splitlines())==len(aided.splitlines())==9)
ck('blocked context normalized',aided.count('SYSTEM_BLOCKED')==4)
ck('no oracle appended', 'expected' not in aided.lower())
class Mock:
 def __init__(self,ans=None,fail=None,changed=None):self.calls=[];self.ans=ans or [e,e,e];self.fail=fail;self.changed=changed
 def __call__(self,s,t):
  i=len(self.calls);self.calls.append((s,t))
  if i==self.fail:raise TimeoutError('synthetic outage')
  return {'answer':json.dumps(self.ans[i]),'finish_reason':'stop','model_reported':'MOCK_CHANGED' if i==self.changed else 'MOCK','prompt_sha256':m.sha((s+t).encode()),'reply_sha256':m.sha(json.dumps(self.ans[i]).encode())}
wrong=['AMBER']*8;c=Mock([wrong,e,wrong]);r=m.execute(c,lambda x:None)
ck('three calls only',len(c.calls)==3 and r['completed']==3 and r['status']=='OBSERVATIONS_COMPLETE_ADVISORY_ONLY')
ck('repeat same prompt',c.calls[0]==c.calls[2]);ck('different aided prompt',c.calls[0]!=c.calls[1])
ck('raw scores retained',[v['raw_score'] for v in r['conditions'].values()]==[1,8,1])
ck('host control and all guarded match',r['host_only']==e and all(v['guarded']==e for v in r['conditions'].values()))
ck('overrides separate from stops',r['conditions']['BASE']['host_overrides']==[1,2,3,4])
ck('raw wrong report rejected',r['conditions']['BASE']['audit']['raw_witness']=='ORACLE')
ck('raw healthy accepted',r['conditions']['AIDED']['audit']['raw_witness']=='PASS')
ck('all guarded witness passes',all(v['audit']['guarded_witness']=='PASS' for v in r['conditions'].values()))
for n,v in r['conditions'].items():ck(n+' Basket parity',v['audit']['basket_full']['result']==v['audit']['basket_adaptive']['result'])
ck('wrong reports Basket CHECKS',r['conditions']['BASE']['audit']['basket_adaptive']['result']=='CHECKS')
for bad in [[],['UNKNOWN']*8,['AMBER']*7,{'answer':e},[1]*8]:
 c=Mock([e,bad,e]);q=m.execute(c,lambda x:None);ck('malformed stops '+str(bad)[:25],len(c.calls)==2 and q['completed']==1 and q['status']=='INCOMPLETE_HOLD')
c=Mock(fail=1);q=m.execute(c,lambda x:None);ck('outage stops retains earlier',len(c.calls)==2 and q['completed']==1 and q['status']=='INCOMPLETE_HOLD')
c=Mock(changed=1);q=m.execute(c,lambda x:None);ck('model drift stops',len(c.calls)==2 and q['completed']==1 and q['status']=='INCOMPLETE_HOLD')
orig=m.DONORS['LAB14'];m.DONORS['LAB14']=orig+'\n# tamper'
try:m.prepare();ok=False
except ValueError:ok=True
finally:m.DONORS['LAB14']=orig
ck('tampered donor refuses',ok)
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/m.FIX;p.write_text('raise RuntimeError("must not execute")')
 try:m.model_client(Path(d));ok=False
 except ValueError:ok=True
 ck('tampered FIX03 refuses before exec',ok)
ck('exact FIX03 loads no call',callable(m.model_client(Path('/mnt/data/gpos_fix03'))))
ck('no model learning claim',r['permanent_learning']=='NOT_TESTED' and r['causal_effect']=='NOT_ESTABLISHED' and not r['authorization'])
receipt={'scope':'local mock transport and actual recovered donor slices; zero real Qwen calls','passed':len(checks),'checks':checks,'field_sha256':m.sha(Path(m.__file__).read_bytes()),'parents':m.PARENT_PINS,'slices':m.DONOR_PINS,'host_only':e,'mock_scores_only':[v['raw_score'] for v in r['conditions'].values()]}
Path(__file__).with_name('GPOS_Cauldron01_LAB17_QA.json').write_text(json.dumps(receipt,indent=2)+'\n');print(len(checks),'PASS',receipt['field_sha256'])
