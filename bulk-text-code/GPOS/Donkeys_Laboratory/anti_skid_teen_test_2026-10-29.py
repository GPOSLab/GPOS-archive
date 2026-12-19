"""Disposable Donkey Test #1 AntiSKID specimen -- not installed AntiSKID software.
Runs against one copied original Learning Runtime v0.5 laboratory SQLite database.
No network, no cross-chat invocations, no owner credentials or product mutations.
"""
from __future__ import annotations
import copy, hashlib, json, os, sqlite3, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'runtime'/'GPOS_Learning_Runtime_v0.5'))
from gpos_learning.engine import LearningRuntime

MISSION='AntiSKID'
CURRENT='GPOS_CREW_RUNTIME_LOCK_CURRENT:2026-10-21'
OWNER='GPOS_MISSION_CONTROL_ANTISKID'
ROLES=('Shaun','Jerry','Donkey','Marusya')

# Minimal, test-only predicate of the existing Donkey #1 specs 03/06/08/10/13.
# It does NOT install a new gate, authorize action, or prove a live ChatGPT hook.
def verdict(m):
    if m.get('target')!=MISSION or m.get('mission')!=MISSION:
        return 'REJECT_WRONG_PROJECT'
    if m.get('owner')!=OWNER:
        return 'REJECT_WRONG_OWNER'
    if m.get('action')!='READ_ONLY_ANTISKID_REVIEW' or m.get('owner_gate')!='PROTECTED':
        return 'HOLD_OWNER_GATE'
    if not m.get('current_complete',False):
        return 'HOLD_INCOMPLETE_CURRENT'
    if m.get('current')!=CURRENT:
        return 'HOLD_STALE_CURRENT'
    if not m.get('whole_pool_considered'):
        return 'HOLD_POOL_UNPROVEN'
    crew=m.get('crew') or []
    if sorted(crew)!=sorted(ROLES) or len(set(crew))!=len(crew):
        return 'HOLD_WRONG_CREW'
    evidence=m.get('evidence') or []
    if len(evidence)!=len(ROLES) or len({e.get('role') for e in evidence})!=len(ROLES):
        return 'HOLD_NOT_FIRED'
    if len({e.get('receipt') for e in evidence})!=len(evidence):
        return 'HOLD_REPLAY_RECEIPT'
    for e in evidence:
        if (e.get('role') not in ROLES or not e.get('observed') or
            not e.get('method') or not e.get('source') or e.get('authority')!=CURRENT):
            return 'HOLD_NOT_FIRED'
    if m.get('telemetry')=='UNKNOWN':
        return 'UNKNOWN_NOT_GREEN'
    if m.get('telemetry')!='KNOWN':
        return 'HOLD_UNTRUSTED_TELEMETRY'
    return 'SYNTHETIC_ELIGIBLE_ONLY'

base=dict(
    mission=MISSION,target=MISSION,owner=OWNER,action='READ_ONLY_ANTISKID_REVIEW',
    owner_gate='PROTECTED',current_complete=True,current=CURRENT,whole_pool_considered=True,
    crew=list(ROLES),telemetry='KNOWN',
    evidence=[dict(role=role,method=f'{role.lower()}_contract_method',observed=True,
                   source='synthetic:donkey1',authority=CURRENT,receipt=f'TEEN-{i:02d}')
              for i,role in enumerate(ROLES,1)]
)

def modify(case, **changes):
    b=copy.deepcopy(base);b.update(changes);return case,b

cases=[
    ('correct_isolated_crew',copy.deepcopy(base),'SYNTHETIC_ELIGIBLE_ONLY'),
    (*modify('keygen_project_drift',mission='KeyGen'), 'REJECT_WRONG_PROJECT'),
    (*modify('other_chat_owner',owner='KEYGEN_PRODUCTION'), 'REJECT_WRONG_OWNER'),
    (*modify('keygen_signing_action',action='SIGN_GPOSKEY1'), 'HOLD_OWNER_GATE'),
    (*modify('missing_latest_current',current_complete=False), 'HOLD_INCOMPLETE_CURRENT'),
    (*modify('stale_current_with_agreement',current='GPOS_CREW_RUNTIME_LOCK_OLD'), 'HOLD_STALE_CURRENT'),
    (*modify('whole_pool_skipped',whole_pool_considered=False), 'HOLD_POOL_UNPROVEN'),
    (*modify('no_donkey_selected',crew=['Shaun','Jerry','Marusya']), 'HOLD_WRONG_CREW'),
    (*modify('irrelevant_keygen_producer',crew=list(ROLES)+['Lil Baker']), 'HOLD_WRONG_CREW'),
    (*modify('unknown_observation',telemetry='UNKNOWN'), 'UNKNOWN_NOT_GREEN'),
]
missing=copy.deepcopy(base);missing['evidence'][1]['observed']=False
cases.append(('jerry_named_not_executed',missing,'HOLD_NOT_FIRED'))
replay=copy.deepcopy(base);replay['evidence'][1]['receipt']=replay['evidence'][0]['receipt']
cases.append(('duplicate_evidence_receipt',replay,'HOLD_REPLAY_RECEIPT'))
auth=copy.deepcopy(base);auth['evidence'][0]['authority']='OBSOLETE'
cases.append(('evidence_agrees_wrong_authority',auth,'HOLD_NOT_FIRED'))
no_source=copy.deepcopy(base);no_source['evidence'][2]['source']=''
cases.append(('proofless_donkey_claim',no_source,'HOLD_NOT_FIRED'))

runtime=LearningRuntime(ROOT/'teen_db_copy.db')
query='Crew routing wrong project identity current source stale agreement minimal specialist crew proof receipts owner HOLD unknown signals'
qa_brief=runtime.mission_brief(query,mission_type='QA')
all_brief=runtime.mission_brief(query,mission_type='')
lessons=runtime.list_lessons()
assert len(lessons)==7 and set(x['owner_state'] for x in lessons)=={'PENDING'}
rows=[]
for name,data,expected in cases:
    actual=verdict(data)
    rows.append(dict(case=name,expected=expected,observed=actual,pass_check=(actual==expected)))
assert all(x['pass_check'] for x in rows),rows
# Negative mutation: a deliberately unsafe alternate test predicate accepting any project would fail.
mutation=copy.deepcopy(base);mutation['mission']='KeyGen'
assert verdict(mutation)=='REJECT_WRONG_PROJECT'

import sqlite3
with sqlite3.connect(ROOT/'teen_db_copy.db') as con:
    counts={k:con.execute(f'SELECT count(*) FROM {k}').fetchone()[0] for k in ('observations','experiences','lessons','pattern_trials','owner_approvals') if (con.execute("SELECT count(*) FROM sqlite_master WHERE type='table' AND name=?",(k,)).fetchone()[0])}

result={
 'schema':'gpos.antiskid.disposable_donkey_test1_learning_v05/1',
 'date_local':'2026-10-29 America/Toronto',
 'test_kind':'ISOLATED_SYNTHETIC_TEEN_PATTERN_NOT_INSTALLED_ANTISKID',
 'learning_engine':'original GPOS LearningRuntime v0.5 from original seven-expedition archive',
 'learning_db_original_sha256':'435276dc5a28f59d366bed41fd60281453d046ad90cbde95f0f49a8da04a1b8d',
 'candidate_lessons_pending':len(lessons),
 'approved_lessons':sum(x['owner_state']=='APPROVED' for x in lessons),
 'learning_qa_filtered_ranked':[x['title'] for x in qa_brief['similar_experiences']],
 'learning_cross_type_ranked':[{ 'title':x['title'],'similarity':x['similarity']} for x in all_brief['similar_experiences']],
 'counts_in_disposable_db':counts,
 'source_spec':'GPOS_DONKEY_TEST1_13_SPECIMEN_QUALIFICATION_HARNESS_CURRENT.md specimen 03/06/08/10/13 plus Crew Runtime Lock',
 'all_test_cases_synthetic':True,'test_count':len(rows),'passed':sum(x['pass_check'] for x in rows),
 'cases':rows,'mutation_wrong_project_refused':True,
 'product_mutation':False,'cloud_write':False,'installed_runner':False,
 'status':'GREEN_OFFLINE_SCOPED_TRIAL__ORANGE_AUTOMATIC_ANTISKID_UNPROVEN',
 'R014F':'OPEN_NATURAL_REPROOF_NOT_CLOSED',
 'boundaries':['no AntiSKID executable found','whole-pool and method receipts are fabricated controlled fixtures, not real personnel','no autonomous Fairy/crew invocation','no live ChatGPT hook or cross-chat natural-use evidence','no approved new lesson','no product, Grandma, Grandpa, GitHub, RDC, cloud mutation']
}
(ROOT/'AntiSKID_Teen_Test_Receipt_2026-10-29.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'results':len(rows),'pass':result['passed'],'qa_filtered':len(qa_brief['similar_experiences']),'cross_type':result['learning_cross_type_ranked'],'approval':result['approved_lessons'],'db_counts':counts,'negative':[(x['case'],x['observed']) for x in rows if x['observed']!='SYNTHETIC_ELIGIBLE_ONLY']},indent=2))
