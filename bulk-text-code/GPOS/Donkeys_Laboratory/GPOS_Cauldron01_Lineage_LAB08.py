"""Offline synthetic source lineage comparison; no model, live auth or real-world decisions.
Usage: python script.py /mnt/data fresh_output_dir
"""
import hashlib,json,itertools,subprocess,sys,tempfile
from pathlib import Path
base,out=map(Path,sys.argv[1:]); checks=[]
def ck(n,v):
    if not v: raise AssertionError(n)
    checks.append(n)
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(v):return sha(json.dumps(v,sort_keys=True,separators=(',',':')).encode())
paths={
 'parent':('gpos_cauldron07_readback/GPOS_Cauldron01_Context_LAB07.js','7329d4c264a813a00c21202982db0e089bc41a38e02f7572b9c2d67043a2daa5'),
 'parent_receipt':('gpos_cauldron07_readback/GPOS_Cauldron01_LAB07_Receipt.json','a0c799f29552d4ebdea6a177d1b74fb68ac64b387181fdd194df75beb48cb499'),
 'field':('gpos_cauldron07_field_readback/GPOS_Cauldron01_LAB07_Field_Return_2026-11-28.md','ca00935fc9d279846094ea1646ab6ed490d3ffd33be17feb4a87eae400366b15'),
 'lab06':('gpos_cauldron06_readback/GPOS_Cauldron01_Foresight_LAB06.js','b657122dd03c9e376e19922ee15a326807b7769f4c2b62645dd67c874c657e6b'),
 'flypaper':('cauldron_ingredients/FLYPAPER_MISSION_CONTROL_WHEEEEE_INTEGRATION_2026-10-08.zip','cc8057e9af70e082be6eb4719c3b0ee2f497fcdb3d28b5135368f601c6c21de9'),
 'lab05':('gpos_cauldron05_readback/GPOS_Cauldron01_LAB05_Receipt.json','875dcba5b79e84fcc2f6c2d1c61836b94dfdeb4188cf613f176589a6d00225ea'),
 'atlas':('gpos_cauldron07_donors/GPOS_ATLAS_v0.1_WORKING_2026-09-10.md','ef65b5d72a9ac87acc58467f0e14d00a1d2fc8bac745bdd0221468fe82ad45ca'),
 'rr':('gpos_cauldron07_donors/GPOS_DeAgostini_Aviation_Encyclopedia_Investigation_Reuse_2026-11-02.md','f61485e2253f271a18587a3d1296ce10de1146726f489910f4cf25de3dc57daf')}
p={k:base/v[0] for k,v in paths.items()}
for k,v in paths.items():ck('pin '+k,sha(p[k].read_bytes())==v[1])
with tempfile.TemporaryDirectory() as t:
    dest=Path(t)/'replay'
    log=subprocess.check_output(['node',str(p['parent']),*[str(p[k]) for k in ('lab06','flypaper','lab05','atlas','rr')],str(dest)],text=True)
    raw=(dest/'GPOS_Cauldron01_LAB07_Receipt.json').read_bytes()
    ck('original LAB07 receipt exact replay',raw==p['parent_receipt'].read_bytes()); parent=json.loads(raw)
ck('field proposed cross-reference check','Check if other references in the same context show consistent color coding.' in p['field'].read_text())
# These are fictional report nodes with declared acquisition roots and material common dependencies.
def root(i,claim='BLUE',variant='A',rev=2,dep=None):return dict(kind='observation',variant=variant,rev=rev,claim=claim,parents=[],dependencies=[dep or 'sensor_'+str(i)])
def copy(src,claim='BLUE',variant='A',rev=2):return dict(kind='derived',variant=variant,rev=rev,claim=claim,parents=[src],dependencies=[])
def investigate(records,entries,*,coverage=True,budget=64,gate='normal',tamper=None):
    pins={k:digest(v) for k,v in records.items()}; seen={};unknown=[]; conflicts=[]; read=[]; rejected=[]; supports=[]
    def finish(verdict,ind=0,groups=()):return dict(verdict=verdict,declared_disjoint_group_count=ind,selected_groups=list(groups),read=read,unknown=unknown,conflicts=conflicts,rejected=rejected,supports=supports,authorization=False)
    if parent['gates'][gate]['result']!='READ_RESULT':return finish('ROUTE_HOLD')
    def visit(k,active):
        if k in active:unknown.append([k,'CYCLE']);return None
        if k in seen:return seen[k]
        if len(read)>=budget:unknown.append([k,'BUDGET']);return None
        read.append(k);r=records.get(k)
        if r is None:unknown.append([k,'MISSING']);seen[k]=None;return None
        if k==tamper:r={**r,'claim':'FORGED'}
        if digest(r)!=pins[k]:unknown.append([k,'DIGEST']);seen[k]=None;return None
        if r['variant']!='A' or r['rev']!=2:rejected.append([k,'CONTEXT']);seen[k]=None;return None
        if r['kind']=='observation' and not r['parents'] and r['dependencies']:
            result=({k},set(r['dependencies']),r['claim'])
        elif r['kind']=='derived' and r['parents']:
            children=[visit(j,active|{k}) for j in r['parents']]
            if any(x is None for x in children):result=None
            elif any(x[2]!=r['claim'] for x in children):conflicts.append([k,'LINEAGE_CLAIM_MISMATCH']);result=None
            else:result=(set().union(*(x[0] for x in children)),set(r['dependencies']).union(*(x[1] for x in children)),r['claim'])
        else:unknown.append([k,'UNSUPPORTED_LINEAGE']);result=None
        seen[k]=result;return result
    # A contradictory applicable report remains visible even if its provenance is unresolved.
    visible_claims=set()
    for k in dict.fromkeys(entries):
        v=visit(k,set());r=records.get(k)
        if r and k!=tamper and r['variant']=='A' and r['rev']==2 and k in read:visible_claims.add(r['claim'])
        if v:supports.append(dict(report=k,roots=sorted(v[0]),dependencies=sorted(v[1]),claim=v[2]))
    if len(visible_claims)>1:conflicts.append(['visible','CONTRADICTORY_CLAIMS'])
    # Count disjoint evidence groups, not number of reports; bounded fixture of at most 10 reports.
    if len(supports)>10:unknown.append(['reports','GROUP_LIMIT']);return finish('FOG_HOLD')
    best=()
    for n in range(1,len(supports)+1):
        for combo in itertools.combinations(supports,n):
            if all(not(set(a['roots'])&set(b['roots']) or set(a['dependencies'])&set(b['dependencies'])) for a,b in itertools.combinations(combo,2)):best=tuple(x['report'] for x in combo)
    if conflicts:return finish('CONTRADICTION_HOLD',len(best),best)
    if unknown or not coverage:return finish('FOG_HOLD',len(best),best)
    if len(best)>=2:return finish('MULTIPLE_DECLARED_GROUPS',len(best),best)
    return finish('INSUFFICIENT_INDEPENDENCE',len(best),best)
R={f'r{i}':root(i) for i in range(10)}; C={'r0':root(0),**{f'c{i}':copy('r0') for i in range(1,10)}}
cases=[]
def case(n,r,e,w,b,**opts):cases.append((n,r,e,w,b,opts))
case('ten_independent',R,list(R),'MULTIPLE_DECLARED_GROUPS',10)
case('one_plus_nine_parrots',C,list(C),'INSUFFICIENT_INDEPENDENCE',1)
case('chain_copies',{'r':root(0),'a':copy('r'),'b':copy('a')},['a','b'],'INSUFFICIENT_INDEPENDENCE',1)
case('shared_instrument',{'a':root(0,dep='gauge'),'b':root(1,dep='gauge')},['a','b'],'INSUFFICIENT_INDEPENDENCE',1)
case('two_families',{'a':root(0),'b':root(1),'c':copy('a'),'d':copy('b')},['a','b','c','d'],'MULTIPLE_DECLARED_GROUPS',2)
case('majority_conflict',{'a':root(0),'b':root(1,'AMBER'),**{f'c{i}':copy('a') for i in range(8)}},['a','b']+[f'c{i}' for i in range(8)],'CONTRADICTION_HOLD',2)
case('changed_copy',{'a':root(0),'b':copy('a','AMBER')},['a','b'],'CONTRADICTION_HOLD',1)
case('unknown_provenance',{'a':root(0),'b':copy('absent')},['a','b'],'FOG_HOLD',1)
case('cycle',{'a':copy('b'),'b':copy('a')},['a'],'FOG_HOLD',0)
case('same_report_repeated',{'a':root(0)},['a']*10,'INSUFFICIENT_INDEPENDENCE',1)
case('wrong_variant',{'a':root(0),'b':root(1,'AMBER','B')},['a','b'],'INSUFFICIENT_INDEPENDENCE',1)
case('stale_reference',{'a':root(0),'b':root(1,'AMBER',rev=1)},['a','b'],'INSUFFICIENT_INDEPENDENCE',1)
case('incomplete_coverage',R,['r0','r1'],'FOG_HOLD',2,coverage=False)
case('budget_exhausted',R,['r0','r1'],'FOG_HOLD',1,budget=1)
case('tamper',R,['r0','r1'],'FOG_HOLD',1,tamper='r1')
case('blocked_route',R,['r0','r1'],'ROUTE_HOLD',0,gate='external')
case('impostor',R,['r0','r1'],'ROUTE_HOLD',0,gate='impostor')
case('missing_dependency_declaration',{'a':root(0),'b':{**root(1),'dependencies':[]}},['a','b'],'FOG_HOLD',1)
case('overlapping_summary',{'a':root(0),'b':root(1),'c':{**copy('a'),'parents':['a','b']}},['a','b','c'],'MULTIPLE_DECLARED_GROUPS',2)
case('hidden_shared_origin',R,['r0','r1'],'MULTIPLE_DECLARED_GROUPS',2) # same visible data; latent dependence deliberately undisclosed
rows=[]
for n,r,e,w,b,o in cases:
    z=investigate(r,e,**o);ck(n+' decision',z['verdict']==w);ck(n+' groups',z['declared_disjoint_group_count']==b);ck(n+' bounded reads',len(z['read'])<=o.get('budget',64) and len(z['read'])==len(set(z['read'])));ck(n+' no authority',z['authorization'] is False)
    if w=='ROUTE_HOLD':ck(n+' no reads',not z['read'])
    rows.append(dict(name=n,records=r,entries=e,options=o,expected=w,**z))
# Reordering must not change verdict or group count, including overlap and contradictions.
for n,r,e,w,b,o in cases:
    if 'budget' not in o:
        z=investigate(r,list(reversed(e)),**o);ck(n+' reversed order', (z['verdict'],z['declared_disjoint_group_count'])==(w,b))
# Two possible real worlds have exactly the same visible reports. Undeclared dependencies are outside this detector.
worlds=[{'name':'independent','actual_dependencies':{'r0':'sensor_0','r1':'sensor_1'}},{'name':'concealed_common_origin','actual_dependencies':{'r0':'common','r1':'common'}}]
for world in worlds:
    world['visible_result']=investigate(R,['r0','r1'])['declared_disjoint_group_count']
    world['actual_distinct_dependency_count']=len(set(world['actual_dependencies'].values()))
ck('hidden dependency counterexample',worlds[0]['visible_result']==worlds[1]['visible_result']==2 and worlds[0]['actual_distinct_dependency_count']==2 and worlds[1]['actual_distinct_dependency_count']==1)
for k,v in paths.items():ck('unchanged '+k,sha(p[k].read_bytes())==v[1])
out.mkdir(exist_ok=False,parents=True);receipt=dict(scope='same-author synthetic lineage, declared dependencies only, no verified real independence, no Qwen call',pins=paths,parent_replay_sha256=sha(raw),parent_log=log,checks=checks,rows=rows,hidden_world_counterexample=worlds,authorization=False,final_invention=None)
(out/'GPOS_Cauldron01_LAB08_Receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(len(checks),'assertions',len(rows),'cases');print('\n'.join(f"{r['name']}: {r['verdict']} {r['declared_disjoint_group_count']}" for r in rows))
