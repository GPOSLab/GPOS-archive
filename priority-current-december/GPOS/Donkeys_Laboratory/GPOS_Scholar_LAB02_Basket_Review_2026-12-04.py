import hashlib,zipfile,json,itertools,sys,importlib.util,pathlib
p=pathlib.Path(__file__).parent
zpath=next(p.glob('*.zip')); before=hashlib.sha256(zpath.read_bytes()).hexdigest()
z=zipfile.ZipFile(zpath); assert z.testzip() is None
manifest=dict((name,h) for h,name in (line.split('  ',1) for line in z.read('SHA256SUMS').decode().splitlines()))
assert set(manifest)==set(z.namelist())-{'SHA256SUMS'}
assert all(hashlib.sha256(z.read(n)).hexdigest()==h for n,h in manifest.items())
assert manifest['parent/basket/planner.py']=='ef69276433151312a54285993d55e7e8f8fcbc60cfc6e1b4c83e6a40ea693ad0'
source=p/'planner.py'; source.write_bytes(z.read('parent/basket/planner.py'))
spec=importlib.util.spec_from_file_location('planner',source); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
r=json.loads(z.read('receipt02.json')); assert r['fixture_sha256']==manifest['cards.json'] and r['oracle_sha256']==manifest['oracle.json']
assert z.read('CURRENT_CANDIDATE.md')==next(p.glob('*.md')).read_bytes()
# Decision is only the next action on the reasoning qualification track, NOT release or database authorization.
names=['archive_verified','structured_gate_pass','matched_model_trials_complete','independent_scoring_complete','field_trial_closed']
weights=[1,1,3,2,2]; prices=[sum(w for i,w in enumerate(weights) if mask>>i&1) for mask in range(32)]
def classify(v):
 a,b,c,d,e=v
 if not a:return 'RECOVER_EVIDENCE'
 if not b:return 'REPAIR_LOCAL_GATE'
 if not c:return 'RUN_MATCHED_MODEL_TRIAL_WHEN_AVAILABLE'
 if not d:return 'OBTAIN_INDEPENDENT_SCORING'
 if not e:return 'CONTINUE_FIELD_TRIAL'
 return 'SUBMIT_FOR_OWNER_APPRAISAL'
worlds=list(itertools.product([False,True],repeat=5)); b=m.Basket(names,[(classify(v),v) for v in worlds],prices,mandatory=(0,))
results=[]
for v in worlds:
 o=b.execute(lambda j:v[j]); assert o['result']==classify(v) and o['release_authorized'] is False;results.append(o)
# use actual evidence reader; later probes unavailable, not fabricated
observed={0:True,1:r['checks_passed']==r['checks_total']==267 and r['execution_authorized'] is False,2:r['planned_natural_language_trials_run']==96}
def reader(j):
 if j not in observed: raise LookupError('not verified in this job')
 return observed[j]
actual=b.execute(reader);assert actual['result']=='RUN_MATCHED_MODEL_TRIAL_WHEN_AVAILABLE'
neg=[b.execute(reader,budget=0),b.execute(lambda j: 'unknown'),b.execute(lambda j: (_ for _ in ()).throw(RuntimeError('probe failure')))]
assert all(x['result']=='HOLD' and x['release_authorized'] is False for x in neg)
assert hashlib.sha256(zpath.read_bytes()).hexdigest()==before
out={'parent_sha256':before,'verified_manifest_members':len(manifest),'planner_sha256':manifest['parent/basket/planner.py'],'worlds':len(worlds),'worlds_passed':len(results),'negative_controls_passed':len(neg),'full_probe_count':len(worlds)*len(names),'adaptive_probe_count':sum(len(x['trace']) for x in results),'full_modeled_cost':len(worlds)*prices[-1],'adaptive_modeled_cost':sum(x['cost'] for x in results),'current_route':actual,'current_observed':{names[j]:v for j,v in observed.items()},'unverified_later_probes':[names[j] for j in range(5) if j not in observed],'negative_controls':neg,'all_routes':results,'limits':'Same-author finite decision catalog, illustrative costs, no model runs or independent scoring, no permanent release, no DB action. DB registration remains separate mandatory closure track.'}
(p/'basket_receipt.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k!='all_routes'},indent=2))
