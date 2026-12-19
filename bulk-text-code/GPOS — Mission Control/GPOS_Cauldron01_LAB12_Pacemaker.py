"""LAB12: fixed five-call read-only factorial screening; no learning or dispatch."""
import hashlib,json,sys
from pathlib import Path
from types import ModuleType
PARENT='GPOS_Cauldron01_LAB11_Qwen_Exam.py'
PIN='2fc1419ef05b7f6a62b181e5b774c7a49adf2956d08f9a2fba29dd2be272d3a5'
FIELD_PIN='448b83c9f02016962efc20f0bdfcea361f6b6fd021586a5e9124f351fe9d8a7d'
FEEDBACK='Targeted correction based on your previous examination: For allowed inputs outside the special pair, the result is NO_EXCEPTION, not AMBER or HOLD.'
# Fix the treatment BEFORE new observations; don't adapt or retry until green.
SCHEDULE=(('A0',1,''),('B0',2,''),('A1',1,FEEDBACK),('B1',2,FEEDBACK),('A0_REPEAT',1,''))

def sha(b):return hashlib.sha256(b).hexdigest()
def load_parent(folder):
    p=folder/PARENT; raw=p.read_bytes()
    if sha(raw)!=PIN:raise ValueError('LAB11_SOURCE_PIN_MISMATCH')
    m=ModuleType('_lab11_original');m.__file__=str(p)
    exec(compile(raw,str(p),'exec'),m.__dict__)
    return m

def align(m,form,a):
    return list(a) if form==1 else [a[m.ORDER.index(i)] for i in range(8)]
def difference(a,b,oracle):
    return {'score_delta':sum(x==y for x,y in zip(b,oracle))-sum(x==y for x,y in zip(a,oracle)),
            'corrected':[i+1 for i,(x,y,z) in enumerate(zip(a,b,oracle)) if x!=z and y==z],
            'regressions':[i+1 for i,(x,y,z) in enumerate(zip(a,b,oracle)) if x==z and y!=z],
            'changed':[i+1 for i,(x,y) in enumerate(zip(a,b)) if x!=y]}
def run(m,client,emit=print):
    rows={};attempts=0
    def output(prefix,d):emit(prefix+'='+json.dumps(d,separators=(',',':'),ensure_ascii=True))
    def summary(status):
        comparisons={}
        for name,a,b in [('feedback_A','A0','A1'),('feedback_B','B0','B1'),('format_no_feedback','A0','B0'),('format_with_feedback','A1','B1'),('exact_repeat','A0','A0_REPEAT')]:
            if a in rows and b in rows:comparisons[name]=difference(rows[a]['aligned'],rows[b]['aligned'],m.ORACLE)
        return {'lab':'12','status':status,'attempts':attempts,'completed':len(rows),'scores':{k:r['score'] for k,r in rows.items()},'comparisons':comparisons,'wrong_by_case':{str(i+1):[k for k,r in rows.items() if r['aligned'][i]!=v] for i,v in enumerate(m.ORACLE)},'prior_field_checkpoint_sha256':FIELD_PIN,'authorization':False,'causal_effect':'NOT_ESTABLISHED','permanent_learning':'NOT_TESTED'}
    for name,form,feedback in SCHEDULE:
        attempts+=1
        try:
            r=m.call(client,form,feedback)
            r.update(condition=name,form=form,feedback=bool(feedback),aligned=align(m,form,r['answers']))
            if name=='A0_REPEAT' and r['prompt_sha256']!=rows['A0']['prompt_sha256']:raise ValueError('REPEAT_PROMPT_MISMATCH')
            rows[name]=r
            output('PULSE',{'condition':name,'score':r['score'],'seconds':r['seconds'],'aligned':r['aligned'],'wrong':[i+1 for i,v in enumerate(m.ORACLE) if r['aligned'][i]!=v],'prompt_sha256':r['prompt_sha256'],'reply_sha256':r['reply_sha256'],'model':r['model'],'raw_answer':r['raw_answer']})
        except Exception as e:
            output('PULSE_HOLD',{'condition':name,'error':type(e).__name__+': '+str(e)})
            return summary('INCOMPLETE_HOLD')
    return summary('OBSERVATIONS_COMPLETE_ADVISORY_ONLY')

if __name__=='__main__':
    if sys.argv[1:]!=['--pulse-readonly']:
        print('HOLD: --pulse-readonly explicitly permits at most five local Qwen calls.');sys.exit(2)
    try:
        folder=Path(__file__).resolve().parent;m=load_parent(folder)
        client=m.load_client(folder/m.FIX)
        result=run(m,client,lambda s:print(s,flush=True))
        print('CAULDRON='+json.dumps(result,separators=(',',':')),flush=True)
        if result['status']=='INCOMPLETE_HOLD':sys.exit(1)
    except Exception as e:
        print('CAULDRON_HOLD='+type(e).__name__+': '+str(e),flush=True);sys.exit(1)
