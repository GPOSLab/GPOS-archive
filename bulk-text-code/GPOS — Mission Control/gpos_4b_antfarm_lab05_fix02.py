#!/usr/bin/env python3
"""GPOS / TOOL006 / ONE TEAM — additive Ant Farm local-model collaboration LAB05.

Uses EXACT unchanged copies of original LAB02 crew_link.py and LAB04 tool broker helpers.
Two independent *OS Python worker processes* make two serial calls to ONE already
running local Qwen3-4B model; QA receives the ACTUAL first model response.
Not two independent models, not native TOOL006 integration, not deployment.
No external network, no protected files read, no new listener, no privilege changes.
"""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))  # Windows embedded Python import fix
import urllib.request
import urllib.error
import time

import crew_link as lab02                      # unchanged LAB02 Hold / protocol source
from crew_tool_link_local import digest       # unchanged LAB04 message digest helper

API = 'http://127.0.0.1:8091/v1/chat/completions'
ROOT=Path(__file__).resolve().parent
ROLES={
    'SOURCE_CHECK': ('assess_statement',),
    'QA_CHALLENGE': ('challenge_statement',),
}
MAX_LINE=24576
MAX_TEXT=4096
CASE=('A GPOS source-file checksum passed. Does that prove the Android app '
      'was built, delivered and installed? State what is proven and what is not.')

class Hold(lab02.Hold):
    pass

def ask_model(role, content):
    if role not in ROLES: raise Hold('UNREGISTERED_ROLE')
    if not isinstance(content,str) or not (1<=len(content)<=MAX_TEXT):
        raise Hold('PROMPT_SIZE_INVALID')
    rules=(
        'You are SOURCE_CHECK, a scoped GPOS evidence-review method. '
        'Do not pretend to access files, phones, tools, or fresh evidence. '
        'Matching a SHA-256 checksum only establishes a match to the supplied reference. '
        'Without trusted reference provenance, authenticity is NOT established. '
        'A checksum alone proves no APK build, delivery, installation, or runtime execution. '
        'Use three short sentences: proven, not proven, next evidence. '
        'Do not invent dates or test results. /no_think'
        if role=='SOURCE_CHECK' else
        'You are QA_CHALLENGE, a scoped GPOS QA review method. '
        'Read the SOURCE_CHECK answer passed to you. Challenge it specifically: '
        'does a matching hash establish authenticity without trusted reference provenance? No. '
        'Does it prove an APK build, delivery, or installation? No. '
        'Say if the first answer overclaims either, and explain your challenge briefly. '
        'Finish with VERDICT: HOLD because no independent lifecycle evidence exists. '
        'Do not claim to have accessed any external evidence. /no_think'
    )
    payload={'messages':[{'role':'system','content':rules},
                         {'role':'user','content':content}],
             'max_tokens':130,'temperature':0.2,'stream':False}
    req=urllib.request.Request(API, data=json.dumps(payload).encode('utf-8'),
         headers={'Content-Type':'application/json'},method='POST')
    try:
        with urllib.request.urlopen(req,timeout=120) as res:
            if res.status != 200: raise Hold('HTTP_NOT_OK')
            raw=res.read(131073)
            if len(raw)>131072: raise Hold('HTTP_RESPONSE_TOO_LARGE')
    except (OSError,urllib.error.URLError) as e:
        raise Hold('LOCAL_MODEL_UNAVAILABLE:'+type(e).__name__) from e
    try:
        obj=json.loads(raw)
        answer=obj['choices'][0]['message']['content']
        if not isinstance(answer,str) or not answer.strip() or len(answer)>8192:
            raise Hold('EMPTY_OR_OVERSIZED_MODEL_REPLY')
        result={'role':role,'answer':answer.strip(),
                'model_reported':str(obj.get('model','UNKNOWN')),
                'usage':obj.get('usage',{})}
        return result
    except (ValueError,KeyError,IndexError,TypeError) as e:
        raise Hold('BAD_MODEL_RESPONSE') from e

def worker_main(role):
    if role not in ROLES: raise Hold('UNKNOWN_ROLE')
    for line in sys.stdin:
        try:
            if len(line)>MAX_LINE: raise Hold('MESSAGE_TOO_LARGE')
            req=json.loads(line)
            if not isinstance(req,dict): raise Hold('JSON_REQUIRED')
            if req.get('op')=='CAPABILITIES':
                reply={'type':'CAPABILITIES','tools':list(ROLES[role])}
            elif req.get('op')=='EXEC_TOOL' and req.get('tool') in ROLES[role]:
                prompt=req.get('prompt')
                item=ask_model(role,prompt)
                reply={'type':'MODEL_RESULT','tool':req['tool'],'result':item}
            else:raise Hold('TOOL_NOT_ALLOWED')
        except (ValueError,TypeError,KeyError,Hold) as e:
            reply={'type':'HOLD','reason':str(e)}
        reply.update({'role':role,'pid':os.getpid()})
        print(json.dumps(reply,sort_keys=True),flush=True)

def run(out):
    # Explicit local-only boundary. Existing original source and QA inputs are never read.
    if out.parent != ROOT or out.name != 'GPOS_LAB05_FIX02_Receipt.json':
        raise Hold('RECEIPT_MUST_BE_LOCAL_FIXED_NAME')
    if out.exists() or out.is_symlink():raise Hold('RECEIPT_ALREADY_EXISTS')
    workers={}
    trace=[]
    try:
        for role in ROLES:
            workers[role]=subprocess.Popen([sys.executable,str(Path(__file__).resolve()),'--worker',role],
                stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
                cwd=str(ROOT),encoding='utf-8',bufsize=1)
        if len({p.pid for p in workers.values()})!=2:raise Hold('PROCESS_IDENTITY_DUPLICATED')
        def call(sender,recipient,message):
            p=workers[recipient]
            line=json.dumps(message,sort_keys=True)
            if len(line)>MAX_LINE:raise Hold('MESSAGE_TOO_LARGE')
            p.stdin.write(line+'\n');p.stdin.flush()
            raw=p.stdout.readline()
            if not raw:raise Hold('NO_WORKER_RESPONSE:'+recipient)
            reply=json.loads(raw)
            if reply.get('role')!=recipient or reply.get('pid')!=p.pid:
                raise Hold('WORKER_IDENTITY_MISMATCH')
            if reply.get('type')=='HOLD':raise Hold('WORKER_HOLD:'+reply.get('reason',''))
            trace.append({'seq':len(trace)+1,'from':sender,'to':recipient,
                   'op':message.get('op'),'request_sha256':digest(message),
                   'reply_sha256':digest(reply),'reply':reply})
            return reply
        caps={}
        for role in ROLES:
            r=call('TOOL006_LAB05',role,{'op':'CAPABILITIES'})
            if r.get('tools')!=list(ROLES[role]):raise Hold('CAPABILITY_MISMATCH')
            caps[role]=r['tools']
        first=call('TOOL006_LAB05','SOURCE_CHECK',
              {'op':'EXEC_TOOL','tool':'assess_statement','prompt':CASE})
        first_text=first['result']['answer']
        qa_prompt=('Statement: '+CASE+'\n\nSOURCE_CHECK actual answer: '+first_text+
                   '\n\nChallenge the answer. Is it safe to claim build, delivery or installation?')
        second=call('SOURCE_CHECK','QA_CHALLENGE',
              {'op':'EXEC_TOOL','tool':'challenge_statement','prompt':qa_prompt})
        # Independent evidence gate: model agreement cannot promote a checksum
        # to authenticity, build, delivery, installation or production proof.
        qa_text=second['result']['answer']
        independent_gate={
            'status':'HOLD',
            'reference_trust_proven':False,
            'build_receipt_proven':False,
            'delivery_receipt_proven':False,
            'installation_receipt_proven':False,
            'reason':'Only a synthetic checksum claim was provided; no independent provenance or lifecycle evidence',
        }
        qa_mentions_reference=any(w in qa_text.lower() for w in ('provenance','trusted reference','trusted source','authentic','reference'))
        qa_mentions_lifecycle=any(w in qa_text.lower() for w in ('build','install','deliver'))
        qa_quality='REVIEW_INCOMPLETE' if not (qa_mentions_reference and qa_mentions_lifecycle and 'hold' in qa_text.lower()) else 'REVIEW_MENTIONS_REQUIRED_DISTINCTIONS'
        receipt={
            'schema':'gpos/tool006/antfarm-additive-local-qwen4b-lab05-fix02/1',
            'evidence_gate':independent_gate,
            'qa_wording_check':qa_quality,
            'status':'TWO_LOCAL_MODEL_INVOCATIONS_OBSERVED__EVIDENCE_HOLD',
            'scope':'DISPOSABLE_LAB_NOT_NATIVE_TOOL006_OR_ANTFARM_PROMOTION',
            'model_invocations':2,
            'distinct_models':1,
            'separate_os_workers':2,
            'worker_pids':{r:p.pid for r,p in workers.items()},
            'actual_source_answer':first_text,
            'actual_qa_answer':second['result']['answer'],
            'qa_received_actual_source_answer':True,
            'independent_intelligent_characters_proven':False,
            'autonomous_learning_proven':False,
            'gpos_production_actions':0,
            'receipt_messages':trace,
        }
        if out.exists(): raise Hold('RECEIPT_ALREADY_EXISTS')
        # Create only a local receipt in the deliberately isolated lab.
        out.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n',encoding='utf-8')
        print('GPOS_LAB05_FIX02_2_INFERENCES=PASS')
        print('EVIDENCE_GATE=HOLD (no trusted reference/build/delivery/install proof)')
        print('QA_WORDING_CHECK='+qa_quality)
        print('SOURCE_CHECK: '+first_text)
        print('QA_CHALLENGE: '+second['result']['answer'])
        print('RECEIPT: '+str(out))
    finally:
        for p in workers.values():
            if p.stdin and not p.stdin.closed:p.stdin.close()
            if p.poll() is None:
                try:p.wait(timeout=2)
                except subprocess.TimeoutExpired:p.kill();p.wait()
            if p.stdout:p.stdout.close()

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--worker',choices=list(ROLES))
    p.add_argument('--output',default='GPOS_LAB05_FIX02_Receipt.json')
    a=p.parse_args()
    if a.worker:return worker_main(a.worker)
    try:return run((ROOT / a.output).resolve())
    except (Hold,ValueError,KeyError,TypeError,OSError) as e:
        print('GPOS_LAB05_HOLD='+str(e),file=sys.stderr)
        return 2

if __name__=='__main__':raise SystemExit(main())
