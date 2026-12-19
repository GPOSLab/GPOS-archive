#!/usr/bin/env python3
"""GPOS Bakery additive read-only preflight + XP eligibility bridge, v1.

No resident dispatch, rewards ledger mutation, release authorization, APK build,
network actions, or false character signatures. Produces JSON analysis only.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from pathlib import Path

try:
    from gpos_bakery_artifact_policy import admit, PolicyHold
except ImportError:
    from .gpos_bakery_artifact_policy import admit, PolicyHold

HEX = re.compile(r"^[0-9a-f]{64}$")
IDENT = re.compile(r"^[A-Za-z][A-Za-z0-9_.:-]{2,95}$")

class PreflightHold(Exception):
    pass


def digest(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def verify(root, entry):
    """Read proof only from files inside isolated workspace; check exact SHA."""
    expected = entry.get('sha256')
    relative = entry.get('path')
    if not isinstance(expected, str) or not HEX.fullmatch(expected):
        return 'HOLD_BAD_DIGEST_PIN'
    if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
        return 'HOLD_BAD_RELATIVE_PATH'
    rel = Path(relative)
    if '..' in rel.parts or '.' in rel.parts or any(x.startswith('.') for x in rel.parts):
        return 'HOLD_PATH_TRAVERSAL'
    path = root / rel
    if any(x.is_symlink() for x in (path, *path.parents) if x != root and root in x.parents):
        return 'HOLD_SYMLINK'
    if not path.is_file():
        return 'HOLD_MISSING_PROOF'
    if digest(path) != expected:
        return 'HOLD_DIGEST_MISMATCH'
    return 'VERIFIED'


def xp_key(item):
    return '|'.join([item['job_id'], item['seat'], item['method_key'], item['sha256']])


def evaluate(card, ledger, root):
    if not root.is_dir():
        raise PreflightHold('WORKSPACE_MISSING')
    if card.get('schema') != 'gpos.bakery.preflight/1':
        raise PreflightHold('SCHEMA_MISMATCH')
    if card.get('target') not in ('SOURCE_ONLY', 'LAB', 'TEST'):
        raise PreflightHold('NO_RELEASE_ARCHIVE_INSTALL_OR_DELETE_AUTHORITY')
    if card['target'] == 'TEST':
        try:
            admit('candidate', 'TEST')
        except PolicyHold as e:
            raise PreflightHold(str(e))
    for field in ('project', 'job_id', 'purpose'):
        if not isinstance(card.get(field), str) or not card[field].strip():
            raise PreflightHold('REQUIRED_FIELD_'+field.upper())
    if not IDENT.fullmatch(card['job_id']):
        raise PreflightHold('INVALID_JOB_ID')
    if ledger.get('schema') != 'gpos.bakery.xp-prior-receipts/1':
        raise PreflightHold('XP_LEDGER_SCHEMA')
    source=ledger.get('source')
    source_pin=ledger.get('source_sha256')
    if not isinstance(source,str) or verify(root, {'path':source,'sha256':source_pin}) != 'VERIFIED':
        raise PreflightHold('PRIOR_XP_SOURCE_NOT_VERIFIED')
    old = set()
    for a in ledger.get('earned_receipts', []):
        if not all(isinstance(a.get(k), str) and a[k] for k in ('job_id','seat','method_key','sha256')):
            raise PreflightHold('MALFORMED_PREVIOUS_XP')
        if not HEX.fullmatch(a['sha256']):
            raise PreflightHold('MALFORMED_PREVIOUS_XP_SHA')
        key=xp_key(a)
        if key in old:
            raise PreflightHold('DUPLICATE_IN_PREVIOUS_XP')
        old.add(key)
    gates = []
    for lane in card.get('preflight_lanes', []):
        needed = ('seat', 'tool', 'effect', 'proof')
        if any(not lane.get(k) for k in needed):
            gates.append({'seat':lane.get('seat','UNSPECIFIED'),'result':'HOLD_NO_MATERIAL_ROLE_OR_PROOF'})
            continue
        result = verify(root, lane['proof'])
        gates.append({'seat':lane['seat'], 'tool':lane['tool'],'effect':lane['effect'],'result':'PASS' if result == 'VERIFIED' else result})
    for requirement in card.get('pending_owner_gates',[]):
        gates.append({'seat':requirement,'result':'HOLD_OWNER_OR_RUNTIME_GATE'})
    if not card.get('preflight_lanes'):
        gates.append({'seat':'CREW_PRECHECK','result':'HOLD_NO_CREW_EVIDENCE'})
    seen_this_card=set()
    xp=[]
    for item in card.get('xp_candidates', []):
        mandatory=('seat','method_key','effect','proof','independent_proof')
        if any(not item.get(k) for k in mandatory):
            xp.append({'seat':item.get('seat','UNSPECIFIED'),'result':'HOLD_NO_DISTINCT_VERIFIED_CONTRIBUTION','xp':0})
            continue
        p=verify(root,item['proof'])
        w=verify(root,item['independent_proof'])
        proof_sha=item['proof'].get('sha256','')
        identifier={'job_id':card['job_id'],'seat':item['seat'],'method_key':item['method_key'],'sha256':proof_sha}
        key=xp_key(identifier)
        if key in seen_this_card:
            status='HOLD_DUPLICATE_IN_SAME_JOB'
        elif key in old:
            status='ALREADY_EARNED_PREVIOUS_RECEIPT'
        elif p!='VERIFIED' or w!='VERIFIED':
            status='HOLD_UNVERIFIED_PROOF_OR_WITNESS'
        elif item.get('real_job_success') is not True or not str(item.get('effect','')).strip():
            status='HOLD_NO_REAL_SUCCESS_OR_EFFECT'
        else:
            status='ELIGIBLE_FOR_INDEPENDENT_XP_REVIEW'
        seen_this_card.add(key)
        xp.append({'seat':item['seat'], 'method_key':item['method_key'],'result':status,'xp':0,
                   'reviewable_plus_one':status=='ELIGIBLE_FOR_INDEPENDENT_XP_REVIEW'})
    return {
        'schema':'gpos.bakery.preflight-result/1',
        'job_id':card['job_id'],'project':card['project'],'target':card['target'],
        'preflight':'ISOLATED_LAB_PREFLIGHT_READY' if gates and all(g['result']=='PASS' for g in gates) else 'HOLD',
        'crew_checks':gates,'xp_review':xp,
        'historical_earned_receipts_count':len(old),
        'new_xp_issued':0, 'cumulative_global_xp_claimed':False,
        'no_install':True,'no_release':True,'no_archival':True,'no_cleanup':True,
        'no_signer_authority':True, 'no_auto_dispatch':True,
        'note':'Read-only assessment; eligible XP requires independent receipt review. Prior earned receipts are not issued again.'
    }


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--workspace',type=Path,required=True)
    p.add_argument('--card',type=Path,required=True)
    p.add_argument('--ledger',type=Path,required=True)
    p.add_argument('--out',type=Path)
    args=p.parse_args()
    try:
        result=evaluate(json.loads(args.card.read_text()),json.loads(args.ledger.read_text()),args.workspace.resolve())
    except (PreflightHold,ValueError,KeyError) as e:
        result={'schema':'gpos.bakery.preflight-result/1','preflight':'HOLD','reason':str(e),'new_xp_issued':0}
    body=json.dumps(result,indent=2,sort_keys=True)+'\n'
    if args.out:
        if args.out.exists():
            raise SystemExit('REFUSE_OVERWRITE_EXISTING_RECEIPT')
        args.out.write_text(body)
    else:
        print(body,end='')

if __name__=='__main__':
    main()
