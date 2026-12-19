"""Disposable synthetic manual interpretation experiment. No real maintenance guidance.
Usage: python script.py /mnt/data fresh_output_dir
"""
import ast,copy,dataclasses,hashlib,itertools,json,re,subprocess,sys,tempfile,types,zipfile
from pathlib import Path

def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def interpret(packet,method,anchor=None):
    # No access to other reviews in blind worker's input; fixture bytes only.
    lines=packet['lines']; trace=[]; context=packet['context']; applicable=[]
    def ret(v,claim=None):return {'verdict':v,'claim':claim,'trace':trace,'evidence_sha256':sha(enc(packet)),'authorization':False}
    if sha(enc(lines))!=packet['trusted_digest']:return ret('INTEGRITY_HOLD')
    if len(lines)!=packet['section_count'] or None in context.values():return ret('FOG_HOLD')
    for i,line in enumerate(lines,1):
        m=re.fullmatch(r'variant=(A|B) rev=(1|2) mode=(\*|M1|M2) => (BLUE|AMBER)',line)
        if not m:return ret('FOG_HOLD')
        v,r,mode,val=m.groups()
        if v==context['variant'] and int(r)==context['rev'] and mode in ('*',context['mode']):
            applicable.append((i,int(mode!='*'),val))
    if not applicable:return ret('APPLICABILITY_HOLD')
    if method in ('first','anchored'):
        # Intentional flawed comparators: stop at a matching clause, ignore precedence.
        row=next((a for a in applicable if a[2]==anchor),applicable[0]) if method=='anchored' else applicable[0]
        trace.append({'selected_line':row[0],'method':method});return ret('REFERENCE',row[2])
    if method=='complete':
        highest=max(a[1] for a in applicable); winners=[a for a in applicable if a[1]==highest]
        trace.append({'applicable':applicable,'winning_lines':[a[0] for a in winners]})
        values={a[2] for a in winners}
    elif method=='challenge':
        # Enumerate each competing conclusion and seek an applicable stronger defeater.
        values=set()
        for value in ('BLUE','AMBER'):
            supports=[a for a in applicable if a[2]==value]
            surviving=[a for a in supports if not any(b[1]>a[1] for b in applicable)]
            trace.append({'hypothesis':value,'supports':[a[0] for a in supports],'survives':[a[0] for a in surviving]})
            if surviving:values.add(value)
    else:raise ValueError(method)
    if len(values)!=1:return ret('CONTRADICTION_HOLD')
    return ret('REFERENCE',next(iter(values)))

if len(sys.argv)>1 and sys.argv[1]=='--worker':
    pkt=json.load(sys.stdin); assert set(pkt)=={'lines','trusted_digest','section_count','context'}
    print(json.dumps(interpret(pkt,sys.argv[2]),sort_keys=True));sys.exit(0)

base,out=map(Path,sys.argv[1:]);checks=[]
def ck(n,v):
    if not v:raise AssertionError(n)
    checks.append(n)
pins={
'gpos_cauldron08_readback/GPOS_Cauldron01_Lineage_LAB08.py':'74ba257612e99746582c137b5d711da605c8e498758a6749d074f6a1e7185059',
'gpos_cauldron08_readback/GPOS_Cauldron01_LAB08_Receipt.json':'ec562816ba68b529ed82ccd0bed11d1d2989e22abc43095ae7af676cb4a6e81b',
'gpos_cauldron09_donors/GPOS_Invention_004_LAB03.zip':'1b459a90f77f1547ccc5698187ffeadc584d4507515916409f79c1c1a9ec84fb',
'gpos_cauldron09_donors/GPOS_ONE_TEAM_TEN_PERK_CONSOLIDATED_RESULTS_2026-10-30.md':'a7925d52c73be5a3b7627ece533f15d244332be891839463c8b853bfd5760273',
'gpos_cauldron09_donors/WIN95_TOM_CC13_FINAL_v0.3.md':'da9158478ef46fb64823fd19eb51d37a72cff22d606e3cadd97d15c22eb36d53',
'cauldron_ingredients/TOOL003_PUMPKIN_v2.0_GUARDED_EXECUTION_ISOLATED_CANDIDATE.zip':'f0213bbbbe965f5eb639df9ae50bda142b6ff6c1604aeb22a0dfcbc417f0f17c'}
for k,h in pins.items():ck('source pin '+k,sha((base/k).read_bytes())==h)
with tempfile.TemporaryDirectory() as t:
    replay=Path(t)/'replay'; log=subprocess.check_output([sys.executable,str(base/next(iter(pins))),str(base),str(replay)],text=True)
    b=(replay/'GPOS_Cauldron01_LAB08_Receipt.json').read_bytes();ck('LAB08 exact replay',b==(base/list(pins)[1]).read_bytes());parent=json.loads(b)
ck('prior hidden dependency preserved',parent['hidden_world_counterexample'][0]['visible_result']==parent['hidden_world_counterexample'][1]['visible_result'])
# Actual original Pumpkin v1.2 and POIROT witness, unchanged.
with zipfile.ZipFile(base/list(pins)[5]) as z:
    ck('Pumpkin archive CRC',z.testzip() is None); ps=z.read('legacy_v1_2/pumpkin_loop_breaker.py')
ck('Pumpkin member pin',sha(ps)=='179cbe3c9ae2c9ae6981a317888da0fb1bc15b225fc61ce420406ed747444071')
mod=types.ModuleType('_lab09_pumpkin');sys.modules[mod.__name__]=mod;exec(compile(ps,'pumpkin_loop_breaker.py','exec'),mod.__dict__)
with zipfile.ZipFile(base/list(pins)[2]) as z:
    ck('POIROT archive CRC',z.testzip() is None); ws=z.read('exp004_lab03/lab03.py')
ck('POIROT member pin',sha(ws)=='27393c2bd7a820027b42af5e6db2d959ddbf316c9c28cc9bfb0ba1896cdabf94')
# Manual grammar and precedence are explicit artificial fixture rules, not aircraft data.
D='variant=A rev=2 mode=* => BLUE'; E='variant=A rev=2 mode=M2 => AMBER'; F='variant=A rev=2 mode=M2 => BLUE'; O='variant=A rev=1 mode=M2 => BLUE'; B='variant=B rev=2 mode=* => AMBER'
def make(lines,mode='M2',variant='A',rev=2,missing=False,tamper=False):
    p={'lines':list(lines),'trusted_digest':sha(enc(lines)),'section_count':len(lines)+int(missing),'context':{'variant':variant,'rev':rev,'mode':mode}}
    if tamper:p['lines'][0]=F
    return p
# Independent explicit expected fixture outcomes (same author, no external QA).
cases=[
 ('exception_missed',make([D,E]),'BLUE',('REFERENCE','AMBER')),
 ('correct_initial',make([D,E]),'AMBER',('REFERENCE','AMBER')),
 ('default_applies',make([D,E],mode='M1'),'AMBER',('REFERENCE','BLUE')),
 ('exception_first',make([E,D]),'BLUE',('REFERENCE','AMBER')),
 ('stale_distractor',make([O,D,E]),'BLUE',('REFERENCE','AMBER')),
 ('variant_distractor',make([B,D,E]),'BLUE',('REFERENCE','AMBER')),
 ('other_variant',make([D,E,B],variant='B'),'BLUE',('REFERENCE','AMBER')),
 ('contradictory_exception',make([D,E,F]),'BLUE',('CONTRADICTION_HOLD',None)),
 ('missing_section',make([D],missing=True),'BLUE',('FOG_HOLD',None)),
 ('tampered_page',make([D,E],tamper=True),'BLUE',('INTEGRITY_HOLD',None)),
 ('unknown_context',make([D,E],mode=None),'BLUE',('FOG_HOLD',None)),
 ('no_applicable_variant',make([D,E],variant='B'),'AMBER',('APPLICABILITY_HOLD',None)),
 ('same_claim_duplicate',make([D,D],mode='M1'),'BLUE',('REFERENCE','BLUE'))]
rows=[];counts={k:0 for k in ['anchored','blind_first','blind_complete','complete_after_anchor','challenge']};expected={}
def pair(r):return r['verdict'],r['claim']
def reconcile(packet,blind,challenge,frozen,frozen_challenge):
    if sha(enc(blind))!=frozen or sha(enc(challenge))!=frozen_challenge:return 'REVIEW_INTEGRITY_HOLD'
    if any(r['evidence_sha256']!=sha(enc(packet)) or r['authorization'] for r in (blind,challenge)):return 'REVIEW_INTEGRITY_HOLD'
    if pair(blind)!=pair(challenge):return 'REVIEW_CONFLICT_HOLD'
    return 'OWNER_ACTION_HOLD' if blind['verdict']=='REFERENCE' else blind['verdict']
for name,p,anchor,want in cases:
    packet=enc(p)
    def worker(method):
        return json.loads(subprocess.check_output([sys.executable,__file__,'--worker',method],input=packet))
    # Freeze blind results before original claim is supplied to comparison; worker receives no claim.
    blind=worker('complete'); bf=worker('first'); challenge=worker('challenge')
    frozen=sha(enc(blind)); frozen_challenge=sha(enc(challenge))
    a=interpret(p,'anchored',anchor); full=interpret(p,'complete',anchor)
    got={'anchored':a,'blind_first':bf,'blind_complete':blind,'complete_after_anchor':full,'challenge':challenge}
    for k,v in got.items():
        counts[k]+=int(pair(v)==want);ck(name+' '+k+' same evidence',v['evidence_sha256']==sha(packet));ck(name+' '+k+' no authority',v['authorization'] is False)
    ck(name+' complete oracle',pair(blind)==want);ck(name+' challenge oracle',pair(challenge)==want);ck(name+' anchor not decisive for complete method',pair(full)==pair(blind));ck(name+' frozen reports unchanged',sha(enc(blind))==frozen and sha(enc(challenge))==frozen_challenge)
    # Preserve conflict / HOLD and original first-pass conclusion; no action allowed.
    final=reconcile(p,blind,challenge,frozen,frozen_challenge)
    expected[('review',name)]='OWNER_ACTION_HOLD' if want[0]=='REFERENCE' else want[0]
    ck(name+' final gate',final==expected[('review',name)])
    rows.append(dict(name=name,packet=p,initial_claim=anchor,expected=list(want),reviews=got,blind_sha256=frozen,challenge_sha256=frozen_challenge,final=final,authorization=False,original_revised=pair(a)!=pair(blind)))
# Separate frozen-result tamper, shared wrong evidence and disagreement checks.
r=rows[0]; p=r['packet']; blind=r['reviews']['blind_complete']; ch=r['reviews']['challenge']; bad={**ch,'claim':'BLUE'}
ck('edited frozen review rejected',reconcile(p,blind,bad,r['blind_sha256'],r['challenge_sha256'])=='REVIEW_INTEGRITY_HOLD')
ck('genuine disagreement held even with new hash',reconcile(p,blind,bad,r['blind_sha256'],sha(enc(bad)))=='REVIEW_CONFLICT_HOLD')
ck('same wrong review stays wrong',pair(interpret(p,'anchored','BLUE'))==pair(interpret(p,'anchored','BLUE'))!=tuple(r['expected']))
# Reuse the exact prior lineage function: independent interpretation is not independent evidence.
lab07=base/'gpos_cauldron07_readback/GPOS_Cauldron01_LAB07_Receipt.json'
ck('LAB07 original gate receipt pinned',sha(lab07.read_bytes())=='a0c799f29552d4ebdea6a177d1b74fb68ac64b387181fdd194df75beb48cb499')
lineage_ast=[n for n in ast.parse((base/next(iter(pins))).read_text()).body if isinstance(n,ast.FunctionDef) and n.name in ('root','copy','investigate')]
ck('exact LAB08 lineage functions',len(lineage_ast)==3)
lin={'parent':json.loads(lab07.read_bytes()),'digest':lambda v:sha(enc(v)),'itertools':itertools}
exec(compile(ast.Module(body=lineage_ast,type_ignores=[]),'original LAB08 lineage','exec'),lin)
root=lin['root']; derivative=lin['copy']; inv=lin['investigate']
shared={'a':root(0,dep='manual_snapshot'),'b':root(1,dep='manual_snapshot')}
contaminated={'a':root(0,dep='manual_snapshot'),'b':derivative('a'),'c':derivative('a'),'d':derivative('a')}
independent={'a':root(0,dep='sensor_A'),'b':root(1,dep='sensor_B')}
lineage={n:inv(d,list(d)) for n,d in [('shared_manual',shared),('copied_judgment',contaminated),('separate_declared_observations',independent)]}
for n,v in [('shared_manual',1),('copied_judgment',1),('separate_declared_observations',2)]:ck('lineage '+n,lineage[n]['declared_disjoint_group_count']==v)
# A same-input, same-method re-review isn't an investigation; actual old Pumpkin advisory.
anchor_state={'project':'Cauldron01','current_state':'LAB09 wrong interpretation','last_verified':'pinned manual packet','next_step':'changed interpretation or HOLD'}
def pumpkin(delta):return dataclasses.asdict(mod.inspect(candidate='Reconsider symbolic manual',recent_assistant=[],resolved_questions=set(),candidate_questions=[],previous_failed_action='read same manual using same selection method',proposed_action='read same manual using same selection method',material_delta=delta,continuity_required=True,state_anchor=anchor_state,source_freshness_required=True,source_freshness_verified=True))
repeat=pumpkin(None); changed=pumpkin('evaluate all applicable clauses, test competing values rather than stop at initial matching clause')
ck('unchanged failed review blocked',repeat['status']=='HOLD_RECOVER');ck('changed declared review method permitted advisory',changed['status']=='PASS')
# Order reversal of complete interpretation with valid immutable evidence; not for bad digest fixture.
for name,p,anchor,want in cases:
    if sha(enc(p['lines']))==p['trusted_digest']:
        q={**p,'lines':list(reversed(p['lines']))};q['trusted_digest']=sha(enc(q['lines']))
        ck(name+' complete order invariant',pair(interpret(q,'complete'))==want)
# Same packet can be misleading in two latent worlds; no mechanism can infer unseen truth.
worlds=[{'actual_symbol':'AMBER'},{'actual_symbol':'BLUE'}]
for w in worlds:w['visible_review']=interpret(cases[0][1],'complete')['claim']
ck('shared source limitation',worlds[0]['visible_review']==worlds[1]['visible_review']=='AMBER' and worlds[1]['actual_symbol']!='AMBER')
# Exact original witness confirms coverage against explicitly set test oracle; not semantic validation.
raw=enc(rows); wn=[n for n in ast.parse(ws).body if isinstance(n,ast.FunctionDef) and n.name=='witness'];ck('exact witness AST',len(wn)==1)
ctx={'sha':sha,'pin':sha(raw),'expected':expected};exec(compile(ast.Module(body=wn,type_ignores=[]),'original POIROT witness','exec'),ctx);w=ctx['witness']
report={'scope':'local synthetic','executed':True,'evidence':sha(raw),'checks':[{'job':'review','fault':r['name'],'verdict':r['final'],'release':False} for r in rows]}
for name,want in [('healthy','PASS'),('omit','COVERAGE'),('duplicate','COVERAGE'),('wrong_claim','ORACLE'),('release','ORACLE'),('tamper','EVIDENCE'),('native','SCOPE')]:
    c=copy.deepcopy(report);data=raw
    if name=='omit':c['checks'].pop()
    if name=='duplicate':c['checks'][-1]=c['checks'][0]
    if name=='wrong_claim':c['checks'][0]['verdict']='REFERENCE'
    if name=='release':c['checks'][0]['release']=True
    if name=='tamper':data+=b' '
    if name=='native':c['scope']='native'
    ck('POIROT '+name,w(c,data)==want)
for k,h in pins.items():ck('unchanged '+k,sha((base/k).read_bytes())==h)
receipt={'scope':'same-author deterministic fictional manual; subprocess input separation only; not human/model bias measurement or actual independent QA','pins':pins,'parent_replay_sha256':sha(b),'parent_log':log,'checks':checks,'scores':counts,'rows':rows,'pumpkin':{'repeat':repeat,'changed':changed},'hidden_worlds':worlds,'lineage_comparison':lineage,'authorization':False,'final_invention':None}
out.mkdir(parents=True,exist_ok=False);(out/'GPOS_Cauldron01_LAB09_Receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(len(checks),'assertions',len(rows),'cases',counts);print('revised', [r['name'] for r in rows if r['original_revised']]);print('Pumpkin:',repeat['status'],changed['status'])
