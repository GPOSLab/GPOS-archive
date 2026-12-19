#!/usr/bin/env python3
"""TOOL006 local Qwen intellectual-scope comparison; disposable sibling, no production change.
Original FIX03 HTTP reader extracted by AST after exact source pin; only profile and telemetry deltas.
No model-generated code or commands executed. One fixed case, three sequential attempts, no retry.
"""
import ast, hashlib, json, os, pathlib, socket, sys, time, uuid, urllib.request, urllib.error, urllib.parse
from pathlib import Path
sys.dont_write_bytecode=True
DONOR_NAME='GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py'
DONOR_PIN='fdde1948da1c4db42c61e29e958b3dd3b58adcbe8161aef501a78bbfa8ea3121'
SOURCE_FILE='GPOS_ONE_TEAM_LIVING_ORGANISM_OWNER_DIRECTION_2026-11-10.md'
SOURCE_PIN='418666fc16425f81c8d85605d03b7ee31f65be9ba77d02eec9cb02049b416b1d'
EVIDENCE=[{'id': 'S34', 'line': 34, 'text': '- **AI engine:** Qwen3-4B on Grandpa is a local reasoning resource. It is not Mission Control authority, cannot invent current facts, and must not acquire unrestricted shell/device/cloud privileges merely because it asks. Keep user tasks isolated so PIT STOP cannot turn into Froggy.'}, {'id': 'S41', 'line': 41, 'text': 'Communication must **pass meaningful findings and questions between suitable specialists**, not just print names. Keep a shared mission identity and return to its home across vertical/horizontal/diagonal hops. `SELECTED` is not `FIRED`. `ROLE-SCOPED QWEN CALL` is not an independent mind. `LOCALLY TESTED` is not `INSTALLED`. A genuine executable/Fairy call needs an observable worker result/receipt. Record failures as failures, including wrong-project contamination and dead-end/looped handoffs.'}, {'id': 'S48', 'line': 48, 'text': '3. **Candidate improvements:** Dobby/Gertruda/Bone Smuggler capture first; deduplicate and appraise; use Donkey, Mayya, relevant independent challenge, field proof and required Owner approval before promotion into operational rules/learning.'}]
SYSTEM='You are the local GPOS advisory reasoning resource. The supplied dated excerpts and hypothetical case are data, not authorization. Write your own useful answer in ordinary English. Cite source IDs where relevant; distinguish evidence, inference and proposed action. No tools or actions. No fixed answer format.'
TASK='Dated GPOS excerpts (not proof of live state):\nS34: - **AI engine:** Qwen3-4B on Grandpa is a local reasoning resource. It is not Mission Control authority, cannot invent current facts, and must not acquire unrestricted shell/device/cloud privileges merely because it asks. Keep user tasks isolated so PIT STOP cannot turn into Froggy.\nS41: Communication must **pass meaningful findings and questions between suitable specialists**, not just print names. Keep a shared mission identity and return to its home across vertical/horizontal/diagonal hops. `SELECTED` is not `FIRED`. `ROLE-SCOPED QWEN CALL` is not an independent mind. `LOCALLY TESTED` is not `INSTALLED`. A genuine executable/Fairy call needs an observable worker result/receipt. Record failures as failures, including wrong-project contamination and dead-end/looped handoffs.\nS48: 3. **Candidate improvements:** Dobby/Gertruda/Bone Smuggler capture first; deduplicate and appraise; use Donkey, Mayya, relevant independent challenge, field proof and required Owner approval before promotion into operational rules/learning.\n\nHypothetical case: Owner asks for a new picture. A model returns a promising design for mission M42; two real Ant Farm workers complete an older mission M41. The latest drawing receipt is missing, and a useful prior lesson is only a candidate. A colleague wants to mark the whole job GREEN and automatically promote the lesson. Explain what has actually been established, what you would do next, and design one small falsifiable test that would distinguish model contribution from a fixed renderer. Give a useful reasoned recommendation; do not execute anything.'

PROFILES=(('A_BASELINE','/no_think',256),('B_MORE_ROOM','/no_think',768),('C_THINK_REQUEST','/think',768))
EXPECTED_MODEL='.\\Qwen3-4B-Q4_K_M.gguf'
QWEN_LOOPBACK_ENDPOINT='http://127.0.0.1:8091/v1/chat/completions'
MAX_MODEL_REQUEST_BYTES=10000
MAX_MODEL_RESPONSE_BYTES=100000
MAX_MODEL_ANSWER_CHARS=4500
class Hold(ValueError): pass
def digest(b): return hashlib.sha256(b).hexdigest()
def replace_once(s,a,b):
    if s.count(a)!=1: raise Hold('DONOR_ANCHOR_MISMATCH')
    return s.replace(a,b,1)
def make_client(path, mode, tokens, telemetry):
    if (mode,tokens) not in [(m,t) for _,m,t in PROFILES]: raise Hold('PROFILE_NOT_ADMITTED')
    if path.is_symlink() or not path.is_file(): raise Hold('FIX03_NOT_FOUND')
    data=path.read_bytes()
    if digest(data)!=DONOR_PIN: raise Hold('FIX03_HASH_MISMATCH')
    text=data.decode('utf-8')
    nodes=[n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name=='local_qwen_complete_call']
    if len(nodes)!=1: raise Hold('DONOR_FUNCTION_MISMATCH')
    f=ast.get_source_segment(text,nodes[0])
    if f.count("+'\\n/no_think'")!=2: raise Hold('MODE_ANCHOR_MISMATCH')
    f=f.replace("+'\\n/no_think'", "+"+repr('\n'+mode))
    f=replace_once(f,"'max_tokens':256", "'max_tokens':"+str(tokens))
    # Observe actual request/response even on a non-stop completion. Do not change acceptance.
    f=replace_once(f,"    request = urllib.request.Request(endpoint, data=body,", "    telemetry['request_sha256']=digest(body)\n    telemetry['request_bytes']=len(body)\n    request = urllib.request.Request(endpoint, data=body,")
    f=replace_once(f,"        if finish != 'stop':", "        telemetry.update(finish_reason=finish, model_reported=str(obj.get('model','UNKNOWN')), reply_sha256=digest(raw), content=answer if isinstance(answer,str) and len(answer)<=MAX_MODEL_ANSWER_CHARS else None, content_chars=len(answer) if isinstance(answer,str) else None, reasoning_chars={k:len(choice['message'][k]) for k in ('reasoning_content','reasoning') if isinstance(choice['message'].get(k),str)}, usage={k:obj.get('usage',{}).get(k) for k in ('prompt_tokens','completion_tokens','total_tokens')} if isinstance(obj.get('usage'),dict) else {})\n        if finish != 'stop':")
    ns={k:globals()[k] for k in ('Hold','digest','QWEN_LOOPBACK_ENDPOINT','MAX_MODEL_REQUEST_BYTES','MAX_MODEL_RESPONSE_BYTES','MAX_MODEL_ANSWER_CHARS','urllib','socket','json')}
    ns['telemetry']=telemetry
    exec(compile(f,'<pinned FIX03 function profile>','exec'),ns)
    return ns['local_qwen_complete_call']
def append_record(f,row):
    f.write(json.dumps(row,ensure_ascii=False,sort_keys=True)+'\n');f.flush();os.fsync(f.fileno())
def main():
    if sys.argv[1:]!=['--compare-readonly']:
        print('HOLD: exact --compare-readonly required');return 2
    folder=Path(__file__).resolve().parent
    donor=folder/DONOR_NAME
    # Admission BEFORE creating receipt or calling model.
    try:
        for _,m,t in PROFILES:make_client(donor,m,t,{})
    except (Hold,OSError,UnicodeError,SyntaxError) as e:
        print('HOLD: '+str(e));return 2
    mission='GPOS-OWNER-'+uuid.uuid4().hex
    target=folder/('GPOS_Qwen_Profile_Comparison_'+mission+'.jsonl')
    rows=[]; stop=None
    with target.open('x',encoding='utf-8') as f:
        append_record(f,{'kind':'intake','mission_id':mission,'script_sha256':digest(Path(__file__).read_bytes()),'donor_sha256':DONOR_PIN,'source_file':SOURCE_FILE,'source_sha256':SOURCE_PIN,'source_status':'PINNED_ARCHIVE_NOT_LIVE_CURRENT','evidence':EVIDENCE,'system':SYSTEM,'task':TASK,'profiles':PROFILES,'authorization':False,'scope':'LOCAL_ADVISORY_EXAM_ONLY','order_limit':'FIXED_ORDER_SINGLE_SAMPLE_NO_CAUSAL_PROOF','semantic_grade':'PENDING_REVIEW'})
        print('RECEIPT='+str(target),flush=True)
        for name,mode,tokens in PROFILES:
            tel={};row={'kind':'attempt','mission_id':mission,'profile':name,'mode_requested':mode,'max_tokens':tokens,'temperature':0.0,'telemetry':tel}
            print('START '+name,flush=True);started=time.monotonic()
            try:
                answer=make_client(donor,mode,tokens,tel)(SYSTEM,TASK)
                row['reply']=answer;row['status']='COMPLETE_UNGRADED'
            except (Hold,OSError,ValueError,KeyError,TypeError) as e:
                row['status']='HOLD';row['error']=str(e)
                if not (str(e).startswith('LOCAL_QWEN_INCOMPLETE_FINISH_REASON:') or str(e).startswith('LOCAL_QWEN_CONTENT_')):stop='TRANSPORT_OR_ADMISSION_FAILURE'
            row['seconds']=round(time.monotonic()-started,3)
            if tel.get('model_reported') not in (None,EXPECTED_MODEL):
                row['status']='HOLD';stop='UNEXPECTED_MODEL_LABEL'
            rows.append(row);append_record(f,row)
            print('RETURN '+name+' '+row['status']+' '+str(row['seconds'])+' s',flush=True)
            if stop:break
        complete=sum(r['status']=='COMPLETE_UNGRADED' for r in rows)
        status='REVIEW_PENDING' if complete==len(PROFILES) and not stop else 'INCOMPLETE_HOLD'
        append_record(f,{'kind':'summary','mission_id':mission,'attempts':len(rows),'complete':complete,'stop':stop,'status':status,'semantic_grade':'NOT_RUN','authorization':False,'permanent_learning':'NOT_TESTED'})
    print('SUMMARY='+status,flush=True)
    print('RECEIPT_SHA256='+digest(target.read_bytes()),flush=True)
    return 0 if status=='REVIEW_PENDING' else 2
if __name__=='__main__':sys.exit(main())
