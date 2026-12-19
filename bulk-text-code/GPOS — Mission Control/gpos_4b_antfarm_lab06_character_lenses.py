#!/usr/bin/env python3
"""Additive GPOS Ant Farm LAB06: source-anchored Jerry and Marusya lenses.

Read-only local Qwen3-4B collaboration test, using existing Ant Farm LAB02/04
module contracts. One local model; two separately scoped Python workers.
No claim of full Character Barrel load, TOOL006 promotion, automatic memory or
live integration. Only writes its own new one-time receipt in the LAB folder.
"""
from __future__ import annotations
import json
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
RECEIPT_NAME = 'GPOS_LAB06_Character_Lenses_Receipt.json'
MAX_MSG = 24576

# These observations are a dated owner-visible checkpoint, not live host telemetry.
OBSERVED = (
    'GPOS AI Core on Grandpa, observed 2026-11-09: Qwen3-4B Q4_K_M '
    'local inference worked; the private llama.cpp API at 127.0.0.1:8091 '
    'answered an external local client; preserved Python 3.13.13 ran. '
    'Ant Farm LAB05 FIX02 displayed two role-scoped model inferences PASS, '
    'EVIDENCE_GATE=HOLD, QA_WORDING_CHECK=REVIEW_INCOMPLETE. '
    'The FIX02 receipt file path was shown but its contents have not been '
    'independently inspected in this conversation. Original Ant Farm cartridge '
    'is preserved; native TOOL006 integration and enduring character memory '
    'are NOT proven. Owner wants progress without needless retesting.'
)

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
                   {'op':'EXEC_TOOL','tool':ROLES['JERRY'],'material':OBSERVED})
        jerry=first['result']['answer']
        second=call('JERRY','MARUSYA',{'op':'EXEC_TOOL',
                   'tool':ROLES['MARUSYA'],
                   'material':'OBSERVED CHECKPOINT:\n'+OBSERVED+'\n\nJERRY ACTUAL RESPONSE:\n'+jerry})
        marusya=second['result']['answer']
        result={'schema':'gpos/tool006/antfarm-lab06-lenses/1',
                'status':'TWO_ROLE_SCOPED_LOCAL_MODEL_CALLS_COMPLETED',
                'scope':'DISPOSABLE_NOT_NATIVE_TOOL006',
                'observations_are':'OWNER_SCREENSHOT_BASED_NOT_LIVE_TELEMETRY',
                'model_invocations':2,'distinct_models':1,
                'worker_pids':{r:p.pid for r,p in children.items()},
                'current_character_barrel_fully_loaded':False,
                'current_home_updated':False,'persistent_memory_written':False,
                'production_actions':0,'owner_gate':'HOLD',
                'jerry_answer':jerry,'marusya_answer':marusya,
                'messages':trace}
        if receipt.exists(): raise Hold('RECEIPT_ALREADY_EXISTS')
        receipt.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
        print('GPOS_LAB06_TWO_SCOPED_INFERENCES=PASS')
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
        print('GPOS_LAB06_HOLD='+str(e),file=sys.stderr)
        return 2

if __name__=='__main__': raise SystemExit(main())
