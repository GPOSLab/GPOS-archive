"""LAB13: five bounded read-only representation comparisons. No training or dispatch."""
import hashlib,json,sys,time
from pathlib import Path
from types import ModuleType
PARENT='GPOS_Cauldron01_LAB11_Qwen_Exam.py'
PIN='2fc1419ef05b7f6a62b181e5b774c7a49adf2956d08f9a2fba29dd2be272d3a5'
PRIOR_FIELD_PIN='177099927e533be7df63683d1be1b9201750c272d0e9aa547eae17db8e3c16f2'
# Explicit finite truth table and validity-first logic, not new GPOS language/authority.
TABLE='Current lesson (decision table):\nvariant | mode | result\nA | M1 | NO_EXCEPTION\nA | M2 | AMBER\nB | M1 | NO_EXCEPTION\nB | M2 | NO_EXCEPTION\nAny pair not listed, including a missing field: HOLD.'
GATE='Current lesson (ordered decision rules; stop at first matching rule):\n1. IF variant is not in {A, B} OR mode is not in {M1, M2}, return HOLD. Missing fields are outside these sets.\n2. IF variant = A AND mode = M2, return AMBER.\n3. ELSE return NO_EXCEPTION.'
SCHEDULE=(('ENGLISH','E'),('TABLE','T'),('GATE','G'),('TABLE_REPEAT','T'),('ENGLISH_REPEAT','E'))
def sha(b):return hashlib.sha256(b).hexdigest()
def load_parent(folder):
    p=folder/PARENT;raw=p.read_bytes()
    if sha(raw)!=PIN:raise ValueError('LAB11_SOURCE_PIN_MISMATCH')
    m=ModuleType('_lab11_original');m.__file__=str(p);exec(compile(raw,str(p),'exec'),m.__dict__);return m

def make_task(m,kind):
    task=m.task(1)
    if not task.startswith(m.RULE+'\n'):raise ValueError('RULE_BOUNDARY_MISMATCH')
    if kind=='E':return task
    rule={'T':TABLE,'G':GATE}[kind]
    return rule+task[len(m.RULE):]

def diff(a,b,truth):
    return {'delta':sum(y==z for y,z in zip(b,truth))-sum(x==z for x,z in zip(a,truth)),
            'corrected':[i+1 for i,(x,y,z) in enumerate(zip(a,b,truth)) if x!=z and y==z],
            'regressions':[i+1 for i,(x,y,z) in enumerate(zip(a,b,truth)) if x==z and y!=z],
            'changed':[i+1 for i,(x,y) in enumerate(zip(a,b)) if x!=y]}

def run(m,client,emit=print):
    rows={};attempts=0
    def output(prefix,d):emit(prefix+'='+json.dumps(d,separators=(',',':'),ensure_ascii=True))
    def summary(status):
        comparisons={}
        for name,a,b in [('table_vs_english','ENGLISH','TABLE'),('gate_vs_english','ENGLISH','GATE'),('table_repeat','TABLE','TABLE_REPEAT'),('english_repeat','ENGLISH','ENGLISH_REPEAT')]:
            if a in rows and b in rows:comparisons[name]=diff(rows[a]['answers'],rows[b]['answers'],m.ORACLE)
        return {'lab':'13','status':status,'attempts':attempts,'completed':len(rows),'scores':{k:r['score'] for k,r in rows.items()},'comparisons':comparisons,'wrong_by_case':{str(i+1):[k for k,r in rows.items() if r['answers'][i]!=v] for i,v in enumerate(m.ORACLE)},'prior_field_reference_sha256':PRIOR_FIELD_PIN,'authorization':False,'causal_effect':'NOT_ESTABLISHED','permanent_learning':'NOT_TESTED'}
    for name,kind in SCHEDULE:
        attempts+=1
        try:
            task=make_task(m,kind);t=time.monotonic();reply=client(m.SYSTEM,task);elapsed=round(time.monotonic()-t,3)
            ans=m.examine(reply)
            for field in ('prompt_sha256','reply_sha256'):
                val=reply.get(field)
                if not isinstance(val,str) or len(val)!=64 or any(c not in '0123456789abcdef' for c in val):raise ValueError('BAD_FINGERPRINT_'+field)
            if name.endswith('_REPEAT') and reply['prompt_sha256']!=rows[name.removesuffix('_REPEAT')]['prompt_sha256']:raise ValueError('REPEAT_PROMPT_MISMATCH')
            if rows and reply.get('model_reported')!=rows['ENGLISH']['model']:raise ValueError('MODEL_REPORT_CHANGED')
            r={'condition':name,'score':sum(a==b for a,b in zip(ans,m.ORACLE)),'seconds':elapsed,'answers':ans,'wrong':[i+1 for i,(a,b) in enumerate(zip(ans,m.ORACLE)) if a!=b],'prompt_sha256':reply['prompt_sha256'],'reply_sha256':reply['reply_sha256'],'model':reply.get('model_reported'),'raw_answer':reply['answer']}
            rows[name]=r;output('PULSE',r)
        except Exception as exc:
            output('PULSE_HOLD',{'condition':name,'error':type(exc).__name__+': '+str(exc)})
            return summary('INCOMPLETE_HOLD')
    return summary('OBSERVATIONS_COMPLETE_ADVISORY_ONLY')

if __name__=='__main__':
    if sys.argv[1:]!=['--compare-readonly']:
        print('HOLD: --compare-readonly permits at most five local Qwen requests.');sys.exit(2)
    try:
        folder=Path(__file__).resolve().parent;m=load_parent(folder);client=m.load_client(folder/m.FIX)
        result=run(m,client,lambda s:print(s,flush=True));print('CAULDRON='+json.dumps(result,separators=(',',':')),flush=True)
        if result['status']=='INCOMPLETE_HOLD':sys.exit(1)
    except Exception as exc:
        print('CAULDRON_HOLD='+type(exc).__name__+': '+str(exc),flush=True);sys.exit(1)
