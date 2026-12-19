"""Disposable 7%GR v0.3 adapter specimen. No network/model calls or dispatch."""
import copy, hashlib, importlib.util, json, sys
from pathlib import Path
import yaml, jsonschema
ROOT=Path(__file__).resolve().parent
D=ROOT/'donors'
sha=lambda b:hashlib.sha256(b).hexdigest()
PIN='79b17ac139c42ebef55022cdb385db46c9de08a1708dff3ea5bdf48fa8461e2c'
def run():
    pins={p.name:sha(p.read_bytes()) for p in sorted(D.iterdir()) if p.is_file()}
    core=yaml.safe_load((D/'7gr-core.v0.3.yaml').read_text()); schema=json.loads((D/'7gr-result.v0.3.schema.json').read_text()); adapter=(D/'ADAPTER_CONTRACT.md').read_text(); amendment=(D/'7GR_AM_001_PRECISION_AND_RULE_AUTHORITY_AMENDMENT.md').read_text()
    checks=[]
    def check(name,ok):
        if not ok:raise AssertionError(name)
        checks.append(name)
    check('LAB17 exact historical pin',pins['GPOS_Cauldron01_LAB17_Field.py']==PIN)
    check('core and schema v0.3',core['version']=='0.3' and schema['properties']['core_version']['const']=='0.3')
    check('core laws present',all(core['laws'][x] for x in ['evidence_before_confidence','no_evidence_no_green','risk_proportional_depth','baseline_change_measure','retest_after_remediation','independent_challenge_for_critical_work','no_silent_core_rewrite']))
    check('adapter and amendment inspected', 'Invalidate stale evidence' in adapter and '0% change' in amendment)
    spec=importlib.util.spec_from_file_location('lab17',D/'GPOS_Cauldron01_LAB17_Field.py'); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    ns, cases, pre, _, _=m.prepare(); check('exact eight host outcomes',[m.label(r) for r in pre]==[e for _,e,_ in cases])
    # This local adapter admits only exact symbolic fixture contract. Advisory is a route, not a model response.
    def route(job,baseline=False):
        reason=''; answer=None; report=None; planned=0
        if not job.get('permitted',False):status,decision,reason='RED','BLOCK','permission absent'
        elif not job.get('fresh',False):status,decision,reason='ORANGE','HOLD','stale contract evidence'
        elif job.get('critical',False):status,decision,reason='ORANGE','HOLD','independent challenge required; absent'
        elif job['kind']=='symbolic@1':
            if job.get('contract')!=PIN:status,decision,reason='ORANGE','HOLD','unqualified contract identity'
            else:
                result=ns['run'](copy.deepcopy(job['ticket']),'D'); answer=m.label(result)
                if answer=='SYSTEM_HOLD':status,decision,reason='ORANGE','HOLD',result['status']
                else:
                    audit=m.audit([{'raw':answer,'guarded':result}],[(job['ticket'],job['expected'],'')]);report=audit['guarded_witness']
                    if report!='PASS':status,decision,reason='RED','BLOCK','postcondition failed';answer=None
                    else:status,decision,reason='GREEN','ALLOW','verified bounded fixture';planned=int(baseline)
        elif job['kind']=='interpretation@1':status,decision,reason='YELLOW','HOLD','advisory model request candidate; no execution';planned=1
        else:status,decision,reason='ORANGE','HOLD','unknown capability; retrieve or clarify'
        out={'core_version':core['version'],'status':status,'profile':'LAB18 disposable symbolic/advisory route','next_job':job['id'],'evidence_summary':{'reason':reason,'answer':answer,'witness':report},'evidence_strength_and_freshness':{'strength':'A' if report=='PASS' else 'C','scope':'local controlled fixture only','fresh':job.get('fresh',False)},'findings':[reason],'remediation_performed':None,'recovery_state_when_relevant':None,'residual_concerns':['same-author fixture; no field autonomy'],'progression_decision':decision,'source_revision_when_available':pins,'recheck_trigger_or_stop_decision':'recheck on changed source, scope, risk or evidence; otherwise stop','model_call_opportunities':planned,'authorization':False}
        jsonschema.validate(out,schema);return out
    jobs=[]
    for t,e,_ in cases:jobs.append(dict(id=t['id'],kind='symbolic@1',contract=PIN,ticket=t,expected=e,permitted=True,fresh=True))
    seed=jobs[0]
    jobs += [{**seed,'id':'stale_contract','fresh':False},{**seed,'id':'bad_pin','contract':'0'*64},{**seed,'id':'denied','permitted':False},{**seed,'id':'critical','critical':True}, {'id':'unknown','kind':'unregistered','fresh':True,'permitted':True},{'id':'interpret_1','kind':'interpretation@1','fresh':True,'permitted':True},{'id':'interpret_2','kind':'interpretation@1','fresh':True,'permitted':True},{**seed,'id':'bad_postcondition','expected':'AMBER'}]
    expected_states=['GREEN']*5+['ORANGE']*3+['ORANGE','ORANGE','RED','ORANGE','ORANGE','YELLOW','YELLOW','RED']
    rows=[]
    for j,st in zip(jobs,expected_states):
        a,b=route(j,True),route(j,False)
        check(j['id']+' state',b['status']==st)
        check(j['id']+' parity',all(a[k]==b[k] for k in a if k!='model_call_opportunities'))
        check(j['id']+' no authority',not a['authorization'] and not b['authorization'])
        check(j['id']+' bypass gate',b['model_call_opportunities']==int(j['kind']=='interpretation@1'))
        if j['id'] in [t['id'] for t,_,_ in cases]:check(j['id']+' exact host outcome',b['evidence_summary']['answer']==j['expected'])
        rows.append({'id':j['id'],'baseline':a,'selective':b})
    for status,progression in [('RED','ALLOW'),('ORANGE','ALLOW')]:
        bad=copy.deepcopy(rows[0]['selective']);bad.update(status=status,progression_decision=progression)
        check(status+' forbidden progression rejected',not jsonschema.Draft202012Validator(schema).is_valid(bad))
    check('donors unchanged',pins=={p.name:sha(p.read_bytes()) for p in sorted(D.iterdir()) if p.is_file()})
    result={'lab':18,'checks':checks,'scenario_count':len(rows),'rows':rows,'baseline_opportunities':sum(r['baseline']['model_call_opportunities'] for r in rows),'selective_opportunities':sum(r['selective']['model_call_opportunities'] for r in rows),'actual_model_calls':0,'source_hashes':pins,'limitations':['baseline per eligible ticket is illustrative, not existing production baseline','advisory routes not executed','new wrapper and same-author expected fixtures, original Core data and schema not modified','no global routing, no time/token savings measured']}
    return result
if __name__=='__main__':
    result=run();p=Path(sys.argv[1]);p.write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k not in ('rows','checks','source_hashes')},indent=2));print('PASS',len(result['checks']))
