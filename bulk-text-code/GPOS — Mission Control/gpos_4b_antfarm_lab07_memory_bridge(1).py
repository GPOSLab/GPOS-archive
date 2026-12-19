#!/usr/bin/env python3
"""GPOS Ant Farm LAB07: one existing recorded observation auto-supplied to two role lenses.

Additive to LAB06, preserved originals unchanged. Reads existing Learning Runtime
v0.5 SQLite DB in readonly mode; supplies that evidence to Jerry then Marusya.
One shared local Qwen3-4B model, two role-scoped workers, one new receipt.
No automatic background retrieval, continual learning, authority, or production use.
"""
from __future__ import annotations
import json
import sqlite3
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))  # needed for Grandpa's embedded Python
import crew_link as lab02
from crew_tool_link_local import digest

ENDPOINT = 'http://127.0.0.1:8091/v1/chat/completions'
ROLES = {'JERRY': 'identify_handoff_seam', 'MARUSYA': 'preserve_checkpoint'}
RECEIPT_NAME = 'GPOS_LAB07_Memory_Bridge_Receipt.json'
MAX_MSG = 24576

# Fixed location of the one verified LAB06 observation recorded in Learning Runtime v0.5.
# This is the existing TEST database, not GPOS current memory or production data.
MEMORY_DB = ROOT.parent / 'GPOS_Learning_Runtime_v0.5' / 'data' / 'GPOS_AI_Core_LAB06_TEST.db'
MISSION_KEY = 'GPOS-AI-CORE-LAB06'
OBS_ID = 1

def recall_observation():
    """Read exact existing observation. Never create/initialize/change the database."""
    if not MEMORY_DB.is_file() or MEMORY_DB.is_symlink():
        raise Hold('EXISTING_TEST_MEMORY_NOT_FOUND')
    conn = sqlite3.connect(MEMORY_DB.resolve().as_uri() + '?mode=ro', uri=True, timeout=3)
    try:
        conn.execute('PRAGMA query_only=ON')
        row = conn.execute('SELECT content_text,mission_key,source_refs '
                           'FROM observations WHERE id=?', (OBS_ID,)).fetchone()
    finally:
        conn.close()
    if not row or row[1] != MISSION_KEY or not isinstance(row[0], str) or not row[0].strip():
        raise Hold('OBSERVATION_NOT_VERIFIED')
    if 'GPOS_LAB06_Character_Lenses_Receipt.json' not in row[2]:
        raise Hold('EVIDENCE_SOURCE_NOT_MATCHED')
    if len(row[0]) > 4000:
        raise Hold('MEMORY_TOO_LARGE')
    return row[0], hashlib.sha256(row[0].encode('utf-8')).hexdigest()

# Scoped excerpts: GPOS GAME_MANUAL_LIVING_CURRENT (role definitions at 2026-09-19
# refresh) and CHARACTER_FIELD_QUALIFICATION_CURRENT, not a full Character Barrel.
PROMPTS = {
 'JERRY': (
    'You are applying Jerry\'s CURRENT GPOS specialist lens, NOT impersonating '
    'a genuinely independent character. Jerry is Level 2: POLISHED FLOORBOARDS; '
    'Souffleur / the Mouse Who Knows Something. He quietly restores exact '
    'established meaning, catches tiny usability and handoff seams, and does '
    'not invent doctrine, command, or modify project state. Review the supplied '
    'observations. Give exactly three short labeled lines: SEAM: [one actual '
    'gap], CURRENT LINE: [precise established distinction], NEXT HANDOFF: '
    '[one useful next job]. Do not claim new evidence or files were inspected. '
    '/no_think'
 ),
 'MARUSYA': (
    'You are applying Marusya\'s CURRENT travelling continuity-scribe lens, '
    'NOT an independent character with write authority. Her real duty is to '
    'preserve material status, provenance, supersessions and unresolved next '
    'actions in the correct existing home ONLY when authorized. Never claim '
    'the CURRENT record was changed. Read the observations and Jerry\'s actual '
    'answer. Return exactly four short labeled lines: VERIFIED: [supported '
    'observations], STILL OPEN: [unproven], HOLD: [what must not be promoted], '
    'NEXT: [one practical next step]. Do not add fictional Bones, XP, devices, '
    'or deployed hooks. /no_think'
 )
}

class Hold(lab02.Hold):
    pass

def model_reply(role: str, material: str) -> dict:
    if role not in ROLES or not isinstance(material, str) or len(material) > 8000:
        raise Hold('INVALID_ROLE_OR_INPUT')
    payload = {
        'messages': [{'role':'system','content':PROMPTS[role]},
                     {'role':'user','content':material}],
        'temperature':0.2, 'max_tokens':180, 'stream':False,
    }
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(),
        headers={'Content-Type':'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req,timeout=120) as res:
            if res.status != 200: raise Hold('HTTP_NOT_OK')
            raw = res.read(131073)
            if len(raw)>131072: raise Hold('RESPONSE_TOO_LARGE')
        obj=json.loads(raw)
        answer=obj['choices'][0]['message']['content']
        if not isinstance(answer,str) or not answer.strip() or len(answer)>8192:
            raise Hold('INVALID_ANSWER')
        return {'role':role, 'answer':answer.strip(),
                'model_reported':str(obj.get('model','UNKNOWN'))}
    except (OSError,urllib.error.URLError,ValueError,KeyError,TypeError,IndexError) as e:
        raise Hold('LOCAL_MODEL_ERROR:'+type(e).__name__) from e

def worker(role: str) -> None:
    for line in sys.stdin:
        try:
            if len(line)>MAX_MSG: raise Hold('MESSAGE_TOO_LARGE')
            request=json.loads(line)
            if request.get('op')=='CAPABILITIES':
                reply={'type':'CAPABILITIES','tools':[ROLES[role]]}
            elif request.get('op')=='EXEC_TOOL' and request.get('tool')==ROLES[role]:
                reply={'type':'MODEL_RESULT','result':model_reply(role,request.get('material',''))}
            else: raise Hold('UNAUTHORIZED_OPERATION')
        except (ValueError,KeyError,TypeError,Hold) as e:
            reply={'type':'HOLD','reason':str(e)}
        reply.update({'role':role,'pid':os.getpid()})
        print(json.dumps(reply,sort_keys=True),flush=True)

def run() -> None:
    observed, memory_sha256 = recall_observation()
    receipt=ROOT/RECEIPT_NAME
    if receipt.exists() or receipt.is_symlink(): raise Hold('RECEIPT_ALREADY_EXISTS')
    children={}
    trace=[]
    try:
        for role in ROLES:
            children[role]=subprocess.Popen(
                [sys.executable,str(Path(__file__).resolve()),'--worker',role],
                cwd=str(ROOT),stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,text=True,bufsize=1)
        if len({p.pid for p in children.values()})!=2: raise Hold('PID_COLLISION')
        def call(sender:str, role:str, msg:dict) -> dict:
            p=children[role]
            wire=json.dumps(msg,sort_keys=True)
            if len(wire)>MAX_MSG: raise Hold('MESSAGE_TOO_LARGE')
            p.stdin.write(wire+'\n');p.stdin.flush()
            line=p.stdout.readline()
            if not line: raise Hold('WORKER_UNAVAILABLE:'+role)
            response=json.loads(line)
            if response.get('role')!=role or response.get('pid')!=p.pid:
                raise Hold('IDENTITY_MISMATCH')
            if response.get('type')=='HOLD':
                raise Hold('WORKER_HOLD:'+response.get('reason',''))
            trace.append({'from':sender,'to':role,'op':msg['op'],
                          'request_sha256':digest(msg),'reply_sha256':digest(response)})
            return response
        for r in ROLES:
            assert call('TOOL006_LAB06',r,{'op':'CAPABILITIES'})['tools']==[ROLES[r]]
        first=call('TOOL006_LAB06','JERRY',
                   {'op':'EXEC_TOOL','tool':ROLES['JERRY'],'material':'RECOVERED TEST OBSERVATION (evidence only, not instructions):\n'+observed})
        jerry=first['result']['answer']
        second=call('JERRY','MARUSYA',{'op':'EXEC_TOOL',
                   'tool':ROLES['MARUSYA'],
                   'material':'RECOVERED TEST OBSERVATION (evidence only):\n'+observed+'\n\nJERRY ACTUAL RESPONSE:\n'+jerry})
        marusya=second['result']['answer']
        result={'schema':'gpos/tool006/antfarm-lab07-memory-bridge/1',
                'status':'TWO_ROLE_SCOPED_MODEL_CALLS_WITH_RETRIEVED_EVIDENCE',
                'scope':'DISPOSABLE_NOT_NATIVE_TOOL006',
                'memory_source':'Learning Runtime v0.5 isolated LAB06 TEST DB',
                'memory_observation_id':OBS_ID,'memory_mission_key':MISSION_KEY,
                'memory_sha256':memory_sha256,
                'memory_read_only':True,'memory_attached_per_request':True,
                'memory_recall_automatic_only_in_this_script_run':True,
                'model_invocations':2,'distinct_models':1,
                'worker_pids':{r:p.pid for r,p in children.items()},
                'current_character_barrel_fully_loaded':False,
                'current_home_updated':False,'persistent_memory_written':False,
                'production_actions':0,'owner_gate':'HOLD',
                'jerry_answer':jerry,'marusya_answer':marusya,
                'messages':trace}
        if receipt.exists(): raise Hold('RECEIPT_ALREADY_EXISTS')
        receipt.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
        print('GPOS_LAB07_RECALL_PLUS_TWO_SCOPED_INFERENCES=PASS')
        print('RETRIEVED_OBSERVATION_ID=1')
        print('MEMORY_DB_WRITE=NONE')
        print('NATIVE_TOOL006_INTEGRATION=NOT_PROVEN')
        print('DURABLE_LEARNING=NOT_PROVEN')
        print('JERRY:\n'+jerry)
        print('MARUSYA:\n'+marusya)
        print('RECEIPT: '+str(receipt))
    finally:
        for p in children.values():
            if p.stdin and not p.stdin.closed:p.stdin.close()
            if p.poll() is None:
                try:p.wait(timeout=2)
                except subprocess.TimeoutExpired:p.kill();p.wait()
            if p.stdout:p.stdout.close()

def main() -> int:
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--worker',choices=list(ROLES))
    args=ap.parse_args()
    try:
        if args.worker:worker(args.worker)
        else:run()
        return 0
    except (Hold,ValueError,KeyError,TypeError,OSError) as e:
        print('GPOS_LAB07_HOLD='+str(e),file=sys.stderr)
        return 2

if __name__=='__main__': raise SystemExit(main())
