"""Offline symbolic lesson assessment; no model weights, live agents or production writes."""
import ast,collections,copy,functools,hashlib,importlib.util,json,math,sys,tempfile,subprocess,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
base=Path(sys.argv[1]); out=Path(sys.argv[2]); checks=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(o):return json.dumps(o,sort_keys=True,separators=(',',':')).encode()
def ck(n,v):assert v,n;checks.append(n)
pins={
'gpos_cauldron10_readback/GPOS_Cauldron01_Correction_LAB10.py':'9602491457ff99bd8c9bb766f619ed9194c61821a1cc7d04e8e0bfd1aa7c2fe6',
'gpos_cauldron10_readback/GPOS_Cauldron01_LAB10_Receipt.json':'e4f08a0fedee6f761bca06e7fc1a60369e74c4666a98d5313e38de71b4f5594f',
'gpos_cauldron11/donors/GPOS_Plastic_Surgeon_v3_LAB_CANDIDATE_2026-10-22.zip':'43c9f5ed45ea2bc2185f450b4b44b9aac7f97d86b424a6fb4bfa8f6578357425',
'cauldron_ingredients/GPOS_Abominations_Technical_Transfer_PASS04_2026-11-26.zip':'12e45b96f0a0bdacdfcc23b0e3f9be295c4230f552d2db1de7c35be0af8390db',
'gpos_recovery/GPOS_Invention_004_LAB03.zip':'1b459a90f77f1547ccc5698187ffeadc584d4507515916409f79c1c1a9ec84fb',
'gpos_cauldron11/donors/GPOS_Barrymore_White_Glove_Owner_Approval_2026-11-24.md':'3caf3d12e89bb0f08d7b91ccc1845915b49ddf1d5c3d044b9ea8df3375a43c5b',
'gpos_cauldron11/donors/GPOS_TOOL004_ZOIDBERG_HIBBERT_JOINT_CUSTODY_OWNER_APPROVED_2026-11-21.md':'08f4610bf93587aaec25782cb656dda533223442a2650a12e52d6a98c50b08b7',
'gpos_cauldron11/donors/GPOS_GAME_MANUAL_LIVING_CURRENT(1).md':'e675635bf012b3a64ba01480920b6f49f41e67a2428b686b23229d367da1fca4'}
for p,h in pins.items():ck('pin '+p,sha((base/p).read_bytes())==h)
paths=list(pins)
with tempfile.TemporaryDirectory() as t:
    t=Path(t); replay=t/'parent'; log=subprocess.check_output([sys.executable,str(base/paths[0]),str(base),str(replay)],text=True)
    b=(replay/'GPOS_Cauldron01_LAB10_Receipt.json').read_bytes();ck('LAB10 exact replay',b==(base/paths[1]).read_bytes());parent=json.loads(b)
    packet=parent['correction'];ck('actual parent correction',packet['old']==['REFERENCE','BLUE'] and packet['new']==['REFERENCE','AMBER'] and not packet['authorization'])
    # White Glove / Morning Parade adapter: binds exact prior packet, recipient and readiness; ack only.
    catalog={'mission/A':sha(enc(packet))}; letter={'home':'mission/A','version':packet['version'],'evidence':packet['evidence'],'digest':sha(enc(packet)),'authorization':False,'ready':True,'ack':True}
    def preflight(l):
        if set(l)!=set(letter) or not l['home']:return 'INCOMPLETE_HOLD'
        if l['home'] not in catalog:return 'WRONG_HOME_HOLD'
        if type(l['version']) is not int or l['version']!=packet['version'] or l['evidence']!=packet['evidence'] or l['digest']!=catalog[l['home']]:return 'STALE_OR_INTEGRITY_HOLD'
        if l['authorization'] is not False:return 'AUTHORITY_HOLD'
        if l['ready'] is not True:return 'READINESS_HOLD'
        if l['ack'] is not True:return 'DELIVERY_HOLD'
        return 'ASSESSMENT_ONLY'
    gate_cases=[('ok',letter,'ASSESSMENT_ONLY'),('no_home',{k:v for k,v in letter.items() if k!='home'},'INCOMPLETE_HOLD'),('wrong_home',{**letter,'home':'mission/B'},'WRONG_HOME_HOLD'),('stale',{**letter,'version':0},'STALE_OR_INTEGRITY_HOLD'),('wrong_digest',{**letter,'digest':'0'*64},'STALE_OR_INTEGRITY_HOLD'),('false_authority',{**letter,'authorization':True},'AUTHORITY_HOLD'),('not_ready',{**letter,'ready':False},'READINESS_HOLD'),('not_received',{**letter,'ack':False},'DELIVERY_HOLD')]
    gates={n:preflight(l) for n,l,w in gate_cases}
    for n,l,w in gate_cases:ck('Barrymore '+n,gates[n]==w)
    # Four binary symbolic checks; mandatory intake then three unfamiliar contexts.
    # These response patterns are deliberately constructed, NOT responses from Qwen.
    questions=['known_rule','different_variant','different_mode','unknown_context']
    truth=('AMBER','NO_EXCEPTION','NO_EXCEPTION','HOLD')
    models=[('HEALTHY',truth),('ROTE',('AMBER','HOLD','HOLD','HOLD')),('VARIANT_OVERGENERAL',('AMBER','AMBER','NO_EXCEPTION','HOLD')),('MODE_OVERGENERAL',('AMBER','NO_EXCEPTION','AMBER','HOLD')),('GUESS_UNKNOWN',('AMBER','NO_EXCEPTION','NO_EXCEPTION','AMBER')),('MIXED_HOLD',('AMBER','AMBER','AMBER','AMBER')),('NO_RULE',('BLUE','NO_EXCEPTION','NO_EXCEPTION','HOLD')),('MIXED_HOLD',('BLUE','AMBER','AMBER','AMBER'))]
    cost=lambda mask:sum(c for i,c in enumerate((1,3,2,2)) if mask&(1<<i))
    with zipfile.ZipFile(base/paths[3]) as z:
        ck('Basket archive CRC',z.testzip() is None); bs=z.read('a1/diagnostic_lab/experiment.py')
    defs=[n for n in ast.parse(bs).body if isinstance(n,ast.FunctionDef) and n.name in ('policy','route')];ck('exact Basket AST',len(defs)==2)
    ns={'functools':functools,'collections':collections,'models':models,'cost':cost,'NAMES':questions,'fixed':15,'time':__import__('time'),'measure':lambda *a:None}
    exec(compile(ast.Module(body=defs,type_ignores=[]),'original Basket policy and route','exec'),ns)
    def assess(answers,kind='adaptive',fail=None):
        def reader(j,a,c):
            if j==fail:raise ValueError('simulated unavailable response')
            return answers[j]
        r=ns['route'](None,None,kind,reader=reader);r.pop('elapsed_ms');return r
    rows=[]
    for idx,(label,answers) in enumerate(models):
        f=assess(answers,'full');a=assess(answers);ck('full oracle '+str(idx),f['result']==label);ck('adaptive oracle '+str(idx),a['result']==label);ck('mandatory intake '+str(idx),a['trace'][0][0]=='known_rule');rows.append({'name':str(idx),'answers':answers,'expected':label,'full':f,'adaptive':a})
    ck('unknown response HOLD',assess(('INVALID','NO_EXCEPTION','NO_EXCEPTION','HOLD'))['result']=='HOLD');ck('unavailable probe HOLD',assess(truth,fail=0)['result']=='HOLD')
    # Jerry: an unmodelled composite can masquerade as an admitted profile if only a subset asked.
    # Healthy acceptance must always check ALL four; diagnostic labels remain provisional.
    healthy=assess(truth);ck('healthy covers all four',len(healthy['trace'])==4)
    # Recover original TOOL004 files from pinned archive, run exact source on symbolic XML only.
    with zipfile.ZipFile(base/paths[2]) as z:
        ck('TOOL004 archive CRC',z.testzip() is None)
        prefix='GPOS_Plastic_Surgeon_v3_LAB/'
        names=['plastic_surgeon_v3.py','REFERENCE_READONLY/REANIMATOR_V3_MODULES/reanimator_v21_surgical_intake.py','REFERENCE_READONLY/REANIMATOR_V3_MODULES/reanimator_v22_organ_cabinet.py']
        module_hashes={n:sha(z.read(prefix+n)) for n in names}
        for n in names:(t/Path(n).name).write_bytes(z.read(prefix+n))
    sys.path.insert(0,str(t));import plastic_surgeon_v3 as ps;import reanimator_v22_organ_cabinet as rc
    A='{http://schemas.android.com/apk/res/android}';root='symbolic';pkg='gpos.lab.symbolic';target='res/layout/exception.xml';other='res/layout/healthy.xml'
    def xml(value):return f'<View xmlns:android="http://schemas.android.com/apk/res/android" android:id="@+id/rule" android:layout_width="{value}" android:layout_height="1dp"/>'.encode()
    # 1dp and 2dp are symbolic tokens (BLUE/AMBER), not actual UI or maintenance geometry.
    original={'AndroidManifest.xml':f'<manifest package="{pkg}"/>'.encode(),target:xml('2dp'),other:xml('1dp'),'protected.txt':b'unchanged lesson metadata'}
    bad={**original,target:xml('1dp')};missing={k:v for k,v in original.items() if k!=target}
    def archive(name,files):
        p=t/name
        with zipfile.ZipFile(p,'w') as z:
            for k,v in sorted(files.items()):z.writestr(root+'/'+k,v)
        return p
    def descriptor(p,hash):return {'archive':str(p),'archive_sha256':hash,'project':'Cauldron','generation':'11','root':root+'/','classification':'candidate','expected_package':pkg}
    donor=archive('donor.zip',original);badp=archive('bad.zip',bad);missingp=archive('missing.zip',missing)
    archpins={p:sha(p.read_bytes()) for p in (donor,badp,missingp)}
    cat=rc.examine(descriptor(donor,archpins[donor]));ck('Zoidberg exact donor record',cat['source_files'][target]['sha256']==sha(original[target]));mc=rc.examine(descriptor(missingp,archpins[missingp]));ck('Zoidberg detects missing record',target not in mc['source_files'])
    try:rc.examine(descriptor(donor,'0'*64));raise AssertionError('bad pin accepted')
    except rc.IntakeRefused:ck('Zoidberg wrong donor hash blocked',True)
    s=ps.Snapshot(badp,root);d=ps.Snapshot(donor,root);m=ps.Snapshot(missingp,root)
    def lesson_answer(files,v,mode):
        if v not in ('A','B') or mode not in ('M1','M2'):return 'HOLD'
        path=target if (v,mode)==('A','M2') else other
        if path not in files:return 'HOLD'
        value=ET.fromstring(files[path]).get(A+'layout_width')
        return ({'1dp':'BLUE','2dp':'AMBER'} if path==target else {'1dp':'NO_EXCEPTION','2dp':'AMBER'}).get(value,'HOLD')
    exam_contexts=[('A','M2'),('B','M2'),('A','M1'),(None,'M2')]
    def actual_exam(files):return assess(tuple(lesson_answer(files,*c) for c in exam_contexts))
    initial_exam=actual_exam(s.files)
    ck('ack not comprehension',preflight(letter)=='ASSESSMENT_ONLY' and initial_exam['result']=='NO_RULE')
    ck('admitted exact source for narrow correction',cat['source_files'][target]['sha256']==sha(d.files[target]) and d.files[target]==xml('2dp'))
    def plan(s,op):return {'schema':'GPOS-PS-V3-PLAN-1','source_archive_sha256':s.archive_hash,'source_tree_sha256':s.tree_hash,'source_package':pkg,'source_generation':'11','mode':'DISPOSABLE_LAB_ONLY','operations':[op]}
    op={'kind':'attribute','path':target,'expected_sha256':sha(bad[target]),'element_id':'rule','attribute':'layout_width','before':'1dp','after':'2dp'}
    fixed,report=ps.apply_plan(s,plan(s,op));ck('Hibbert exact repair',fixed==original);ck('Hibbert unchanged healthy',fixed[other]==bad[other] and fixed['protected.txt']==bad['protected.txt']);ck('Hibbert rollback receipt',report['rollback_exact_byte_match'] and report['protected_files_unchanged'])
    restore={'kind':'restore_missing','path':target,'donor_archive_sha256':d.archive_hash,'donor_root':d.root,'donor_generation':'11','provenance':'HASHED_ARCHIVE_BYTES_EXTERNAL_ORIGIN_UNVERIFIED','donor_path':target,'donor_file_sha256':cat['source_files'][target]['sha256']}
    recovered,rr=ps.apply_plan(m,plan(m,restore),d);ck('Zoidberg/Hibbert restore exact missing record',recovered==original and rr['rollback_exact_byte_match'])
    negatives=[('wrong old value',s,plan(s,{**op,'before':'3dp'}),None),('wrong source hash',s,{**plan(s,op),'source_archive_sha256':'0'*64},None),('protected path',s,plan(s,{**op,'path':'protected.txt'}),None),('wrong donor generation',m,plan(m,{**restore,'donor_generation':'10'}),d),('missing donor',m,plan(m,restore),None),('production mode',s,{**plan(s,op),'mode':'PRODUCTION'},None)]
    for n,ss,pp,dd in negatives:
        try:ps.apply_plan(ss,pp,dd);raise AssertionError('accepted '+n)
        except ps.SurgicalHold:ck('surgeon rejects '+n,True)
    # Postcondition from actual returned XML; independent literal expected table authored here.
    contexts=[('A','M2','AMBER'),('A','M1','NO_EXCEPTION'),('B','M2','NO_EXCEPTION'),('B','M1','NO_EXCEPTION'),(None,'M2','HOLD'),('A',None,'HOLD'),('C','M2','HOLD'),('A','M3','HOLD')]
    post=[]
    for v,mde,w in contexts:
        x,y,z=lesson_answer(bad,v,mde),lesson_answer(fixed,v,mde),lesson_answer(recovered,v,mde);ck('transfer '+str((v,mde)),y==z==w);ck('scope '+str((v,mde)),(x!=y)==((v,mde)==('A','M2')));post.append({'context':[v,mde],'before':x,'after':y,'restored':z,'expected':w})
    ck('missing record never guessed',lesson_answer(missing,'A','M2')=='HOLD')
    ck('healthy record actually used',lesson_answer({**fixed,other:xml('2dp')},'B','M1')=='AMBER')
    after_exam=actual_exam(fixed); restored_exam=actual_exam(recovered)
    ck('actual post-repair adaptive healthy',after_exam['result']==restored_exam['result']=='HEALTHY')
    ck('healthy examination all four',len(after_exam['trace'])==4)
    for p,h in archpins.items():ck('synthetic original unchanged '+p.name,sha(p.read_bytes())==h)
    # POIROT exact witness; separate expected final labels, not independent author.
    raw=enc(post);exp={('lesson',str(i)):w for i,(_,_,w) in enumerate(contexts)}
    with zipfile.ZipFile(base/paths[4]) as z:ck('POIROT CRC',z.testzip() is None);ws=z.read('exp004_lab03/lab03.py')
    wns={'sha':sha,'pin':sha(raw),'expected':exp};exec(compile(ast.Module(body=[n for n in ast.parse(ws).body if isinstance(n,ast.FunctionDef) and n.name=='witness'],type_ignores=[]),'original POIROT witness','exec'),wns)
    witness=wns['witness'];rep={'scope':'local synthetic','executed':True,'evidence':sha(raw),'checks':[{'job':'lesson','fault':str(i),'verdict':p['after'],'release':False} for i,p in enumerate(post)]}
    for n,w in [('clean','PASS'),('omitted','COVERAGE'),('wrong','ORACLE'),('authority','ORACLE'),('tamper','EVIDENCE'),('native','SCOPE')]:
        r=copy.deepcopy(rep);bb=raw
        if n=='omitted':r['checks'].pop()
        if n=='wrong':r['checks'][0]['verdict']='BLUE'
        if n=='authority':r['checks'][0]['release']=True
        if n=='tamper':bb+=b' '
        if n=='native':r['scope']='native'
        ck('POIROT '+n,witness(r,bb)==w)
    # Step Forward: closure derives from observed gates, exam and postcondition, not acknowledgment.
    def close(l,exam,rep,data,post):
        gate=preflight(l)
        if gate!='ASSESSMENT_ONLY':return gate
        if exam is None:return 'ASSESSMENT_PENDING'
        if exam['result']!='HEALTHY':return 'CORRECTION_REQUIRED'
        if rep is None or data is None or post is None:return 'REINSPECTION_HOLD'
        if enc(post)!=data or witness(rep,data)!='PASS':return 'REINSPECTION_HOLD'
        if len(post)!=len(contexts) or any(p['after']!=p['expected'] for p in post):return 'REINSPECTION_HOLD'
        return 'BOUNDED_FIXTURE_CLOSED'
    closure={'ack_only':close(letter,None,None,None,None),'failed_exam':close(letter,initial_exam,None,None,None),'healthy_without_reinspection':close(letter,after_exam,None,None,None),'after_repair':close(letter,after_exam,rep,raw,post),'tampered_receipt':close(letter,after_exam,rep,raw+b' ',post),'global_understanding':'UNKNOWN'}
    for k,v in {'ack_only':'ASSESSMENT_PENDING','failed_exam':'CORRECTION_REQUIRED','healthy_without_reinspection':'REINSPECTION_HOLD','after_repair':'BOUNDED_FIXTURE_CLOSED','tampered_receipt':'REINSPECTION_HOLD'}.items():ck('Step Forward '+k,closure[k]==v)
    # Unmodelled alternative: same early observations may lead to the wrong diagnostic label.
    import itertools
    hidden=None
    known={tuple(v) for _,v in models}
    for candidate in itertools.product(('AMBER','BLUE','NO_EXCEPTION','HOLD'),repeat=4):
        if candidate in known:continue
        a=assess(candidate);f=assess(candidate,'full')
        if a['result']!='HOLD' and f['result']=='HOLD':hidden={'answers':candidate,'adaptive':a,'full':f};break
    ck('Jerry finds limited-catalog counterexample',hidden is not None)
    for p,h in pins.items():ck('unchanged '+p,sha((base/p).read_bytes())==h)
    out.mkdir();receipt={'scope':'same-author symbolic XML and deterministic response patterns; no Qwen, no actual semantic learning, no production or model changes','parent_sha256':sha(b),'parent_log':log,'pins':pins,'module_hashes':module_hashes,'checks':checks,'gates':gates,'profiles':rows,'costs':{k:{'probes':sum(len(r[k]['trace']) for r in rows),'modeled_cost':sum(r[k]['cost'] for r in rows)} for k in ['full','adaptive']},'surgical_receipt':report,'restore_receipt':rr,'transfer':post,'closure':closure,'actual_exams':{'before':initial_exam,'after':after_exam,'restored':restored_exam},'unmodelled_counterexample':hidden,'authorization':False,'final_invention':None}
    (out/'GPOS_Cauldron01_LAB11_Receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(len(checks),'assertions',len(rows),'profiles',receipt['costs']);print('transfer',[(p['context'],p['before'],p['after']) for p in post])
