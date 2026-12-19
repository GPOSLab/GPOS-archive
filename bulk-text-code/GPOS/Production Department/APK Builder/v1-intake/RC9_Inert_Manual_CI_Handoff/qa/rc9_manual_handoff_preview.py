#!/usr/bin/env python3
"""Universal APK Builder RC9: REVIEW-ONLY bridge from real RC8 evidence to CI handoff requirements.

This is neither a CI workflow nor build approval. No subprocess, network,
Gradle, PPF invocation, repo write, or signing. Reuses the original existing
RC8 static auditor; verifies its exact Git blob before loading it. This packet
cannot turn Owner HOLD into GO. No .github/workflows file is generated.
"""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
from pathlib import Path

SCHEMA='gpos.apkbuilder.rc9.manual-handoff-preview/1'
ORIGINAL_RC8_BLOB='96c1f67713f3f5e35a6f0e8c558cf5c23dd735ed'
HISTORIC_RR_BUILD_COMMIT='caeea99373c84126ec1c2127c7008dd124566c14'
PINNED_RC8_STATUS='HOLD_UNGUARDED_HISTORICAL_WORKFLOW_NOT_REUSABLE_DIRECTLY'
FROZEN_COMPONENTS=('ppf-lab/ppf.py','source_ferry.py','manual_build_ticket.py','gradle_station.py')

class PreviewHold(Exception):
    pass

def git_blob(data:bytes)->str:
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\x00'+data).hexdigest()

def bounded_bytes(p:Path,max_size=100_000)->bytes:
    if p.is_symlink() or not p.is_file() or p.stat().st_size > max_size:
        raise PreviewHold('INPUT_NOT_REGULAR_OR_TOO_LARGE')
    return p.read_bytes()

def inspect(rc8_code:bytes, workflow:bytes, ticket_code:bytes, ticket_json:bytes,station_code:bytes)->dict:
    """Recompute old RC8 read-only findings, never promote approval or authorize CI."""
    if git_blob(rc8_code)!=ORIGINAL_RC8_BLOB:
        raise PreviewHold('RC8_QA_ENGINE_CHANGED')
    try:
        import tempfile
        # Load exact trusted existing auditor source from disposable ephemeral directory,
        # not the project folder. Original audit itself has no side effects.
        with tempfile.TemporaryDirectory(prefix='gpos-rc9-rc8-readonly-') as d:
            p=Path(d)/'rc8_historical_workflow_handoff_audit.py'
            p.write_bytes(rc8_code)
            spec=importlib.util.spec_from_file_location('gpos_rc8_existing_auditor',p)
            module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            rc8=module.inspect(workflow,ticket_code,ticket_json,station_code)
    except (OSError, ValueError, ImportError, AttributeError) as e:
        raise PreviewHold('RC8_REPLAY_FAILED') from e
    if rc8.get('status')!=PINNED_RC8_STATUS or rc8.get('new_build_permitted') is not False:
        raise PreviewHold('RC8_HOLD_NOT_PROVEN')
    try:
        ticket=json.loads(ticket_json)
        if not isinstance(ticket,dict):raise ValueError('not object')
    except (UnicodeError,ValueError) as e:
        raise PreviewHold('TICKET_INVALID') from e
    required_exact={
        'schema':'gpos.apkbuilder.manual-build-ticket/1',
        'decision':'HOLD_BUILD_APPROVAL_REQUIRED',
        'source_fingerprint':'9f415b765f312752cfb685ad9ba419e9004891024b511b69d2ebda9b359454e3',
        'snapshot_sha256':'d4a02616daec1365ed86bfe347e21f7a3d13a7158ecda3053c0a1dff630899ec',
        'manual_ticket_sha256':'e5b106bb384aa16a516418931278f5e08f6533516f64f0afbe71fa4145161f0d',
        'project_id':'rr-file-rescuers',
        'ppf_action':'build',
        'ppf_manifest':'.ppf.json',
        'ppf_timeout_cap_seconds':900,
        'source_files_verified':6,
        'reviewed_command_NOT_EXECUTED':['gradle',':app:assembleDebug','--no-daemon'],
        'expected_debug_apk_NOT_CREATED':'app/build/outputs/apk/debug/app-debug.apk',
    }
    if any(ticket.get(k)!=v for k,v in required_exact.items()):
        raise PreviewHold('RC4_TICKET_IDENTITY_OR_RECIPE_CHANGED')
    required_false=('owner_build_authorized','build_executed','apk_generated','release_authorized','signing_performed','device_tested','original_apk_builder_v099_qualified')
    if any(ticket.get(k) is not False for k in required_false):
        raise PreviewHold('RC4_OWNER_OR_PRODUCT_GATE_CHANGED')
    return {
        'schema':SCHEMA,
        'project':'Universal APK Builder 1.0',
        'specimen':'R&R File Rescuers v0.1 historical build only',
        'source_risk':'historic PPF workflow has automatic push trigger and no build Owner approval/source pin',
        'existing_rc8_audit_git_blob':git_blob(rc8_code),
        'input_exact_git_blobs':rc8['input_git_blobs'],
        'source_fingerprint_historical':ticket['source_fingerprint'],
        'source_ferry_snapshot_sha256':ticket['snapshot_sha256'],
        'historical_compiled_RR_commit_NOT_current_build_authority':HISTORIC_RR_BUILD_COMMIT,
        'specimen_files_verified_at_RC4':6,
        'read_only_production_hand_off':True,
        'build_permitted':False,
        'release_permitted':False,
        'legacy_ci_direct_reuse_permitted':False,
        'status':'HOLD_CI_HANDOFF_REVIEW_ONLY',
        'build_recipe_DATA_NOT_EXECUTED':ticket['reviewed_command_NOT_EXECUTED'],
        'needed_before_later_build_approval':[
            'current source revision and complete original Source Ferry archive verification on future host',
            'fresh RC4 source-stage and manual ticket validation on that exact source',
            'explicit Owner approval for the specific debug-only build and cost/quota use',
            'free eligible host, SDK34 BuildTools34 Gradle8.9 and JDK17 provenance',
            'separate Owner-reviewed GitHub Actions environment reviewer protections (if using CI)',
            'CI workflow must have no push/schedule trigger; no Owner flag from user-controlled inputs',
            'ephemeral debug signing policy and no production keystore or release path',
            'fresh PPF build artifact+TOOL002 structure and independent Donkey postconditions',
        ],
        'safety':{'ci_workflow_created_or_activated':False,'ci_dispatched':False,'gradle_executed':False,'source_modified':False,'no_new_approval_authority':True,'grandpa_contacted':False},
        'next':'Do not make active .github/workflows file or dispatch; this packet is only for future separately authorized review.',
    }

def main(argv=None)->int:
    p=argparse.ArgumentParser(description='RC9 readonly CI handoff preview; ALWAYS HOLD')
    for k in ('rc8-code','historic-workflow','ticket-code','ticket-json','gradle-station','output'):
        p.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args(argv)
    if a.output.exists():
        p.error('Cannot overwrite any receipt')
    try:
        inputs=[bounded_bytes(getattr(a,k.replace('-','_'))) for k in ('rc8-code','historic-workflow','ticket-code','ticket-json','gradle-station')]
        result=inspect(*inputs)
    except PreviewHold as e:
        print('HOLD_INPUT_FAILURE: '+str(e))
        return 2
    result['recorded_utc']=datetime.now(timezone.utc).isoformat()
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf8')
    print(result['status'])
    return 0 # successful evidence-only HOLD, NEVER permission to build

if __name__=='__main__':
    raise SystemExit(main())
