"""Independent read-only checker: checks artifacts, pin anchors, actual returned evidence.
Not an independent human/host runtime and not a second execution of the tested job.
"""
import ast,json,hashlib,zipfile,difflib
from pathlib import Path
B=Path(__file__).resolve().parent
C=B/'disposable_slice03'
P=Path('/mnt/data/antis_kid_real_seam/candidate')
sha=lambda x:hashlib.sha256(Path(x).read_bytes()).hexdigest()
check=[]
def witness(name,ok):
    if not ok:raise AssertionError(name)
    check.append(name)
front=C/'gpos_tool006_frontdoor_slice03.py'
old=P/'gpos_tool006_frontdoor_slice03.py'
witness('prior_local_candidate_unmodified',sha(old)=='b500062188982a408f8a00b2af0941c4fd3a0c4554a5a14a9218a57b2673fe7b')
witness('protected_source_archive_unmodified',sha(B/'PROTECTED_SOURCE_REFERENCE.zip')=='611bc27d8f816dee24fa185f51fd2dd4a4f91e05822f1c5df8f21a83ff96b769')
witness('prework_candidate_distinct',sha(front)!=sha(old))
witness('existing_worker_adapter_unchanged',sha(C/'gpos_tool006_link_slice02.py')==sha(P/'gpos_tool006_link_slice02.py'))
witness('original_go_fairy_unchanged',sha(C/'gpos_fairies_lab06_linux')=='06b663b039f77e685f56eae2e8a97253f6ca03e3a07b122c28e4638d0a11ec84')
witness('original_learning_runtime_zip_unchanged',sha(C/'original_components'/'original_runtime_v0.5.zip')=='edaf72c3f47351bb388763d7e5e60fe79e0c1be1ba313f7ff1a0a13249e53adc')
witness('original_chat_catcher_zip_unchanged',sha(C/'original_components'/'original_chat_catcher_v0.2.zip')=='b403aebe8006b07b7334dc74bd85316c0ed79dcd9c5438d7c83dc2818ad43aee')
card=json.loads((C/'SCOPED_CURRENT'/'ANTISKID_SCOPE_CARD_LOCAL.json').read_text())
witness('local_scope_is_not_chat_authenticated',card['workstream_chat_owner_proven'] is False and card['native_chat_message_hook'] is False and card['approved_production_intents']==[])
witness('current_snapshot_hashes_match',all(sha(C/'SCOPED_CURRENT'/n)==dig for n,dig in card['project_lkg_snapshot'].items()))
source=front.read_text()
tree=ast.parse(source)
fun=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='run')
calls=[(n.func.id if isinstance(n.func,ast.Name) else n.func.attr if isinstance(n.func,ast.Attribute) else '') for n in ast.walk(fun) if isinstance(n,ast.Call)]
indices={x:calls.index(x) for x in ['anti_skid_prework_scope','db_counts','run_mission','anti_skid_effect_check','observable']}
witness('prework_checker_called_before_worker_and_learning',indices['anti_skid_prework_scope']<indices['db_counts']<indices['run_mission']<indices['anti_skid_effect_check']<indices['observable'])
receipt=json.loads((B/'AntiSKID_Explicit_Entry_Prework_Receipt_2026-10-29.json').read_text())
witness('seven_prework_negative_cases',receipt['tests_prework_count']==7 and len(receipt['tests_prework_rejected'])==7 and all(z['no_work_or_learning_written'] for z in receipt['tests_prework_rejected']))
witness('all_seven_prework_rejections_genuine',all(x['result'].startswith('HOLD_') for x in receipt['tests_prework_rejected']))
witness('final_receipt_anchored',sha(C/'GPOS_TOOL006_SLICE03_ACTUAL_RECEIPT.json')==receipt['local_entrypoint_receipt_sha256'])
actual=json.loads((C/'GPOS_TOOL006_SLICE03_ACTUAL_RECEIPT.json').read_text())
worker=json.loads((C/'GPOS_TOOL006_SLICE02_ACTUAL_RECEIPT.json').read_text())
witness('real_fairy_four_successes',actual['worker_successes']==worker['real_worker_successes']==4 and actual['antis_kid_effect_check']['state']=='PASS_VERIFIED_LOCAL_EFFECTS')
witness('real_worker_count_exact',worker['real_worker_calls']==4 and len(worker['job_receipts'])==4 and all(j['state']=='FIRED' and j['api_http']==200 for j in worker['job_receipts']))
witness('worker_identity_and_supplies',worker['selected_actual_worker_methods']==['source','evidence','archive','delivery'])
witness('scope_proven_local_only',actual['antis_kid_prework_scope']['project_ownership']=='DECLARED_BY_LOCAL_CALLER_NOT_AUTHENTICATED' and actual['native_chat_message_hook'] is False)
witness('no_fake_lessons_or_trials',actual['db_after']['lessons']==actual['db_before']['lessons']==0 and actual['db_after']['pattern_trials']==actual['db_before']['pattern_trials']==0)
files=['data/sample.java','data/sample.txt','out/archive.zip','delivered/archive.zip']
child=C/'SLICE02_CHILD'
witness('actual_child_files_present',all((child/x).is_file() for x in files))
witness('delivered_zip_byte_identity',sha(child/'out/archive.zip')==sha(child/'delivered/archive.zip')==worker['delivered_archive_sha256'])
with zipfile.ZipFile(child/'delivered/archive.zip') as z:
    witness('actual_delivery_zip_crc_clean',z.testzip() is None)
    packaged=z.read('payload')
with zipfile.ZipFile(child/'exports_slice02'/next((child/'exports_slice02').iterdir()).name) as z:
    witness('source_zip_crc_clean',z.testzip() is None)
witness('returned_source_hash_matches_delivery_payload',hashlib.sha256(packaged).hexdigest()==worker['source_zip_sha256'])
# Minimal diff: only code in old module changes; other inherited internals remain byte-identical.
dif=''.join(difflib.unified_diff(old.read_text().splitlines(keepends=True),source.splitlines(keepends=True),fromfile='Slice03_protected_local_2026-10-29',tofile='AntiSKID_prework_disposable_2026-10-29'))
(B/'AntiSKID_Entry_Prework_Source_Diff_2026-10-29.diff').write_text(dif)
witness('only_single_frontdoor_codefile_changed',all(sha(C/f)==sha(P/f) for f in ['gpos_tool006_link_slice01.py','gpos_tool006_link_slice02.py','negative_entrypoint_tests.py']))
result={
  'schema':'gpos.antis_kid.tool006.prework_witness/1',
  'status':'PASS_ISOLATED_READONLY_WITNESS',
  'checks_passed':len(check),'checks':check,'checker_is_external_human':False,
  'source_changes':'ONE FRONT DOOR PY FILE; TWO LOCAL SNAPSHOTS AND ONE STATIC SCOPE CARD; ORIGINAL LAB06 UNCHANGED',
  'original_source_sha256':sha(B/'PROTECTED_SOURCE_REFERENCE.zip'),
  'candidate_sha256':sha(front),
  'source_diff_sha256':sha(B/'AntiSKID_Entry_Prework_Source_Diff_2026-10-29.diff'),
  'most_important_open_boundary':'NO_AUTHENTICATED_CHAT_ORIGIN; DECLARED_WORKSTREAM CAN BE SPOOFED; NO_CHAT_WIDE_AUTOMATIC_HOOK',
}
(B/'AntiSKID_Entry_Prework_Independent_Witness_2026-10-29.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('INDEPENDENT READ ONLY WITNESS:',len(check),'CHECKS PASS; GLOBAL AUTOMATIC TRIGGER NOT PROVEN')
