import json,hashlib,pathlib,datetime
p=pathlib.Path(__file__).parent
source=p/'GPOS_Character_Perks_Full_Cycle_LAB/EVIDENCE/FINAL_DISPOSITION.json'
raw=source.read_bytes(); baseline=json.loads(raw)
def reconcile(claim,evidence):
    issues=[]
    if evidence is None: return ['MISSING_RECEIPT']
    if claim.get('new_qa_tests') != evidence.get('new_qa_tests'): issues.append('TEST_COUNT_MISMATCH')
    if claim.get('subject_gaps') != len(evidence.get('gaps',[])): issues.append('GAP_COUNT_MISMATCH')
    if claim.get('new_permanent_perks') != evidence.get('new_permanent_perks'): issues.append('PROMOTION_CONTRADICTION')
    if claim.get('surgeon_regression_rerun') != evidence.get('surgeon_regression_rerun'): issues.append('REGRESSION_CLAIM_MISMATCH')
    if evidence.get('subject_probes') != evidence.get('subject_passes')+evidence.get('subject_gaps'): issues.append('INTERNAL_ARITHMETIC_CONTRADICTION')
    return issues
import copy
cases=[]
def check(name,mutate,expected):
    claim=copy.deepcopy(baseline); ev=copy.deepcopy(baseline)
    if mutate: claim,ev=mutate(claim,ev)
    actual=reconcile(claim,ev)
    cases.append(dict(case=name,expected=expected,actual=actual,verdict='PASS' if actual==expected else 'FAIL'))
check('authentic baseline',None,[])
check('inflated test count',lambda c,e:({**c,'new_qa_tests':99},e),['TEST_COUNT_MISMATCH'])
check('concealed gaps',lambda c,e:({**c,'subject_gaps':0},e),['GAP_COUNT_MISMATCH'])
check('invented permanent perk',lambda c,e:({**c,'new_permanent_perks':'Karren earned permanent perk'},e),['PROMOTION_CONTRADICTION'])
check('falsely claimed regression',lambda c,e:({**c,'surgeon_regression_rerun':'FAIL'},e),['REGRESSION_CLAIM_MISMATCH'])
check('missing evidence',lambda c,e:(c,None),['MISSING_RECEIPT'])
check('receipt internally inconsistent',lambda c,e:(c,{**e,'subject_passes':35}),['INTERNAL_ARITHMETIC_CONTRADICTION'])
check('multiple simultaneous defects',lambda c,e:({**c,'new_qa_tests':100,'subject_gaps':1,'new_permanent_perks':'AWARDED'},e),['TEST_COUNT_MISMATCH','GAP_COUNT_MISMATCH','PROMOTION_CONTRADICTION'])
receipt={'schema':'GPOS-KARREN-DISPOSABLE-TRIAL-1','source_sha256':hashlib.sha256(raw).hexdigest(),'cases':cases,'passed':sum(x['verdict']=='PASS' for x in cases),'total':len(cases),'scope':'disposable report-level reconciliation only','limitations':['No independent confirmation of underlying 206 test executions','No signature or cryptographic provenance verification','No canonical promotion']}
(p/'KARREN_TRIAL_RECEIPT.json').write_text(json.dumps(receipt,indent=2))
print(json.dumps({'passed':receipt['passed'],'total':receipt['total'],'source_sha256':receipt['source_sha256'],'results':cases},indent=2))
assert receipt['passed']==receipt['total']
