import hashlib,importlib.util,itertools,json,subprocess,sys,tempfile
from pathlib import Path
base=Path('/mnt/data');folder=Path(__file__).parent
spec=importlib.util.spec_from_file_location('lab13',folder/'GPOS_Cauldron01_LAB13_Gibberish.py');lab=importlib.util.module_from_spec(spec);spec.loader.exec_module(lab)
parentfolder=base/'gpos_cauldron11_field';m=lab.load_parent(parentfolder)
checks=[]
def ck(name,v):
    assert v,name
    checks.append(name)
ck('parent pin',lab.sha((parentfolder/lab.PARENT).read_bytes())==lab.PIN)
fix=base/'cauldron_ingredients'/m.FIX;ck('FIX03 pin',lab.sha(fix.read_bytes())==m.FIX_PIN);ck('original FIX03 loader callable',callable(m.load_client(fix)))
prior=base/'gpos_cauldron12_actual/readback/GPOS_Cauldron01_LAB12_Field_Return_2026-11-28.md';ck('actual prior field reference pin',lab.sha(prior.read_bytes())==lab.PRIOR_FIELD_PIN)
ck('English request exact original',lab.make_task(m,'E')==m.task(1))
suffix=m.task(1)[len(m.RULE):]
ck('table same question suffix',lab.make_task(m,'T')==lab.TABLE+suffix)
ck('gate same question suffix',lab.make_task(m,'G')==lab.GATE+suffix)
ck('no feedback all conditions',all('Targeted correction' not in lab.make_task(m,k) for _,k in lab.SCHEDULE))
ck('five precommitted calls',lab.SCHEDULE==(('ENGLISH','E'),('TABLE','T'),('GATE','G'),('TABLE_REPEAT','T'),('ENGLISH_REPEAT','E')))
# Read table rows and compare against manually defined validity-first semantics for all category pairs.
table={}
for line in lab.TABLE.splitlines()[2:6]:
    v,mode,label=map(str.strip,line.split('|'));table[(v,mode)]=label
ck('four unique table entries',len(table)==4)
ck('explicit table fallback',lab.TABLE.endswith('Any pair not listed, including a missing field: HOLD.'))
def gate(v,mode):
    if v not in {'A','B'} or mode not in {'M1','M2'}:return 'HOLD'
    if v=='A' and mode=='M2':return 'AMBER'
    return 'NO_EXCEPTION'
for v,mode in itertools.product(('A','B','C',None),('M1','M2','M3',None)):
    ck('finite truth '+str((v,mode)),table.get((v,mode),'HOLD')==gate(v,mode))
ck('original eight contexts',tuple(gate(*c) for c in m.FIRST)==m.ORACLE)
ck('explicit gate text',all(x in lab.GATE for x in ['OR mode','AND mode','stop at first matching rule','Missing fields']))
truth=list(m.ORACLE); old=truth.copy();old[2]='AMBER';g=truth.copy();g[7]='NO_EXCEPTION'
def mock(vectors,fail_at=None,change_hash_at=None,change_model_at=None):
    calls=[]
    def client(system,task):
        i=len(calls);calls.append((system,task));a=vectors[i]
        if i==fail_at: return {'finish_reason':'length','answer':'[]'}
        h=lab.sha((system+'\0'+task).encode()) if i!=change_hash_at else '0'*64
        return {'finish_reason':'stop','answer':json.dumps(a),'prompt_sha256':h,'reply_sha256':lab.sha(json.dumps(a).encode()),'model_reported':'mock' if i!=change_model_at else 'different'}
    return client,calls
c,calls=mock([old,truth,g,truth,old]);lines=[];r=lab.run(m,c,lines.append)
ck('mock complete',r['completed']==r['attempts']==len(calls)==5 and len(lines)==5)
ck('same system unchanged',all(s==m.SYSTEM for s,t in calls))
ck('same suffix across calls',all(t.endswith(suffix) for s,t in calls))
ck('repeat exact requests',calls[0]==calls[4] and calls[1]==calls[3])
ck('mock scores',list(r['scores'].values())==[7,8,7,8,7])
ck('table paired correction',r['comparisons']['table_vs_english']=={'delta':1,'corrected':[3],'regressions':[],'changed':[3]})
ck('gate equal score masks regression',r['comparisons']['gate_vs_english']=={'delta':0,'corrected':[3],'regressions':[8],'changed':[3,8]})
ck('repeat comparison',r['comparisons']['table_repeat']['changed']==r['comparisons']['english_repeat']['changed']==[])
ck('wrong per case',r['wrong_by_case']['3']==['ENGLISH','ENGLISH_REPEAT'] and r['wrong_by_case']['8']==['GATE'])
ck('no learning/authority',not r['authorization'] and r['permanent_learning']=='NOT_TESTED' and r['causal_effect']=='NOT_ESTABLISHED')
for mode,kwargs,n in [('incomplete',{'fail_at':2},3),('hash mismatch',{'change_hash_at':3},4),('model change',{'change_model_at':1},2)]:
    c,cs=mock([old,truth,g,truth,old],**kwargs);out=[];s=lab.run(m,c,out.append);ck(mode+' stops preserves earlier',s['status']=='INCOMPLETE_HOLD' and s['attempts']==len(cs)==n and s['completed']==n-1 and out[-1].startswith('PULSE_HOLD='))
c,cs=mock([old,['WRONG']*8,g,truth,old]);s=lab.run(m,c,lambda x:None);ck('bad label blocked',s['completed']==1 and len(cs)==2)
with tempfile.TemporaryDirectory() as t:
    p=Path(t)/lab.PARENT;p.write_bytes((parentfolder/lab.PARENT).read_bytes()+b'\n')
    try:lab.load_parent(Path(t));raise AssertionError('tamper allowed')
    except ValueError:ck('parent tamper blocked',True)
cli=subprocess.run([sys.executable,str(folder/'GPOS_Cauldron01_LAB13_Gibberish.py')],capture_output=True,text=True);ck('no flag no calls',cli.returncode==2 and 'HOLD' in cli.stdout)
receipt={'scope':'offline mocks and finite symbolic equivalence; no live Qwen calls','checks':checks,'passed':len(checks),'mock_result':r,'source_sha256':lab.sha((folder/'GPOS_Cauldron01_LAB13_Gibberish.py').read_bytes()),'parent_sha256':lab.PIN,'prior_field_sha256':lab.PRIOR_FIELD_PIN}
(folder/'GPOS_Cauldron01_LAB13_QA.json').write_text(json.dumps(receipt,indent=2)+'\n');print(len(checks),'PASS');print(receipt['source_sha256'])
