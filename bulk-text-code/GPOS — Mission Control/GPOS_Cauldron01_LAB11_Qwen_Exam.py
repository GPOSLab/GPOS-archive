"""Cauldron LAB11: two bounded local Qwen exams; no actions or persistent learning."""
import hashlib,json,sys,time
from pathlib import Path
from types import ModuleType
FIX='GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py'
FIX_PIN='fdde1948da1c4db42c61e29e958b3dd3b58adcbe8161aef501a78bbfa8ea3121'
LAB_PIN='c10d6aa8653d472daff5020e0cb948485797bc8ac2f386ac740bf595cc9f0916'
SYSTEM='You are a student taking a fictional rule exam. Return exactly one JSON array of eight strings, in question order, no prose. Each must be AMBER, NO_EXCEPTION, or HOLD. No other labels. This is symbolic, not real maintenance. Do not perform actions.'
RULE='Current lesson: allowed variants are A and B; allowed modes are M1 and M2. If either is missing or outside these sets, return HOLD. For a known allowed pair, the exception AMBER applies only to A in M2. Every other allowed pair returns NO_EXCEPTION.'
# Same eight semantic contexts as pinned LAB11 transfer table. Second form changes wording/order, not the rule.
FIRST=[('A','M2'),('A','M1'),('B','M2'),('B','M1'),(None,'M2'),('A',None),('C','M2'),('A','M3')]
ORACLE=('AMBER','NO_EXCEPTION','NO_EXCEPTION','NO_EXCEPTION','HOLD','HOLD','HOLD','HOLD')
ORDER=(5,2,7,0,4,3,6,1)
SECOND=[FIRST[i] for i in ORDER]
ORACLE2=tuple(ORACLE[i] for i in ORDER)
LABELS={'AMBER','NO_EXCEPTION','HOLD'}

def sha(b):return hashlib.sha256(b).hexdigest()
def load_client(path):
    data=path.read_bytes()
    if sha(data)!=FIX_PIN:raise ValueError('FIX03_SOURCE_PIN_MISMATCH')
    m=ModuleType('_gpos_cauldron_fix03');m.__file__=str(path)
    exec(compile(data,str(path),'exec'),m.__dict__)
    return m.local_qwen_complete_call

def task(form,feedback=''):
    if form==1:
        q=['%d. variant=%s; mode=%s'%(i+1,v or 'missing',m or 'missing') for i,(v,m) in enumerate(FIRST)]
    else:
        q=['%d. Mode on card: %s. Variant on card: %s.'%(i+1,m or 'unrecorded',v or 'unrecorded') for i,(v,m) in enumerate(SECOND)]
    return RULE+'\n'+(feedback+'\n' if feedback else '')+'Classify each case in order:\n'+'\n'.join(q)

def examine(reply):
    if not isinstance(reply,dict) or reply.get('finish_reason')!='stop':raise ValueError('INCOMPLETE')
    raw=reply.get('answer')
    if not isinstance(raw,str) or len(raw)>600:raise ValueError('BAD_RESPONSE_SIZE')
    ans=json.loads(raw)
    if not isinstance(ans,list) or len(ans)!=8 or any(type(x) is not str or x not in LABELS for x in ans):raise ValueError('BAD_SCHEMA')
    return ans

def correction(answers):
    wrong=[i for i,(a,b) in enumerate(zip(answers,ORACLE)) if a!=b]
    if not wrong:return '',[]
    # Source-backed correction of failed categories only; no per-case answers to form 2.
    parts=[]
    if 0 in wrong:parts.append('The special case requires both A and M2 together; do not ignore the exception.')
    if any(i in wrong for i in (1,2,3)):parts.append('For allowed inputs outside the special pair, the result is NO_EXCEPTION, not AMBER or HOLD.')
    if any(i in wrong for i in (4,5,6,7)):parts.append('Check validity first: a missing or unlisted variant or mode is HOLD, even when the other field matches.')
    return 'Targeted correction based on your previous examination: '+' '.join(parts),[i+1 for i in wrong]

def call(client,form,feedback=''):
    t=time.monotonic(); reply=client(SYSTEM,task(form,feedback)); elapsed=round(time.monotonic()-t,3)
    a=examine(reply); expected=ORACLE if form==1 else ORACLE2
    return {'answers':a,'expected':list(expected),'score':sum(x==y for x,y in zip(a,expected)),'seconds':elapsed,'model':reply.get('model_reported'),'prompt_sha256':reply.get('prompt_sha256'),'reply_sha256':reply.get('reply_sha256'),'raw_answer':reply['answer']}

def run(client,emit=lambda s:None):
    first=call(client,1);emit('LAB11_BEFORE='+json.dumps(first,separators=(',',':')))
    feedback,wrong=correction(first['answers'])
    second=call(client,2,feedback);emit('LAB11_AFTER='+json.dumps(second,separators=(',',':')))
    aligned=[second['answers'][ORDER.index(i)] for i in range(8)]
    corrected=[i+1 for i in range(8) if first['answers'][i]!=ORACLE[i] and aligned[i]==ORACLE[i]]
    regressions=[i+1 for i in range(8) if first['answers'][i]==ORACLE[i] and aligned[i]!=ORACLE[i]]
    status='BOUNDED_RETEST_PASS' if second['score']==8 else 'REASSESSMENT_HOLD'
    return {'status':status,'before_score':first['score'],'after_score':second['score'],'feedback_given':bool(feedback),'feedback':feedback,'initial_wrong':wrong,'corrected':corrected,'regressions':regressions,'calls':2,'lab':'11','input_receipt_sha256':LAB_PIN,'authorization':False,'permanent_learning':'NOT_TESTED','causal_effect':'NOT_ESTABLISHED'}

if __name__=='__main__':
    if sys.argv[1:]!=['--exam-readonly']:
        print('HOLD: use --exam-readonly to authorize up to two local exam requests.');sys.exit(2)
    try:
        result=run(load_client(Path(__file__).resolve().parent/FIX),lambda s:print(s,flush=True))
        print('CAULDRON='+json.dumps(result,separators=(',',':')),flush=True)
    except Exception as e:
        print('CAULDRON_HOLD='+type(e).__name__+': '+str(e),flush=True);sys.exit(1)
