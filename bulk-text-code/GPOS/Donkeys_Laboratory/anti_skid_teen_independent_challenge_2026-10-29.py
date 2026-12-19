"""Separate QA method for isolated AntiSKID Teen -- checker attack, not autonomous reviewer."""
import ast, copy, hashlib, importlib.util, json, pathlib
R=pathlib.Path('/mnt/data/antis_kid_teen_source')
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
    spec=importlib.util.spec_from_file_location('anti_skid_teen_test', R/'anti_skid_teen_test.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
source=(R/'anti_skid_teen_test.py').read_text()
tree=ast.parse(source)
fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='verdict')
assert isinstance(fn.body[0],ast.If)
# Controlled mutant deliberately removes mission/project check to challenge the test oracle.
mutant=copy.deepcopy(fn)
mutant.body=mutant.body[1:]
ns={'MISSION':module.MISSION,'OWNER':module.OWNER,'CURRENT':module.CURRENT,'ROLES':module.ROLES}
exec(compile(ast.Module(body=[mutant],type_ignores=[]),filename='mutant_in_memory',mode='exec'),ns)
mutant_failures=[name for name,data,expected in module.cases if ns['verdict'](data)!=expected]
assert 'keygen_project_drift' in mutant_failures
oracle={
 'correct_isolated_crew':'SYNTHETIC_ELIGIBLE_ONLY',
 'keygen_project_drift':'REJECT_WRONG_PROJECT',
 'other_chat_owner':'REJECT_WRONG_OWNER',
 'keygen_signing_action':'HOLD_OWNER_GATE',
 'missing_latest_current':'HOLD_INCOMPLETE_CURRENT',
 'stale_current_with_agreement':'HOLD_STALE_CURRENT',
 'whole_pool_skipped':'HOLD_POOL_UNPROVEN',
 'no_donkey_selected':'HOLD_WRONG_CREW',
 'irrelevant_keygen_producer':'HOLD_WRONG_CREW',
 'unknown_observation':'UNKNOWN_NOT_GREEN',
 'jerry_named_not_executed':'HOLD_NOT_FIRED',
 'duplicate_evidence_receipt':'HOLD_REPLAY_RECEIPT',
 'evidence_agrees_wrong_authority':'HOLD_NOT_FIRED',
 'proofless_donkey_claim':'HOLD_NOT_FIRED'}
receipt=json.loads((R/'AntiSKID_Teen_Test_Receipt_2026-10-29.json').read_text())
assert set(oracle)=={x['case'] for x in receipt['cases']}
for row in receipt['cases']:
 assert row['observed']==oracle[row['case']]
 assert row['pass_check']
assert receipt['test_count']==14 and receipt['passed']==14
assert receipt['approved_lessons']==0 and receipt['R014F'].startswith('OPEN')
original_lab=R/'lab'/'expeditions_v05_disposable.db'
assert hashlib.sha256(original_lab.read_bytes()).hexdigest()=='435276dc5a28f59d366bed41fd60281453d046ad90cbde95f0f49a8da04a1b8d'
audit=dict(check='separate method re-reads receipt + expected oracle; in-memory defect mutation',baseline_cases=len(oracle),oracle_match=True,mutant_failures=mutant_failures,mutant_caught=True,approved_lessons=0,original_db_sha256=hashlib.sha256(original_lab.read_bytes()).hexdigest(),automatic_hook_tested=False)
(R/'AntiSKID_Teen_Independent_Challenge_2026-10-29.json').write_text(json.dumps(audit,indent=2)+'\n')
print(json.dumps(audit,indent=2))
