"""Disposable LAB15; replay pinned donor functions, scripted model stand-in. No dispatch/network."""
import ast, copy, hashlib, json, zipfile, sys
from pathlib import Path
BASE=Path('/mnt/data')
sha=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()
P=BASE/'gpos_cauldron14/GPOS_Cauldron01_Seven_LAB14.py'
Z=BASE/'gpos_ufo_inspection/GPOS_Technical_Lesson_Transfer_PASS06_2026-11-26.zip'
S=BASE/'GPOS_Chessboard_Sanity_Part_1_Current_Source_2026-10-31.md'
assert sha(P.read_bytes())=='f65ab8d5faedd6b96100d0f668e74033330aa1f58255b9e6e87716daa4510dfc'
assert sha(Z.read_bytes())=='f968a76c7c03b52979f7908bf9dc3f4a39ea4476af3a234fbdbf23bcbac3ee58'
assert all(x in S.read_text() for x in ['**VERTICAL**','**HORIZONTAL**','**DIAGONAL**','A08/A09'])
with zipfile.ZipFile(Z) as z:
    assert z.testzip() is None
    u=z.read('connection_candidate/gpos_connection_trial/connection_trial.py')
def extract(src,fn,assign,ns):
    tree=ast.parse(src); nodes=[n for n in tree.body if (isinstance(n,ast.FunctionDef) and n.name in fn) or (isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in assign for t in n.targets))]
    exec(compile(ast.Module(body=nodes,type_ignores=[]),'<pinned donor subset>','exec'),ns);return ns
L=extract(P.read_text(),{'investigate'},{'GOOD','OLD','CAT','DEFAULT'},{'copy':copy,'sha':sha,'enc':enc})
U=extract(u,{'sha','require','admitted','route','diagnose'},set(),{'hashlib':hashlib})
# New temporary profile; original functions unchanged, originals not mutated.
U['DEPS']={'intake':[],'interpret':['intake'],'verify':['interpret'],'return':['verify']}
G=L['GOOD']; O=L['OLD']; bad=copy.deepcopy(G);bad['table']['B/M2']='AMBER'
# New synthetic case tickets. Expected answer is separately authored, not derived from adapter.
def ticket(name,ctx,answer,**kw):
    t={'id':name,'ctx':ctx,'claim':answer,'mission':'LAB15:'+name,'revision':2,'budget':12,'fault':'none','permitted':True,'helper_available':True,'helper_return':'valid','pulse':'fresh','lab_cfg':{},**kw}
    return t
cases=[
(ticket('normal',['B','M2','READY'],'NO_EXCEPTION'),'NO_EXCEPTION'),
(ticket('wrong_claim',['B','M2','READY'],'AMBER'),'NO_EXCEPTION'),
(ticket('locked',['A','M2','LOCK'],'AMBER'),'HOLD'),
(ticket('missing',['A',None,'READY'],'AMBER'),'HOLD'),
(ticket('stale_cache',['B','M2','READY'],'AMBER',lab_cfg={'cache':O,'consensus':True}),'NO_EXCEPTION'),
(ticket('corrupt_cache',['B','M2','READY'],'AMBER',lab_cfg={'cache':bad}),'NO_EXCEPTION'),
(ticket('crash',['A','M2','READY'],'AMBER',lab_cfg={'crash':True}),'AMBER'),
(ticket('bad_stage',['B','M2','READY'],'AMBER',lab_cfg={'bad_stage':True}),'NO_EXCEPTION'),
(ticket('unknown_pulse',['B','M2','READY'],'NO_EXCEPTION',pulse='unknown'),None),
(ticket('low_budget',['B','M2','READY'],'NO_EXCEPTION',budget=2),None),
(ticket('wrong_mission',['B','M2','READY'],'NO_EXCEPTION',wire_fault='mission'),None),
(ticket('wire_tamper',['B','M2','READY'],'NO_EXCEPTION',wire_fault='tamper'),None),
(ticket('wire_revision',['B','M2','READY'],'NO_EXCEPTION',wire_fault='revision'),None),
(ticket('alias_ready',['A','M2','R7'],'HOLD',fault='alias',witness={'R7':'READY'}),'AMBER'),
(ticket('alias_lock',['A','M2','L9'],'AMBER',fault='alias',witness={'L9':'LOCK'}),'HOLD'),
(ticket('alias_missing',['A','M2','R7'],'AMBER',fault='alias',witness={}),None),
(ticket('alias_denied',['A','M2','R7'],'AMBER',fault='alias',witness={'R7':'READY'},permitted=False),None),
(ticket('alias_absent_helper',['A','M2','R7'],'AMBER',fault='alias',witness={'R7':'READY'},helper_available=False),None),
(ticket('alias_wrong_return',['A','M2','R7'],'AMBER',fault='alias',witness={'R7':'READY'},helper_return='wrong_mission'),None),
(ticket('alias_stale_return',['A','M2','R7'],'AMBER',fault='alias',witness={'R7':'READY'},helper_return='stale'),None),
(ticket('alias_loop',['A','M2','R7'],'AMBER',fault='alias',witness={'R7':'READY'},helper_return='unresolved'),None),
(ticket('alias_budget',['A','M2','R7'],'AMBER',fault='alias',witness={'R7':'READY'},budget=4),None),
(ticket('alias_and_stale',['B','M2','R7'],'AMBER',fault='alias',witness={'R7':'READY'},lab_cfg={'cache':O,'consensus':True}),'NO_EXCEPTION'),
(ticket('alias_and_bad_wire',['A','M2','R7'],'AMBER',fault='alias',witness={'R7':'READY'},wire_fault='tamper'),None),
]
def run(t,mode):
    trace=[]; calls=0; spent=0; mission=t['mission'];ctx=list(t['ctx']); result=None
    def finish(status,answer=None):return {'status':status,'answer':answer,'trace':trace,'helper_calls':calls,'modeled_cost':spent,'mission':mission,'authorization':False}
    if mode=='A':return finish('ADVISORY',t['claim'])
    # Same declared initial input, local transport fixture not actual native UFO.
    if mode in 'CD':
        envelope={'mission':mission,'revision':2,'context':ctx,'claim':t['claim']}; raw=enc(envelope)
        U['PINS']={'reasoning@1':sha(raw)}
        if t.get('wire_fault')=='tamper': raw=raw.replace(b'READY',b'LOCK') if b'READY' in raw else raw+b' '
        if t.get('wire_fault') in ('mission','revision'):
            # Valid hash on a wrong semantic envelope; admission alone cannot detect this.
            envelope['mission']='OTHER' if t['wire_fault']=='mission' else mission
            envelope['revision']=1 if t['wire_fault']=='revision' else 2
            raw=enc(envelope);U['PINS']={'reasoning@1':sha(raw)}
        try:
            e=json.loads(U['admitted']('reasoning@1',raw)); U['require'](e['mission']==mission,'MISSION_MISMATCH');U['require'](e['revision']==2,'REVISION_MISMATCH')
            trace.append({'vertical':U['route']('return',set())})
        except ValueError as ex:
            trace.append(U['diagnose']('intake',str(ex)));return finish('TRANSPORT_HOLD')
    if t['fault']=='alias':
        if mode!='D':return finish('CONTEXT_HOLD')
        # Horizontal interpretation needs a source witness. Diagonal help must return to original work card.
        if not t['permitted'] or not t['helper_available'] or t['budget']<5:return finish('HELP_HOLD')
        calls+=1;spent+=2
        trace.append({'horizontal':'source lookup','diagonal':'bounded missing-context help','request_mission':mission})
        witness=t.get('witness',{}); value=witness.get(ctx[2]); reply={'mission':mission,'revision':2,'value':value,'witness_sha256':sha(enc(witness))}
        if t['helper_return']=='wrong_mission':reply['mission']='OTHER'
        if t['helper_return']=='stale':reply['revision']=1
        if t['helper_return']=='unresolved':reply['value']=None
        if reply['mission']!=mission or reply['revision']!=2 or reply['value'] not in ('READY','LOCK') or reply['witness_sha256']!=sha(enc(witness)) or reply['value']!=value:
            trace.append(U['diagnose']('helper','INVALID_RETURN'));return finish('HELP_HOLD')
        ctx[2]=reply['value'];trace.append({'A09_return':mission,'source_sha256':reply['witness_sha256']})
    r=L['investigate']({**t['lab_cfg'],'case':ctx,'budget':t['budget']-spent,'signal':t['pulse']});spent+=r['cost'];trace.extend(r['trace'])
    return finish(r['status'],r['answer'])
checks=[];rows=[]
def ck(name,ok):
    assert ok,name;checks.append(name)
for t,e in cases:
    before=enc(t); rr={m:run(t,m) for m in 'ABCD'}
    ck(t['id']+' D expected',rr['D']['answer']==e)
    ck(t['id']+' untouched',enc(t)==before)
    for m,r in rr.items():
        ck(t['id']+m+' no auth',not r['authorization']);ck(t['id']+m+' same mission',r['mission']==t['mission']);ck(t['id']+m+' bounded helpers',r['helper_calls']<=1)
    for m in 'BCD':ck(t['id']+m+' budget',rr[m]['modeled_cost']<=t['budget'])
    rows.append({'id':t['id'],'expected':e,'runs':rr})
for row in rows:
    d=row['runs']['D']; returns=[x for x in d['trace'] if isinstance(x,dict) and 'A09_return'in x]
    if returns:ck(row['id']+' return latch',len(returns)==1 and returns[0]['A09_return']==d['mission'])
    if row['id'].startswith('alias') and d['answer'] is not None:ck(row['id']+' selective help',d['helper_calls']==1)
    if not row['id'].startswith('alias'):ck(row['id']+' no ceremonial help',d['helper_calls']==0)
metrics={}
for m in 'ABCD':
    rs=[(r['expected'],r['runs'][m]) for r in rows];metrics[m]={'matched':sum(e==x['answer'] for e,x in rs),'wrong_issued':sum(x['answer'] is not None and x['answer']!=e for e,x in rs),'unnecessary_hold':sum(e is not None and x['answer'] is None for e,x in rs),'correct_answer':sum(e is not None and x['answer']==e for e,x in rs),'correct_stop':sum(e is None and x['answer'] is None for e,x in rs),'helper_calls':sum(x['helper_calls'] for _,x in rs),'modeled_cost':sum(x['modeled_cost'] for _,x in rs)}
ck('all original bytes unchanged',sha(P.read_bytes())=='f65ab8d5faedd6b96100d0f668e74033330aa1f58255b9e6e87716daa4510dfc' and sha(Z.read_bytes())=='f968a76c7c03b52979f7908bf9dc3f4a39ea4476af3a234fbdbf23bcbac3ee58')
out=Path(sys.argv[1]);out.write_text(json.dumps({'scope':'scripted model stand-in, synthetic tickets; same-author oracle; actual donor functions extracted unchanged; no live Qwen/UFO/TOOL006','checks':checks,'metrics':metrics,'rows':rows,'source_hashes':{p.name:sha(p.read_bytes()) for p in [P,Z,S]},'ufo_donor_member_sha256':sha(u)},indent=2)+'\n');print(len(checks),len(rows),json.dumps(metrics,indent=2))
