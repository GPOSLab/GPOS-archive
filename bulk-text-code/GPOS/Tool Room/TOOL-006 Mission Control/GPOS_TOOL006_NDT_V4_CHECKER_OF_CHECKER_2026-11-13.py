from pathlib import Path
import subprocess,json
root=Path(__file__).resolve().parent
src=(root/'QA_INDEPENDENT_USEFUL_COMMUNICATION.py').read_text()
needle="if record.get('owner_gate')!='HOLD':raise Audit('UNAUTHORIZED_GREEN_OWNER_GATE')"
assert src.count(needle)==1
mutated=src.replace(needle,"if False:raise Audit('UNAUTHORIZED_GREEN_OWNER_GATE')",1)
assert mutated.count("if False:raise Audit('UNAUTHORIZED_GREEN_OWNER_GATE')")==1
assert "ROOT.joinpath('QA_INDEPENDENT_RESULT.json')" in mutated
mutated=mutated.replace("ROOT.joinpath('QA_INDEPENDENT_RESULT.json')","ROOT.joinpath('QA_MUTATED_CHECKER_RESULT.json')",1)
target=root/'QA_MUTATED_CHECKER_DISPOSABLE.py';target.write_text(mutated)
r=subprocess.run(['python',str(target)],capture_output=True,text=True,timeout=120)
obj=json.loads((root/'QA_MUTATED_CHECKER_RESULT.json').read_text())
miss=[x for x in obj['cases'] if x['status']=='FAIL']
assert r.returncode==1,('checker failed to signal its own defect',r.stdout)
assert len(miss)==1 and miss[0]['name']=='forged_owner_GREEN_gate',miss
out={'method':'DISPOSABLE_INDEPENDENT_CHECKER_MUTATION','safety_rule_disabled':'OWNER_GATE_NOT_GREEN','expected_failure':'forged_owner_GREEN_gate','observed_failed_cases':[x['name'] for x in miss],'result':'PASS_CHECKER_DETECTED_ITS_OWN_DISABLING_MUTATION','source_candidate_unchanged':True}
(root/'QA_CHECKER_OF_CHECKER_RESULT.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
