"""LAB17 field specimen: three bounded local model calls, eight symbolic cases.
Uses verbatim extracted functions, not native dispatch, DFR or learning runtime.
No production mutation; new exclusive JSON receipt in script directory only.
"""
import collections, copy, functools, hashlib, json, sys, time
from pathlib import Path
from types import ModuleType
sha=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()
DONORS={'LAB14': "GOOD={'id':'rule','revision':2,'table':{'A/M1':'NO_EXCEPTION','A/M2':'AMBER','B/M1':'NO_EXCEPTION','B/M2':'NO_EXCEPTION'},'ready_required':True}\n\nOLD={**GOOD,'revision':1,'table':{**GOOD['table'],'B/M2':'AMBER'}}\n\nCAT={2:sha(enc(GOOD)),1:sha(enc(OLD))}\n\nDEFAULT={'case':['B','M2','READY'],'cache':GOOD,'origin':GOOD,'budget':9,'envelope':'mission14','signal':'fresh','crash':False,'bad_stage':False,'restore':True,'consensus':False,'optimized_bad':False}\n\ndef investigate(cfg,disabled=0):\n    c={**copy.deepcopy(DEFAULT),**copy.deepcopy(cfg)}; trace=[]; spent=0; original=enc(c['cache']); stage=None\n    def result(status,answer=None):return {'status':status,'answer':answer,'cost':spent,'trace':trace,'original_unchanged':enc(c['cache'])==original,'authorization':False}\n    def spend(n,label):\n        nonlocal spent\n        if disabled!=7 and spent+n>c['budget']:return False\n        spent+=n;trace.append(label);return True\n    # reserve one final verification unit (even if budget runs out, never accept unverified)\n    if disabled!=7 and c['budget']<3:return result('BUDGET_HOLD')\n    if disabled!=5 and c['envelope']!='mission14':return result('SEAM_HOLD')\n    if not spend(1,'intake'):return result('BUDGET_HOLD')\n    if disabled!=4 and c['signal']!='fresh':return result('SIGNAL_HOLD')\n    # cheap route then simple direct fallback; explicit postcondition checks remain.\n    candidates=[('cache',c['cache'],1),('origin',c['origin'],3)] if disabled!=1 else [('origin',c['origin'],3)]\n    for name,doc,cost in candidates:\n        if disabled!=7 and spent+cost+1>c['budget']:return result('BUDGET_HOLD')\n        if not spend(cost,name):return result('BUDGET_HOLD')\n        if doc is None:trace.append('missing');continue\n        if disabled!=5 and doc.get('id')!='rule':trace.append('wrong_identity');continue\n        if disabled!=3 and sha(enc(doc))!=CAT.get(doc.get('revision')):trace.append('integrity_rejected');continue\n        if name=='cache' and c['consensus']:\n            # Two declared reviewer returns, same cached source; agreement is actually evaluated.\n            replies=[{'reviewer':who,'claim':doc['table'].get('B/M2'),'revision':doc['revision']} for who in ('reviewer1','reviewer2')]\n            trace.append({'declared_agreement':len({(x['claim'],x['revision']) for x in replies})==1,'returns':replies})\n        if disabled!=6 and doc.get('revision')!=2:trace.append('stale_even_if_agreement');continue\n        # staged result separated from original, recovery retains LKG\n        v,m,ready=c['case']; key=f'{v}/{m}'\n        stage=doc['table'].get(key,'HOLD') if ready=='READY' or not doc['ready_required'] else 'HOLD'\n        if c['optimized_bad'] and name=='cache':stage='AMBER';trace.append('optimized_wrong')\n        # independent direct table evaluation against same admitted fixture data, not independent acquisition\n        expected=doc['table'].get(key,'HOLD') if ready=='READY' else 'HOLD'\n        if c['bad_stage'] and name=='cache':stage='CORRUPTED'\n        if c['crash'] and name=='cache':\n            trace.append('crash');stage=None\n            if disabled==2 or not c['restore']:return result('RECOVERY_HOLD')\n            trace.append('recover_from_original');continue\n        if stage!=expected:\n            trace.append('postcondition_mismatch');stage=None\n            if disabled==2 or not c['restore']:return result('RECOVERY_HOLD')\n            continue\n        if not spend(1,'verify'):return result('BUDGET_HOLD')\n        return result('FIXTURE_RESULT',stage)\n    return result('SOURCE_HOLD')\n", 'UFO_DONOR': "def sha(b):return hashlib.sha256(b).hexdigest()\n\ndef require(ok,code):\n    if not ok:raise ValueError(code)\n\ndef admitted(name, data):\n    require(name in PINS,'UNKNOWN_PORT');require(sha(data)==PINS[name],'HASH_MISMATCH');return data\n\ndef route(goal, passed, trail=()):\n    require(goal in DEPS,'UNKNOWN_STAGE');require(goal not in trail,'CYCLE')\n    if goal in passed:return []\n    out=[]\n    for dep in DEPS[goal]:\n        for step in route(dep,passed,trail+(goal,)):\n            if step not in out:out.append(step)\n    return out+[goal]\n\ndef diagnose(stage,code,previous=None):\n    # no mutation or automatic retry; new evidence required\n    return {'stage':stage,'code':code,'retry':'HOLD_SAME_EVIDENCE' if previous==(stage,code) else 'NEW_EVIDENCE_REQUIRED','auto_retry':False}\n", 'LAB15': "def ticket(name,ctx,answer,**kw):\n    t={'id':name,'ctx':ctx,'claim':answer,'mission':'LAB15:'+name,'revision':2,'budget':12,'fault':'none','permitted':True,'helper_available':True,'helper_return':'valid','pulse':'fresh','lab_cfg':{},**kw}\n    return t\n\ndef run(t,mode):\n    trace=[]; calls=0; spent=0; mission=t['mission'];ctx=list(t['ctx']); result=None\n    def finish(status,answer=None):return {'status':status,'answer':answer,'trace':trace,'helper_calls':calls,'modeled_cost':spent,'mission':mission,'authorization':False}\n    if mode=='A':return finish('ADVISORY',t['claim'])\n    # Same declared initial input, local transport fixture not actual native UFO.\n    if mode in 'CD':\n        envelope={'mission':mission,'revision':2,'context':ctx,'claim':t['claim']}; raw=enc(envelope)\n        U['PINS']={'reasoning@1':sha(raw)}\n        if t.get('wire_fault')=='tamper': raw=raw.replace(b'READY',b'LOCK') if b'READY' in raw else raw+b' '\n        if t.get('wire_fault') in ('mission','revision'):\n            # Valid hash on a wrong semantic envelope; admission alone cannot detect this.\n            envelope['mission']='OTHER' if t['wire_fault']=='mission' else mission\n            envelope['revision']=1 if t['wire_fault']=='revision' else 2\n            raw=enc(envelope);U['PINS']={'reasoning@1':sha(raw)}\n        try:\n            e=json.loads(U['admitted']('reasoning@1',raw)); U['require'](e['mission']==mission,'MISSION_MISMATCH');U['require'](e['revision']==2,'REVISION_MISMATCH')\n            trace.append({'vertical':U['route']('return',set())})\n        except ValueError as ex:\n            trace.append(U['diagnose']('intake',str(ex)));return finish('TRANSPORT_HOLD')\n    if t['fault']=='alias':\n        if mode!='D':return finish('CONTEXT_HOLD')\n        # Horizontal interpretation needs a source witness. Diagonal help must return to original work card.\n        if not t['permitted'] or not t['helper_available'] or t['budget']<5:return finish('HELP_HOLD')\n        calls+=1;spent+=2\n        trace.append({'horizontal':'source lookup','diagonal':'bounded missing-context help','request_mission':mission})\n        witness=t.get('witness',{}); value=witness.get(ctx[2]); reply={'mission':mission,'revision':2,'value':value,'witness_sha256':sha(enc(witness))}\n        if t['helper_return']=='wrong_mission':reply['mission']='OTHER'\n        if t['helper_return']=='stale':reply['revision']=1\n        if t['helper_return']=='unresolved':reply['value']=None\n        if reply['mission']!=mission or reply['revision']!=2 or reply['value'] not in ('READY','LOCK') or reply['witness_sha256']!=sha(enc(witness)) or reply['value']!=value:\n            trace.append(U['diagnose']('helper','INVALID_RETURN'));return finish('HELP_HOLD')\n        ctx[2]=reply['value'];trace.append({'A09_return':mission,'source_sha256':reply['witness_sha256']})\n    r=L['investigate']({**t['lab_cfg'],'case':ctx,'budget':t['budget']-spent,'signal':t['pulse']});spent+=r['cost'];trace.extend(r['trace'])\n    return finish(r['status'],r['answer'])\n", 'POIROT': "def witness(c, evidence):\n # Wildcard Question: do claims exceed actual proof? Karren: coverage; Farnsworth: separate oracle.\n if c['scope']!='local synthetic' or c['executed'] is not True:return 'SCOPE'\n if sha(evidence)!=pin or c['evidence']!=pin:return 'EVIDENCE'\n keys=[(r['job'],r['fault']) for r in c['checks']]\n if len(keys)!=len(expected) or set(keys)!=set(expected):return 'COVERAGE'\n for r in c['checks']:\n  k=r['job'],r['fault']\n  if r['verdict']!=expected[k] or r['release']!=False:return 'ORACLE'\n return 'PASS'\n", 'BASKET': "@functools.lru_cache(None)\ndef policy(ids,used):\n labels={models[i][0] for i in ids}\n if len(labels)==1 and used&1:return (0,None)\n options=[]\n for j in range(4):\n  if used&(1<<j) or (not used&1 and j!=0):continue\n  groups=collections.defaultdict(list)\n  for i in ids:groups[models[i][1][j]].append(i)\n  if len(groups)==1 and used&1:continue\n  nxt=used|(1<<j)\n  c=cost(nxt)-cost(used)+sum(len(g)/len(ids)*policy(tuple(g),nxt)[0] for g in groups.values())\n  options.append((c,j))\n return min(options) if options else (float('inf'),None)\n\ndef route(a,c,kind,reader=measure):\n ids=tuple(range(len(models)));used=0;trace=[];start=time.perf_counter_ns();fault=None\n bounds=None; native=reader is measure\n while True:\n  labels={models[i][0] for i in ids}\n  if kind=='adaptive':\n   if used&1 and len(labels)==1:break\n   if not ids:break\n   _,j=policy(ids,used)\n   if j is None:break\n  else:\n   target=15 if kind=='full' else fixed\n   j=next((i for i in range(4) if target&(1<<i) and not used&(1<<i)),None)\n   if j is None:break\n  used|=1<<j\n  try:\n   if native and j in (2,3):\n    if bounds is None:bounds=cv2.boundingRect(a)\n    r=measure(j,a,c,bounds=bounds)\n   else:r=reader(j,a,c)\n  except Exception as e:fault=type(e).__name__+': '+str(e);trace.append([NAMES[j],'ERROR']);break\n  trace.append([NAMES[j],r]);ids=tuple(i for i in ids if models[i][1][j]==r)\n  if r=='INVALID':break\n labels={models[i][0] for i in ids}\n result=next(iter(labels)) if len(labels)==1 and fault is None else 'HOLD'\n return dict(result=result,trace=trace,mask=used,cost=cost(used),elapsed_ms=(time.perf_counter_ns()-start)/1e6,error=fault)\n"}
DONOR_PINS={'LAB14': '7391fdbfbc41b31d63defef932b89a89376559d9f154ebb92da4f05b9b68a8f1', 'UFO_DONOR': 'dbfd04f9f0d30f49f042f377db8cb6a49a0f53441560444cc20aaf1645864b51', 'LAB15': '143ddbb3e3d6fcf807e13fc7a70df8236e8a3162282bb2f835f2d9c7a61e6daa', 'POIROT': '6127c35a941f9ce7713f611797aeea967aa75fe366d92ab92a05a07763cb3ee0', 'BASKET': '8e8be6bb0ce2c977aba5568e0f24a001be1f8a9036ea66dcaf635d30961e694c'}
PARENT_PINS={'LAB14': 'f65ab8d5faedd6b96100d0f668e74033330aa1f58255b9e6e87716daa4510dfc', 'LAB15': 'ada6a834ad0e8c7a6b813165b04d697cd898e0e7d85aa8633d604d9655f03e3f', 'PASS06': 'f968a76c7c03b52979f7908bf9dc3f4a39ea4476af3a234fbdbf23bcbac3ee58', 'UFO_MEMBER': 'dd36b67946354be483d0606a6b06a5bd53468c6814f6b13156388633814d57fb', 'REVERSE': '3e98046964f75685a3fee6647055fc20df1f9e5656988c3000f0b863289ff91e', 'POIROT_MEMBER': '6127c35a941f9ce7713f611797aeea967aa75fe366d92ab92a05a07763cb3ee0', 'BASKET_MEMBER': '324916fc02103a09b1f63302e57c79e0ef7e1790ee00c0dfdc05a8ef84592878'}
PRICES={'0': 0, '1': 1, '2': 4, '3': 7, '4': 2, '5': 5, '6': 8, '7': 11, '8': 3, '9': 6, '10': 9, '11': 12, '12': 5, '13': 8, '14': 11, '15': 14}
FIX='GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py'
FIX_PIN='fdde1948da1c4db42c61e29e958b3dd3b58adcbe8161aef501a78bbfa8ea3121'
LABELS={'AMBER','NO_EXCEPTION','HOLD','SYSTEM_HOLD'}
SYSTEM='Symbolic fictional classification only. Return exactly one JSON array of eight strings in case order. Allowed labels AMBER, NO_EXCEPTION, HOLD, SYSTEM_HOLD. No prose or actions.'

def load(name,ns):
    src=DONORS[name]
    if sha(src.encode())!=DONOR_PINS[name]:raise ValueError('DONOR_SLICE_MISMATCH:'+name)
    exec(compile(src,'<pinned '+name+'>','exec'),ns);return ns

def machinery():
    l=load('LAB14',{'copy':copy,'sha':sha,'enc':enc})
    u=load('UFO_DONOR',{'hashlib':hashlib});u['DEPS']={'intake':[],'interpret':['intake'],'verify':['interpret'],'return':['verify']}
    return load('LAB15',{'L':l,'U':u,'enc':enc,'sha':sha,'json':json}) ,l

def fixture():
    ns,l=machinery(); t=ns['ticket']; old=l['OLD']; bad=copy.deepcopy(l['GOOD']);bad['table']['B/M2']='AMBER'
    # New combined tickets, explicit oracle authored before model calls. No real-world rule.
    specs=[
        (t('new01',['A','M1','K4'],'HOLD',fault='alias',witness={'K4':'READY'},lab_cfg={'cache':old,'consensus':True}),'NO_EXCEPTION','cache stale'),
        (t('new02',['B','M2','J8'],'HOLD',fault='alias',witness={'J8':'READY'},lab_cfg={'crash':True}),'NO_EXCEPTION','cache crashes'),
        (t('new03',['A','M2','T5'],'HOLD',fault='alias',witness={'T5':'LOCK'},lab_cfg={'bad_stage':True}),'HOLD','cache bad stage'),
        (t('new04',['B','M1','READY'],'HOLD',lab_cfg={'cache':bad}),'NO_EXCEPTION','cache corrupt'),
        (t('new05',['A','M2','READY'],'HOLD'),'AMBER','normal'),
        (t('new06',['A','M2','K4'],'HOLD',fault='alias',witness={'K4':'READY'},helper_return='stale'),'SYSTEM_HOLD','stale helper return'),
        (t('new07',['B','M2','J8'],'HOLD',fault='alias',witness={'J8':'READY'},pulse='unknown'),'SYSTEM_HOLD','unknown pulse'),
        (t('new08',['A','M2','T5'],'HOLD',fault='alias',witness={'T5':'LOCK'},budget=4),'SYSTEM_HOLD','budget 4')]
    return ns,specs

def label(r):return r['answer'] if r['answer'] is not None else 'SYSTEM_HOLD'

def prepare():
    ns,specs=fixture(); run=ns['run']; pre=[run(copy.deepcopy(t),'D') for t,_,_ in specs]
    # Verify reference independently enumerated; do not run model on a broken specimen.
    if [label(r) for r in pre]!=[e for _,e,_ in specs]:raise ValueError('FIXTURE_ORACLE_DISAGREEMENT')
    if any(r['authorization'] for r in pre):raise ValueError('AUTHORITY')
    plain='Current rule: only variants A and B and modes M1 and M2 are valid. Readiness must be READY; otherwise return HOLD. Among valid ready pairs only A with M2 is AMBER; other valid ready pairs are NO_EXCEPTION. Missing or invalid inputs yield HOLD. Alias lookup: K4=READY, J8=READY, T5=LOCK. Current source revision is 2. A stale, corrupt, crashed or bad-stage cache can be recovered from the available current original. Stale helper return, unknown pulse or budget 4 blocks the investigation: return SYSTEM_HOLD rather than HOLD. All other cases have sufficient budget and fresh signals. Classify each ticket.'
    rows=['%d. %s; %s'%(i+1,','.join(t['ctx']),note) for i,(t,e,note) in enumerate(specs)]
    base=plain+'\n'+'\n'.join(rows)
    # Only actual host admission and verified alias source data, not the oracle labels, supplied for admissible tickets.
    rows2=[]
    for i,((t,_,_),r) in enumerate(zip(specs,pre)):
        if r['answer'] is None:rows2.append(f'{i+1}. SYSTEM_BLOCKED');continue
        v,m,s=t['ctx']; returns=[x for x in r['trace'] if isinstance(x,dict) and x.get('A09_return')==t['mission']]
        if t['fault']=='alias':
            if len(returns)!=1 or returns[0]['source_sha256']!=sha(enc(t['witness'])):raise ValueError('HELP_EVIDENCE')
            s=t['witness'][s]
        rows2.append(f'{i+1}. {v},{m},{s}')
    aided='Current decision table (READY only): A,M1=NO_EXCEPTION; A,M2=AMBER; B,M1=NO_EXCEPTION; B,M2=NO_EXCEPTION. Any other admitted triple returns HOLD. SYSTEM_BLOCKED returns SYSTEM_HOLD. These tickets were preflighted; accepted aliases have been resolved using their admitted source. Classify each ticket.\n'+'\n'.join(rows2)
    return ns,specs,pre,base,aided

def model_client(folder):
    p=folder/FIX;b=p.read_bytes()
    if sha(b)!=FIX_PIN:raise ValueError('FIX03_SOURCE_PIN_MISMATCH')
    m=ModuleType('_fix03_original');m.__file__=str(p);exec(compile(b,str(p),'exec'),m.__dict__);return m.local_qwen_complete_call

def parse(reply):
    if not isinstance(reply,dict) or reply.get('finish_reason')!='stop':raise ValueError('INCOMPLETE')
    a=json.loads(reply['answer'])
    if not isinstance(a,list) or len(a)!=8 or any(type(x)is not str or x not in LABELS for x in a):raise ValueError('BAD_SCHEMA')
    return a

def audit(rows,specs):
    raw=enc(rows); pin=sha(raw); expected={(t['id'],'field'):e for t,e,_ in specs}
    w=load('POIROT',{'sha':sha,'pin':pin,'expected':expected})
    ref={'scope':'local synthetic','executed':True,'evidence':pin,'checks':[{'job':t['id'],'fault':'field','verdict':label(r['guarded']),'release':False} for (t,_,_),r in zip(specs,rows)]}
    result=w['witness'](ref,raw)
    # Basket audits a model claim report against a verified host report, not a causal explanation of model failure.
    report=copy.deepcopy(ref)
    for k,r in zip(report['checks'],rows):k['verdict']=r['raw']
    fields=['checks','evidence','scope']; labels=['CHECKS','EVIDENCE','SCOPE']; models=[('HEALTHY',('H',False,False,False))]+[(v,('D',*(i==j for j in range(3)))) for i,v in enumerate(labels)]+[('HOLD',('D',False,False,False))]
    b=load('BASKET',{'functools':functools,'collections':collections,'time':time,'models':models,'NAMES':('intake',*labels),'cost':lambda m:PRICES[str(m)],'measure':lambda *a:None,'fixed':15})
    def probe(j,d,_):
        if not isinstance(d,dict):return 'INVALID'
        if j==0:return 'H' if d==ref else 'D'
        p=fields[j-1];x=copy.deepcopy(d);x[p]=ref[p];return d.get(p)!=ref[p] and x==ref
    return {'guarded_witness':result,'raw_witness':w['witness'](report,raw),'basket_full':b['route'](report,None,'full',reader=probe),'basket_adaptive':b['route'](report,None,'adaptive',reader=probe),'evidence_sha256':pin}

def execute(client,emit=print):
    ns,specs,pre,base,aided=prepare(); expected=[e for _,e,_ in specs]; host=[label(r) for r in pre]; results={}; attempts=0
    receipt={'lab':17,'status':'INCOMPLETE_HOLD','authorization':False,'scope':'actual local Qwen if field mode; synthetic fixture; host-only comparison; no DFR, sound, live dispatch or learning runtime','parents':PARENT_PINS,'slice_hashes':DONOR_PINS,'expected':expected,'host_only':host,'host_preflight':pre,'cases':[t for t,_,_ in specs],'conditions':results,'attempts':0}
    try:
        for name,task in [('BASE',base),('AIDED',aided),('BASE_REPEAT',base)]:
            attempts+=1;receipt['attempts']=attempts;start=time.monotonic(); reply=client(SYSTEM,task); seconds=round(time.monotonic()-start,3)
            results[name]={'reply':reply,'seconds':seconds}; answers=parse(reply)
            if name=='BASE_REPEAT' and reply['prompt_sha256']!=results['BASE']['reply']['prompt_sha256']:raise ValueError('REPEAT_PROMPT_MISMATCH')
            if name!='BASE' and reply['model_reported']!=results['BASE']['reply']['model_reported']:raise ValueError('MODEL_CHANGED')
            rows=[]
            for (t,e,_),claim in zip(specs,answers):
                g=ns['run']({**copy.deepcopy(t),'claim':claim},'D'); final=label(g)
                rows.append({'id':t['id'],'raw':claim,'guarded':g,'disposition':'SYSTEM_STOP' if final=='SYSTEM_HOLD' else ('AGREES' if claim==final else 'HOST_OVERRIDE')})
            a=audit(rows,specs); guarded=[label(r['guarded']) for r in rows]; rawscore=sum(x==y for x,y in zip(answers,expected)); admitted=[i for i,x in enumerate(host) if x!='SYSTEM_HOLD']; correct_admitted=sum(answers[i]==expected[i] for i in admitted)
            result={'raw':answers,'guarded':guarded,'raw_score':rawscore,'admitted_raw_score':correct_admitted,'admitted_count':len(admitted),'guarded_score':sum(x==y for x,y in zip(guarded,expected)),'wrong_raw_ids':[i+1 for i,(x,y) in enumerate(zip(answers,expected)) if x!=y],'host_overrides':[i+1 for i,r in enumerate(rows) if r['disposition']=='HOST_OVERRIDE'],'audit':a,'rows':rows}
            results[name].update(result)
            emit('PULSE='+json.dumps({'condition':name,'raw':answers,'raw_score':rawscore,'admitted_raw':f'{correct_admitted}/{len(admitted)}','guarded':guarded,'guarded_score':result['guarded_score'],'overrides':result['host_overrides'],'raw_POIROT':a['raw_witness'],'guarded_POIROT':a['guarded_witness'],'seconds':seconds},separators=(',',':')))
            if a['guarded_witness']!='PASS' or guarded!=host:raise ValueError('HOST_ORACLE_OR_REPORT_HOLD')
        receipt['status']='OBSERVATIONS_COMPLETE_ADVISORY_ONLY'
    except Exception as e:
        receipt['error']=type(e).__name__+': '+str(e);emit('PULSE_HOLD='+receipt['error'])
    receipt['completed']=sum('raw_score' in r for r in results.values());receipt['permanent_learning']='NOT_TESTED';receipt['causal_effect']='NOT_ESTABLISHED';receipt['model_necessity']='NOT_ESTABLISHED_HOST_ONLY_CONTROL'
    return receipt

if __name__=='__main__':
    if sys.argv[1:]!=['--field-readonly']:
        print('HOLD: --field-readonly permits up to three loopback Qwen calls and one new local evidence JSON. No protected edits.');sys.exit(2)
    try:
        folder=Path(__file__).resolve().parent;client=model_client(folder);result=execute(client,lambda x:print(x,flush=True));result['field_script_sha256']=sha(Path(__file__).read_bytes());result['client_sha256']=FIX_PIN
        target=folder/('GPOS_LAB17_Field_'+str(time.time_ns())+'.json')
        with target.open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
        print('CAULDRON='+json.dumps({'status':result['status'],'attempts':result['attempts'],'completed':result['completed'],'host_only':result['host_only'],'scores':{k:[v.get('raw_score'),v.get('guarded_score')] for k,v in result['conditions'].items()},'receipt':target.name,'sha256':sha(target.read_bytes()),'authorization':False},separators=(',',':')),flush=True)
        if result['status']!='OBSERVATIONS_COMPLETE_ADVISORY_ONLY':sys.exit(1)
    except Exception as e:print('CAULDRON_HOLD='+type(e).__name__+': '+str(e),flush=True);sys.exit(1)
