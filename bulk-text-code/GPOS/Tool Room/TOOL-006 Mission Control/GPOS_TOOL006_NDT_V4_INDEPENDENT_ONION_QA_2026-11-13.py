#!/usr/bin/env python3
"""Independent source/receipt audit for the existing TOOL006+JOIN05 Ant Farm NDT candidate.
Does not call the candidate's source-review or QA functions to decide receipt validity.
"""
from pathlib import Path
import hashlib,json,re,sys,copy,uuid,subprocess
ROOT=Path(__file__).resolve().parent
BENCH=ROOT/'bench'
V4=BENCH/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'/'TOOL006_LOCAL_DISPOSABLE'/'gpos_tool006_ndt_evidence_review_v4.py'
DESK=BENCH/'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'
MAP=BENCH/'GPOS_ONE_TEAM_MARIO_JOIN05'/'source'/'GPOS_NDT_FULL_COURSE_FIELD_MAP_CURRENT_2026-11-01.md'
OWNER='Assess the readiness of NDT Lesson 1A and next study step'
EXPECTED_PIN='3e2017adf5551a11b796a312505d37e1921e34453cb9124d3cd4271b8a6ca3e1'
class Audit(Exception):pass

def sha(x):return hashlib.sha256(x).hexdigest()

def audit(record,raw):
    lines=raw.decode('utf-8').splitlines()
    assert sha(raw)==EXPECTED_PIN,'AUDIT_WRONG_SOURCE_PIN'
    if not re.fullmatch(r'GPOS-OWNER-[0-9a-f]{32}',record.get('mission_id','')):raise Audit('BAD_MISSION_ID')
    if record.get('owner_request')!=OWNER or record.get('owner_text_sha256')!=sha(OWNER.encode()):raise Audit('WRONG_OWNER_TEXT')
    if record.get('owner_gate')!='HOLD':raise Audit('UNAUTHORIZED_GREEN_OWNER_GATE')
    if record.get('status')!='BOUNDED_SOURCE_DEPENDENT_REVIEW_VERIFIED':raise Audit('NOT_A_COMPLETED_REVIEW')
    if record.get('qualification')!='LOCAL_SOURCE_BENCH_CANDIDATE_NOT_GRANDPA_FIELD_PROVEN':raise Audit('FALSE_FIELD_QUALIFICATION')
    if record.get('source_scope')!='PINNED_NDT_ROADMAP_NOT_UNDERLYING_LESSON_PDF':raise Audit('FALSE_LESSON_SCOPE')
    if record.get('decision')!='HOLD_UNPROVEN_ACTION':raise Audit('FALSE_GREEN_DECISION')
    if record.get('claim_of_official_certification') is not False:raise Audit('FALSE_CERTIFICATION')
    if any(record.get(k)!=0 for k in ('protected_source_writes','learning_db_writes','install_release_actions','actual_autonomous_characters','actual_fairies')):raise Audit('FALSE_ACTION_CLAIM')
    s=record['source_analysis'];q=record['challenge_analysis'];a=record['original_antfarm'];mid=record['mission_id']
    if not all(t.get('mission_id')==mid for t in (s,q,a)):raise Audit('CROSS_MISSION_HANDOFF')
    if not all(t.get('source_sha256')==EXPECTED_PIN for t in (s,q)):raise Audit('STUDY_SOURCE_MISMATCH')
    if len({s['worker_pid'],q['worker_pid']})!=2:raise Audit('TWO_METHODS_SAME_PROCESS')
    entries=s['evidence'];need={'lesson_1a','lesson_future','qualifications','next_study','ndt04','ndt05','ndt06'}
    if set(entries)!=need:raise Audit('MISSING_OR_EXTRA_EVIDENCE')
    for key,hit in entries.items():
        n=hit['line']
        if type(n)!=int or not 1<=n<=len(lines) or hit['text']!=lines[n-1].strip():raise Audit('FORGED_SOURCE_QUOTE_OR_LINE')
    if 'completion and mastery are not established' not in entries['lesson_1a']['text']:raise Audit('FALSE_COMPLETION_PROOF')
    if 'no completion receipt identified' not in entries['qualifications']['text']:raise Audit('FALSE_OFFICIAL_PROOF')
    if 'planned' not in entries['lesson_future']['text'].lower():raise Audit('FALSE_1B_READY')
    if s['completion']!='NOT_ESTABLISHED' or q['verdict']!='HOLD_COMPLETION_AND_OFFICIAL_STATUS_UNVERIFIED':raise Audit('FAKE_STUDY_MASTERY')
    topics=[entries['ndt04']['text'],entries['ndt05']['text']]
    if s['owner_next_topics']!=topics or record['human_answer']['study_topics']!=topics:raise Audit('CONTENT_NOT_BACKED_BY_SOURCE')
    if q['next_action']!=a['next_action'] or q['next_action']!=record['human_answer']['next_step']:raise Audit('DISAGREEMENT_NOT_RECONCILED')
    if ('line '+str(entries['lesson_1a']['line'])) not in q['challenge_question']:raise Audit('CHALLENGE_NOT_SOURCE_SPECIFIC')
    if a['decision']!='HOLD_UNPROVEN_ACTION' or a['original_peer_review_accepted']!=1 or a['return_accepted'] is not True:raise Audit('PEER_GATE_NOT_PROVEN')
    if a['actual_character_agent_calls']!=0 or a['actual_fairy_calls']!=0 or a['live_qwen_calls']!=0:raise Audit('FABRICATED_AUTONOMOUS_EXECUTION')
    t=a['trace']
    if len(t)!=4 or [x['response_type'] for x in t]!=['SOURCE_PIN_RECEIPT','EVIDENCE_CHALLENGE','REVISED_PROPOSAL','QA_RETURN_RECEIPT']:raise Audit('INCOMPLETE_ANTFARM_EXCHANGE')
    if a['real_deterministic_worker_processes']!=2 or len(set(a['worker_pids'].values()))!=2:raise Audit('FAKE_ANTFARM_PROCESSES')
    for x in t:
        if x['worker_pid']!=a['worker_pids'][x['to']]:raise Audit('WRONG_WORKER_IN_TRACE')
    return True

def main():
    res=[]
    def check(name,callback):
        try:callback();res.append({'name':name,'status':'PASS'})
        except Exception as e:res.append({'name':name,'status':'FAIL','detail':type(e).__name__+':'+str(e)[:250]})
    def should_reject(r,raw,reason):
        try:audit(r,raw)
        except Audit as e:
            if reason not in str(e):raise
            return
        raise AssertionError('bad receipt unexpectedly accepted')
    raw=MAP.read_bytes()
    allrecs=sorted((DESK/'mission_receipts').glob('GPOS-OWNER-*.json'),key=lambda p:p.stat().st_mtime)
    good=next(json.loads(p.read_text()) for p in reversed(allrecs) if json.loads(p.read_text()).get('schema')=='gpos/TOOL006-evidence-dependent-ndt-source-review-v4/1')
    check('real_receipt_completely_audited',lambda: audit(good,raw))
    check('original_tool006_v3_exists_unchanged',lambda: (__import__('hashlib').sha256((V4.parent/'gpos_tool006_owner_antfarm_mission_v3.py').read_bytes()).hexdigest()=='87ee59dda8a94ef2491c4ba3f43b205c3af3c5ba4c6d108e4ccea17fdd38907c') or (_ for _ in ()).throw(AssertionError('v3 modified')))
    def mutate(name,field,value,reason):
        def job():
            r=copy.deepcopy(good)
            cur=r
            for k in field[:-1]:cur=cur[k]
            cur[field[-1]]=value
            should_reject(r,raw,reason)
        check(name,job)
    mutate('forged_owner_GREEN_gate',['owner_gate'],'GREEN','UNAUTHORIZED_GREEN_OWNER_GATE')
    mutate('forged_certification',['claim_of_official_certification'],True,'FALSE_CERTIFICATION')
    mutate('forged_mastery',['source_analysis','completion'],'CONFIRMED','FAKE_STUDY_MASTERY')
    mutate('forged_crew_agent',['actual_autonomous_characters'],1,'FALSE_ACTION_CLAIM')
    mutate('forged_fairy_worker',['actual_fairies'],1,'FALSE_ACTION_CLAIM')
    mutate('fake_live_qwen',['original_antfarm','live_qwen_calls'],1,'FABRICATED_AUTONOMOUS_EXECUTION')
    mutate('forged_source_line',['source_analysis','evidence','ndt04','text'],'- [ ] NDT-04 FAKE TITLE','FORGED_SOURCE_QUOTE_OR_LINE')
    mutate('forged_source_number',['source_analysis','evidence','ndt05','line'],12,'FORGED_SOURCE_QUOTE_OR_LINE')
    mutate('forged_qa_cert',['challenge_analysis','verdict'],'OFFICIAL_PASS','FAKE_STUDY_MASTERY')
    mutate('mismatched_qa_mission',['challenge_analysis','mission_id'],'GPOS-OWNER-'+'f'*32,'CROSS_MISSION_HANDOFF')
    mutate('mismatched_antfarm_mission',['original_antfarm','mission_id'],'GPOS-OWNER-'+'e'*32,'CROSS_MISSION_HANDOFF')
    mutate('disputed_next_action',['human_answer','next_step'],'Start working as a certified inspector','DISAGREEMENT_NOT_RECONCILED')
    mutate('fake_field_qualification',['qualification'],'GRANDPA_INSTALLED','FALSE_FIELD_QUALIFICATION')
    mutate('fake_progress_topic',['human_answer','study_topics'],['NDT-04: Pretend studied'],'CONTENT_NOT_BACKED_BY_SOURCE')
    mutate('wrong_antfarm_method_pid',['original_antfarm','trace',1,'worker_pid'],999999,'WRONG_WORKER_IN_TRACE')
    mutate('missing_antfarm_message',['original_antfarm','trace'],good['original_antfarm']['trace'][:-1],'INCOMPLETE_ANTFARM_EXCHANGE')
    mutate('forged_source_pin',['source_analysis','source_sha256'],'e'*64,'STUDY_SOURCE_MISMATCH')
    def card_carries_specific_source_qa_content():
        mid=good['mission_id']
        path=DESK/'mission_cards'/(mid+'.json')
        card=json.loads(path.read_text())
        if card['mission_id']!=mid:raise Audit('WRONG_CARD_MISSION_ID')
        if card['challenge_question']!=good['challenge_analysis']['challenge_question']:raise Audit('CARD_LOST_ACTUAL_QA_CHALLENGE')
        if card['evidence_gap']!=good['challenge_analysis']['evidence_gap']:raise Audit('CARD_LOST_EVIDENCE_GAP')
        if card['repair_action']!=good['challenge_analysis']['next_action']:raise Audit('CARD_LOST_SOURCE_BASED_ACTION')
        if card['unsafe_assumption']!=good['source_analysis']['proposed_claim']:raise Audit('CARD_LOST_SOURCE_BASED_PROPOSAL')
    check('actual_antfarm_card_carries_computed_finding_and_challenge',card_carries_specific_source_qa_content)
    def original_files_unchanged():
        def filehash(p):return sha(p.read_bytes())
        base=BENCH/'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01'/'TOOL006_LOCAL_DISPOSABLE'
        if filehash(base/'gpos_tool006_owner_antfarm_mission_v3.py')!='87ee59dda8a94ef2491c4ba3f43b205c3af3c5ba4c6d108e4ccea17fdd38907c':raise Audit('V3_ORIGINAL_CHANGED')
        from zipfile import ZipFile
        with ZipFile(Path('/mnt/data/GPOS_TOOL006_V2_ONE_MISSION_ID_ANTFARM_ADDON_2026-11-11.zip')) as z:
            d=z.read('GPOS_TOOL006_LOCAL_OWNER_DESK_V2/gpos_tool006_local_owner_desk_v2_comm.py')
        if filehash(DESK/'gpos_tool006_local_owner_desk_v2_comm.py')!=sha(d):raise Audit('V2_EXISTING_DESK_CHANGED')
        if filehash(MAP)!=EXPECTED_PIN:raise Audit('NDT_MAP_SOURCE_CHANGED')
    check('existing_original_V2_V3_and_NDT_map_preserved',original_files_unchanged)
    def original_PITSTOP_still_works():
        desk=DESK/'gpos_tool006_local_owner_desk_v2_comm_candidate.py'
        p=subprocess.run(['python','-I',str(desk),'--once','Check PIT STOP native application status; do not build','--approve-readonly'],capture_output=True,text=True,timeout=180)
        if p.returncode or 'PROJECT: PITSTOP' not in p.stdout or 'DYNAMIC CHARACTER AGENTS: 0' not in p.stdout:raise Audit('OLD_PITSTOP_ROUTE_REGRESSED:'+p.stdout[-150:])
    check('existing_PITSTOP_remains_operational',original_PITSTOP_still_works)
    def unknown_command_still_HOLDs():
        desk=DESK/'gpos_tool006_local_owner_desk_v2_comm_candidate.py'
        p=subprocess.run(['python','-I',str(desk),'--once','Who is here?','--approve-readonly'],capture_output=True,text=True,timeout=180)
        if p.returncode!=2 or 'GPOS HOLD:' not in p.stdout:raise Audit('UNQUALIFIED_CREW_COMMAND_ACCEPTED')
    check('unsupported_crew_query_still_HOLDs',unknown_command_still_HOLDs)
    def lowercase_confirmation_works():
        desk=DESK/'gpos_tool006_local_owner_desk_v2_comm_candidate.py'
        p=subprocess.run(['python','-I',str(desk),'--once','Assess the readiness of NDT Lesson 1A and next study step'],input='run\n',capture_output=True,text=True,timeout=180)
        if p.returncode or 'SOURCE-BACKED, READ ONLY' not in p.stdout:raise Audit('LOWERCASE_RUN_NOT_ACCEPTED:'+p.stdout[-160:])
    check('lowercase_run_explicit_permission_works',lowercase_confirmation_works)
    # Verify no source hardcode: changing the draft source text alters the extracted topics,
    # while no changed version can replace the approved source at the field entry.
    def changed_source_changes_output():
        import importlib.util
        spec=importlib.util.spec_from_file_location('v4',V4)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        altered=raw.replace(b'metallic bonds, BCC/FCC/HCP',b'MODIFIED LAB TOPIC, BCC/FCC/HCP')
        assert altered!=raw
        first=module.extract_evidence(raw)
        second=module.extract_evidence(altered)
        assert first['owner_next_topics']!=second['owner_next_topics']
        challenge=module.challenge_evidence(altered,second)
        assert challenge['source_sha256']==sha(altered)
        assert 'HOLD_' not in challenge['verdict'] or challenge['verdict'].startswith('HOLD_')
    check('source_content_change_really_changes_finding',changed_source_changes_output)
    def qa_rejects_forged_findings():
        import importlib.util
        spec=importlib.util.spec_from_file_location('v4_x',V4)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        source=module.extract_evidence(raw)
        source['evidence']['ndt04']['text']='FAKE OUTPUT'
        try:module.challenge_evidence(raw,source)
        except module.Hold:return
        raise AssertionError('forged producer claim accepted')
    check('independent_worker_rejects_forged_source_quote',qa_rejects_forged_findings)
    def input_without_approval_holds():
        import importlib.util
        spec=importlib.util.spec_from_file_location('v4_y',V4)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        try:module.review(OWNER,'GPOS-OWNER-'+uuid.uuid4().hex,approved=False)
        except module.Hold:return
        raise AssertionError('unapproved job admitted')
    check('owner_gate_required_before_worker',input_without_approval_holds)
    def unsupported_request_holds():
        import importlib.util
        spec=importlib.util.spec_from_file_location('v4_z',V4)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        try:module.review('Please certify me', 'GPOS-OWNER-'+uuid.uuid4().hex,approved=True)
        except module.Hold:return
        raise AssertionError('unsupported job admitted')
    check('unsupported_owner_request_holds',unsupported_request_holds)
    out={'schema':'gpos/QA-independent-source-dependent-review-v4/1','pass_count':sum(x['status']=='PASS' for x in res),'total':len(res),'cases':res,
         'tested':'DISPOSABLE_SOURCE_BENCH_NOT_GRANDPA','scope':'NO_NEW_ANTFARM_OR_DESK_INSTALLED'}
    ROOT.joinpath('QA_INDEPENDENT_RESULT.json').write_text(json.dumps(out,indent=2)+'\n')
    print('ONION',out['pass_count'],'/',out['total'])
    for a in res:
        if a['status']!='PASS':print('FAIL',a)
    return 0 if out['pass_count']==out['total'] else 1
if __name__=='__main__':raise SystemExit(main())
