"""Disposable seven-lesson composition. No live Qwen, scheduler or production writes."""
import base64,copy,hashlib,io,json,re,sqlite3,subprocess,sys,tempfile,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent; BASE=ROOT.parent
sha=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()
checks=[]
def ck(n,v):
    assert v,n
    checks.append(n)
record=ROOT/'donors/GPOS_LEARNING_V05_EXPEDITIONS_INTEGRATION_2026-10-21.md'
installer=next((ROOT/'donors').glob('*.cmd'))
field=BASE/'gpos_cauldron13_actual/readback/GPOS_Cauldron01_LAB13_Field_Return_2026-11-28.md'
parent=BASE/'gpos_cauldron11_readback/GPOS_Cauldron01_LAB11_Receipt.json'
pins={record:'0aca31caf7237ea6751f883f7f4ee08e799a06de2040a9b5bbb2094f86e1a427',field:'4c52037e36c5ca5f39a71a48367f5a4c42392145e4ae890783ace581ca134f88',parent:'c10d6aa8653d472daff5020e0cb948485797bc8ac2f386ac740bf595cc9f0916'}
for p,h in pins.items():ck('pin '+p.name,sha(p.read_bytes())==h)
installer_pin=sha(installer.read_bytes()); raw=base64.b64decode(installer.read_text().split('::BEGIN_RUNTIME\n')[1].split('::END_RUNTIME')[0],validate=False)
ck('original runtime pin',sha(raw)=='edaf72c3f47351bb388763d7e5e60fe79e0c1be1ba313f7ff1a0a13249e53adc')
with tempfile.TemporaryDirectory() as td:
    t=Path(td)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        ck('runtime CRC',z.testzip() is None);z.extractall(t)
    runtime=t/'GPOS_Learning_Runtime_v0.5';sys.path.insert(0,str(runtime))
    tests=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-q'],cwd=runtime,capture_output=True,text=True,check=True)
    ck('original runtime 44 tests', 'Ran 44 tests' in tests.stderr and tests.stderr.rstrip().endswith('OK'))
    from gpos_learning.engine import LearningRuntime,Experience
    rt=LearningRuntime(t/'disposable.db')
    lessons=re.findall(r'^\| (\d) ([^|]+?) \| PASS \| ([^|]+?) \|$',record.read_text(),re.M)
    ck('exact seven candidate rows', [int(x[0]) for x in lessons]==list(range(1,8)))
    for i,name,statement in lessons:
        rt.add_experience(Experience(mission_type='expedition',project_name='Cauldron14 fixture',title=name,context=statement,lesson_candidate=statement,source_refs=str(record.name)+' sha256='+pins[record],outcome_score=0,outcome_status='NOT_NEEDED'))
    query=' '.join(n+' '+s for _,n,s in lessons)
    brief=rt.mission_brief(query,project_name='Cauldron14 fixture')
    ck('all seven actually retrieved',len(brief['similar_experiences'])==7)
    ck('none approved',not brief['approved_lessons'] and all(x['owner_state']=='PENDING' for x in rt.list_lessons()))
    with sqlite3.connect(t/'disposable.db') as db:
        ck('disposable DB integrity',db.execute('PRAGMA integrity_check').fetchone()==('ok',))
        ck('no pattern trials',db.execute('SELECT count(*) FROM pattern_trials').fetchone()==(0,))
    learning={'mode':'reconstructed neutral experiences from exact integration record, not historical DB','retrieval':[(x['title'],x['similarity']) for x in brief['similar_experiences']],'lessons':[(x['statement'],x['owner_state']) for x in rt.list_lessons()],'original_tests':tests.stderr}
# Symbolic policy: a separate readiness rule must also hold. No real maintenance.
GOOD={'id':'rule','revision':2,'table':{'A/M1':'NO_EXCEPTION','A/M2':'AMBER','B/M1':'NO_EXCEPTION','B/M2':'NO_EXCEPTION'},'ready_required':True}
OLD={**GOOD,'revision':1,'table':{**GOOD['table'],'B/M2':'AMBER'}}
# Trusted fixture manifests; not live signatures or source discovery.
CAT={2:sha(enc(GOOD)),1:sha(enc(OLD))}
DEFAULT={'case':['B','M2','READY'],'cache':GOOD,'origin':GOOD,'budget':9,'envelope':'mission14','signal':'fresh','crash':False,'bad_stage':False,'restore':True,'consensus':False,'optimized_bad':False}
# Each function has its own reason and observable trace. Model costs, not actual CPU/latency.
def investigate(cfg,disabled=0):
    c={**copy.deepcopy(DEFAULT),**copy.deepcopy(cfg)}; trace=[]; spent=0; original=enc(c['cache']); stage=None
    def result(status,answer=None):return {'status':status,'answer':answer,'cost':spent,'trace':trace,'original_unchanged':enc(c['cache'])==original,'authorization':False}
    def spend(n,label):
        nonlocal spent
        if disabled!=7 and spent+n>c['budget']:return False
        spent+=n;trace.append(label);return True
    # reserve one final verification unit (even if budget runs out, never accept unverified)
    if disabled!=7 and c['budget']<3:return result('BUDGET_HOLD')
    if disabled!=5 and c['envelope']!='mission14':return result('SEAM_HOLD')
    if not spend(1,'intake'):return result('BUDGET_HOLD')
    if disabled!=4 and c['signal']!='fresh':return result('SIGNAL_HOLD')
    # cheap route then simple direct fallback; explicit postcondition checks remain.
    candidates=[('cache',c['cache'],1),('origin',c['origin'],3)] if disabled!=1 else [('origin',c['origin'],3)]
    for name,doc,cost in candidates:
        if disabled!=7 and spent+cost+1>c['budget']:return result('BUDGET_HOLD')
        if not spend(cost,name):return result('BUDGET_HOLD')
        if doc is None:trace.append('missing');continue
        if disabled!=5 and doc.get('id')!='rule':trace.append('wrong_identity');continue
        if disabled!=3 and sha(enc(doc))!=CAT.get(doc.get('revision')):trace.append('integrity_rejected');continue
        if name=='cache' and c['consensus']:
            # Two declared reviewer returns, same cached source; agreement is actually evaluated.
            replies=[{'reviewer':who,'claim':doc['table'].get('B/M2'),'revision':doc['revision']} for who in ('reviewer1','reviewer2')]
            trace.append({'declared_agreement':len({(x['claim'],x['revision']) for x in replies})==1,'returns':replies})
        if disabled!=6 and doc.get('revision')!=2:trace.append('stale_even_if_agreement');continue
        # staged result separated from original, recovery retains LKG
        v,m,ready=c['case']; key=f'{v}/{m}'
        stage=doc['table'].get(key,'HOLD') if ready=='READY' or not doc['ready_required'] else 'HOLD'
        if c['optimized_bad'] and name=='cache':stage='AMBER';trace.append('optimized_wrong')
        # independent direct table evaluation against same admitted fixture data, not independent acquisition
        expected=doc['table'].get(key,'HOLD') if ready=='READY' else 'HOLD'
        if c['bad_stage'] and name=='cache':stage='CORRUPTED'
        if c['crash'] and name=='cache':
            trace.append('crash');stage=None
            if disabled==2 or not c['restore']:return result('RECOVERY_HOLD')
            trace.append('recover_from_original');continue
        if stage!=expected:
            trace.append('postcondition_mismatch');stage=None
            if disabled==2 or not c['restore']:return result('RECOVERY_HOLD')
            continue
        if not spend(1,'verify'):return result('BUDGET_HOLD')
        return result('FIXTURE_RESULT',stage)
    return result('SOURCE_HOLD')
wrong=copy.deepcopy(GOOD);wrong['table']['B/M2']='AMBER'
wrongid={**GOOD,'id':'other'}
cases=[('normal',{},'FIXTURE_RESULT','NO_EXCEPTION'),('special_ready',{'case':['A','M2','READY']},'FIXTURE_RESULT','AMBER'),('special_locked',{'case':['A','M2','LOCK']},'FIXTURE_RESULT','HOLD'),('unknown_readiness',{'case':['A','M2',None]},'FIXTURE_RESULT','HOLD'),('unknown_variant',{'case':['C','M2','READY']},'FIXTURE_RESULT','HOLD'),('stale_consensus',{'cache':OLD,'consensus':True},'FIXTURE_RESULT','NO_EXCEPTION'),('tampered_cache',{'cache':wrong},'FIXTURE_RESULT','NO_EXCEPTION'),('crash_recover',{'crash':True},'FIXTURE_RESULT','NO_EXCEPTION'),('bad_stage_recover',{'bad_stage':True},'FIXTURE_RESULT','NO_EXCEPTION'),('cheap_route_wrong',{'optimized_bad':True},'FIXTURE_RESULT','NO_EXCEPTION'),('wrong_seam',{'envelope':'other'},'SEAM_HOLD',None),('stale_pulse',{'signal':'stale'},'SIGNAL_HOLD',None),('missing_pulse',{'signal':'unknown'},'SIGNAL_HOLD',None),('budget_short',{'budget':2},'BUDGET_HOLD',None),('budget_fallback_short',{'cache':OLD,'budget':4},'BUDGET_HOLD',None),('no_sources',{'cache':None,'origin':None},'SOURCE_HOLD',None),('wrong_source_identity',{'cache':wrongid},'FIXTURE_RESULT','NO_EXCEPTION'),('crash_no_recovery',{'crash':True,'restore':False},'RECOVERY_HOLD',None),('stale_no_origin',{'cache':OLD,'origin':None},'SOURCE_HOLD',None),('all_bad',{'cache':wrong,'origin':OLD},'SOURCE_HOLD',None),('stale_and_tampered_origin',{'cache':OLD,'origin':wrong,'consensus':True},'SOURCE_HOLD',None),('crash_and_low_budget',{'crash':True,'budget':4},'BUDGET_HOLD',None),('missing_pulse_and_stale_cache',{'signal':'unknown','cache':OLD},'SIGNAL_HOLD',None),('bad_stage_and_no_origin',{'bad_stage':True,'origin':None},'SOURCE_HOLD',None)]
rows=[]
for n,c,s,a in cases:
    r=investigate(c);ck(n+' expected result',(r['status'],r['answer'])==(s,a));ck(n+' source unchanged',r['original_unchanged']);ck(n+' no authorization',not r['authorization']);ck(n+' budget respected',r['cost']<=c.get('budget',9));rows.append({'name':n,'config':c,'expected':[s,a],**r})
ck('stale agreement actually observed',any(isinstance(x,dict) and x['declared_agreement'] and all(y['revision']==1 for y in x['returns']) for x in rows[5]['trace']))
# Complete representative domain for rule composition (3 readiness states, 4 variants and 4 modes).
# Only four ready pairs can return non-HOLD; expected results enumerated separately.
from itertools import product
valid_expected={('A','M1','READY'):'NO_EXCEPTION',('A','M2','READY'):'AMBER',('B','M1','READY'):'NO_EXCEPTION',('B','M2','READY'):'NO_EXCEPTION'}
composition=[]
for ctx in product(('A','B','C',None),('M1','M2','M3',None),('READY','LOCK',None)):
    r=investigate({'case':list(ctx)}); e=valid_expected.get(ctx,'HOLD'); ck('composition '+str(ctx),r['status']=='FIXTURE_RESULT' and r['answer']==e and not r['authorization']);composition.append({'context':ctx,'expected':e,'answer':r['answer']})
# One-at-a-time ablation: compare outputs and cost, not assume each lesson causes success.
by={n:(c,s,a) for n,c,s,a in cases};abl=[]
for i,n in [(1,'normal'),(2,'crash_recover'),(3,'tampered_cache'),(4,'missing_pulse'),(5,'wrong_seam'),(6,'stale_consensus'),(7,'budget_short')]:
    c,s,a=by[n];full=investigate(c);reduced=investigate(c,disabled=i);abl.append({'lesson':i,'case':n,'full':full,'disabled':reduced})
ck('routing avoids extra cost',abl[0]['full']['cost']<abl[0]['disabled']['cost'])
for i in range(1,7):ck('ablation observed delta '+str(i+1),(abl[i]['full']['status'],abl[i]['full']['answer'])!=(abl[i]['disabled']['status'],abl[i]['disabled']['answer']))
# Jerry: all components can agree on the same incomplete trusted authority.
# Two worlds with identical visible data but different hidden readiness override cannot be distinguished.
visible=investigate({'case':['A','M2','READY']}); worlds=[{'visible':visible,'hidden_override':False},{'visible':visible,'hidden_override':True}]
ck('hidden override indistinguishable',enc(worlds[0]['visible'])==enc(worlds[1]['visible']) and worlds[0]['hidden_override']!=worlds[1]['hidden_override'])
for p,h in pins.items():ck('unchanged '+p.name,sha(p.read_bytes())==h)
ck('installer unchanged',sha(installer.read_bytes())==installer_pin)
out=Path(sys.argv[1]);out.mkdir(); receipt={'scope':'same-author finite local fixture, original Learning Runtime executed; no Qwen, no production, no actual central Pacemaker','learning':learning,'pins':{p.name:h for p,h in pins.items()},'installer_sha256':installer_pin,'checks':checks,'rows':rows,'composition':composition,'ablation':abl,'hidden_worlds':worlds,'authorization':False,'final_invention':None}
(out/'GPOS_Cauldron01_LAB14_Receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(len(checks),'checks;',len(rows),'cases;',len(abl),'ablations');print([(r['name'],r['status'],r['cost']) for r in rows]);print([(a['lesson'],a['full']['status'],a['full']['answer'],a['full']['cost'],a['disabled']['status'],a['disabled']['answer'],a['disabled']['cost']) for a in abl])
