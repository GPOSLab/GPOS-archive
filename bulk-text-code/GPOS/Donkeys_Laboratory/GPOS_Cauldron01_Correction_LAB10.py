"""Isolated correction handoff fixture. No production or learning-runtime writes."""
import ast,copy,hashlib,json,subprocess,sys,tempfile,zipfile
from pathlib import Path
base=Path(sys.argv[1]); out=Path(sys.argv[2]); checks=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def ck(n,x):
    assert x,n
    checks.append(n)
paths={'parent':base/'gpos_cauldron09_readback/GPOS_Cauldron01_Reconsideration_LAB09.py','receipt':base/'gpos_cauldron09_readback/GPOS_Cauldron01_LAB09_Receipt.json','hermes':base/'gpos_cauldron10/donors/GPOS_Hermes_Disposable_Challenge_LAB01_Proof.zip','draw':base/'gpos_cauldron10/draw.json'}
pins={'parent':'4b4e531e91448a40c0cb18581aad9c52a79baf1958ccdf5defe4f6f529f36e0b','receipt':'56d64a9d14823cc38d84a1333a95c9788ce6d99a14625de4a8393b1a95c4bfd5','hermes':'c864b08411b1f7cbd02d80deb7f5476252a636cad172d9de844bd62790d7bcb3'}
for k,h in pins.items():ck('pin '+k,sha(paths[k].read_bytes())==h)
with zipfile.ZipFile(paths['hermes']) as z:
    ck('Hermes CRC',z.testzip() is None)
    for n,h in json.loads(z.read('EVIDENCE_SHA256.json'))['sha256'].items():ck('Hermes member '+n,sha(z.read(n))==h)
    hr=json.loads(z.read('HERMES_CHALLENGE_RESULTS.json'))
ck('preserve historic 18/22',hr['totals']=={'pass':18,'fail':4});ck('preserve all four gaps',[r['id'] for r in hr['results'] if r['status']=='FAIL']==['H17','H18','H19','H20'])
with tempfile.TemporaryDirectory() as t:
    r=Path(t)/'replay'; log=subprocess.check_output([sys.executable,str(paths['parent']),str(base),str(r)],text=True)
    b=(r/'GPOS_Cauldron01_LAB09_Receipt.json').read_bytes();ck('LAB09 exact replay',b==paths['receipt'].read_bytes()); parent=json.loads(b)
# Unchanged original functions used to validate correction, not merely compare strings.
import re
ns={'sha':sha,'enc':enc,'re':re}
tree=ast.parse(paths['parent'].read_text()); names={'interpret','pair','reconcile'}
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),'LAB09 original AST','exec'),ns)
rows={r['name']:r for r in parent['rows']}
# Trusted local fixture catalog; not a signed message, live recipient or database.
def issue(row,home='mission/A',version=1):
    p=row['packet']; old=row['reviews']['anchored']; new=ns['interpret'](p,'complete'); alt=ns['interpret'](p,'challenge')
    assert ns['pair'](new)==ns['pair'](row['reviews']['blind_complete'])
    assert ns['reconcile'](p,new,alt,sha(enc(new)),sha(enc(alt)))==row['final']
    return {'home':home,'version':version,'evidence':sha(enc(p)),'old':list(ns['pair'](old)),'new':list(ns['pair'](new)),'decision':row['final'],'authorization':False}
correct=issue(rows['exception_missed']); conflict=issue(rows['contradictory_exception'],'mission/C'); unchanged=issue(rows['correct_initial'],'mission/B')
ck('actual parent correction',correct['old']==['REFERENCE','BLUE'] and correct['new']==['REFERENCE','AMBER']);ck('actual parent withdrawal',conflict['new']==['CONTRADICTION_HOLD',None]);ck('no action',all(not p['authorization'] for p in [correct,conflict,unchanged]))
trusted={sha(enc(p)):p for p in [correct,conflict,unchanged]}
def state(p):return {'home':p['home'],'version':p['version'],'evidence':p['evidence'],'claim':p['old'],'decision':'UNREVIEWED','seen':[],'authorization':False}
def deliver(s,p,digest,ack=True):
    before=copy.deepcopy(s)
    def reject(v):return v,before
    if not p.get('home'):return reject('RETURN_HOME_HOLD')
    if sha(enc(p))!=digest or digest not in trusted:return reject('INTEGRITY_HOLD')
    if p['home']!=s['home']:return reject('WRONG_HOME_HOLD')
    if digest in s['seen']:return reject('DUPLICATE_NO_CHANGE')
    if p['version']!=s['version'] or p['evidence']!=s['evidence'] or p['old']!=s['claim']:return reject('STALE_CONTEXT_HOLD')
    if not ack:return reject('DELIVERY_UNCONFIRMED_HOLD')
    s=copy.deepcopy(s);s['claim']=p['new'];s['decision']=p['decision'];s['seen'].append(digest)
    return 'LOCAL_ACKNOWLEDGED',s
h=sha(enc(correct)); hc=sha(enc(conflict)); hu=sha(enc(unchanged)); s=state(correct); accepted=deliver(s,correct,h)[1]
mut=lambda p,**kw:{**p,**kw}
# Each row explicitly declares expected result; rejected deliveries must leave state identical.
cases=[('normal',s,correct,h,True,'LOCAL_ACKNOWLEDGED'),('missing_home',s,mut(correct,home=''),h,True,'RETURN_HOME_HOLD'),('wrong_home',mut(s,home='mission/B'),correct,h,True,'WRONG_HOME_HOLD'),('stale_version',mut(s,version=2),correct,h,True,'STALE_CONTEXT_HOLD'),('changed_evidence',mut(s,evidence='different'),correct,h,True,'STALE_CONTEXT_HOLD'),('changed_claim',mut(s,claim=['REFERENCE','AMBER']),correct,h,True,'STALE_CONTEXT_HOLD'),('tamper',s,mut(correct,new=['REFERENCE','BLUE']),h,True,'INTEGRITY_HOLD'),('rehash_tamper',s,mut(correct,new=['REFERENCE','BLUE']),sha(enc(mut(correct,new=['REFERENCE','BLUE']))),True,'INTEGRITY_HOLD'),('forged_authority',s,mut(correct,authorization=True),sha(enc(mut(correct,authorization=True))),True,'INTEGRITY_HOLD'),('no_ack',s,correct,h,False,'DELIVERY_UNCONFIRMED_HOLD'),('duplicate',accepted,correct,h,True,'DUPLICATE_NO_CHANGE'),('contradiction_withdrawal',state(conflict),conflict,hc,True,'LOCAL_ACKNOWLEDGED'),('already_correct',state(unchanged),unchanged,hu,True,'LOCAL_ACKNOWLEDGED')]
results=[]
for n,st,p,d,a,w in cases:
    before=copy.deepcopy(st); v,after=deliver(st,p,d,a);ck(n+' verdict',v==w);ck(n+' input immutable',st==before);ck(n+' no action',not after['authorization']);ck(n+' postcondition',after['claim']==p['new'] and after['decision']==p['decision'] and d in after['seen'] if v=='LOCAL_ACKNOWLEDGED' else after==before);results.append({'name':n,'result':v,'before':before,'after':after})
# Three synthetic recipients share a historical conclusion, not three sources of truth.
recipients={k:state(correct) for k in ['coworker','inspector','director']}
# Simulate missing acknowledgment; only successful delivery changes recipient state.
trace=[]
for name,ack in [('coworker',True),('inspector',True),('director',False)]:
    v,recipients[name]=deliver(recipients[name],correct,h,ack);trace.append([name,v])
ck('partial propagation detected',sum(x['claim']==correct['new'] for x in recipients.values())==2);ck('director remains old',recipients['director']['claim']==correct['old']);ck('no global completion',any(h not in x['seen'] for x in recipients.values()))
first=copy.deepcopy(recipients);v,recipients['director']=deliver(recipients['director'],correct,h,True);trace.append(['director_retry',v]);ck('bounded retry completes declared set',all(h in x['seen'] for x in recipients.values()));ck('prior recipients unchanged',all(first[k]==recipients[k] for k in ['coworker','inspector']))
# Same observed set in two possible worlds; unseen copy cannot be inferred.
worlds=[{'observed':recipients,'hidden_copies':0},{'observed':recipients,'hidden_copies':1}];ck('hidden copy counterexample',enc(worlds[0]['observed'])==enc(worlds[1]['observed']) and worlds[0]['hidden_copies']!=worlds[1]['hidden_copies'])
for k,h in pins.items():ck('unchanged '+k,sha(paths[k].read_bytes())==h)
out.mkdir(); receipt={'scope':'synthetic correction delivery; no live Hermes, learning or recipients','pins':pins,'draw':json.loads(paths['draw'].read_text()),'parent_replay_sha256':sha(b),'parent_log':log,'hermes_historical':hr['totals'],'historical_gaps':['H17','H18','H19','H20'],'checks':checks,'cases':results,'correction':correct,'withdrawal':conflict,'propagation':{'trace':trace,'partial':first,'complete_declared':recipients,'worlds':worlds,'global_coverage':'UNKNOWN'},'authorization':False,'final_invention':None}
(out/'GPOS_Cauldron01_LAB10_Receipt.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n');print(len(checks),'assertions;',len(results),'delivery scenarios; exact LAB09 replay');print(trace)
