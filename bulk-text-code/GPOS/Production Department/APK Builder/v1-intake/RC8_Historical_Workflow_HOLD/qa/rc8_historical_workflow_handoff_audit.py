#!/usr/bin/env python3
"""Universal APK Builder RC8: static read-only historic R&R workflow handoff audit.

Does not compile, dispatch, install, approve, change a branch or create an
execution gate. Validates one SHA-pinned historic workflow *as evidence* against
an already-existing RC4 Owner-HOLD ticket. Caller must supply local files.
This is QA for deciding whether the historic workflow may be DIRECTLY reused:
never substitutes for the original PPF, Source Ferry or actual Owner approval.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone

SCHEMA = 'gpos.apkbuilder.rc8.readonly-ci-handoff-audit/1'
EXPECTED_BLOBS = {
    'historic_workflow': 'd00420420d7fc74f619e98a235ad4cadfbc30e29',
    'original_ticket_code': '380713671abfcab11ce0fb555734c0db0fd01ad5',
    'original_ticket_receipt': '5112900d9ed9b926b95cf9d538fe79feeb977a3d',
    'gradle_station': 'cf048f55036093f68ba445545d1060dd56d86d0f',
}
EXPECTED_SOURCE_FINGERPRINT = '9f415b765f312752cfb685ad9ba419e9004891024b511b69d2ebda9b359454e3'
EXPECTED_SOURCE_SNAPSHOT = 'd4a02616daec1365ed86bfe347e21f7a3d13a7158ecda3053c0a1dff630899ec'


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()


def inspect(historic_workflow: bytes, ticket_code: bytes, ticket_receipt: bytes, gradle_station: bytes) -> dict:
    inputs = dict(historic_workflow=historic_workflow, original_ticket_code=ticket_code,
                  original_ticket_receipt=ticket_receipt, gradle_station=gradle_station)
    observed = {k: blob_sha(v) for k, v in inputs.items()}
    result = {
        'schema': SCHEMA,
        'project': 'Universal APK Builder 1.0',
        'specimen_not_project': 'R&R File Rescuers sacrificial Android v0.1',
        'input_git_blobs': observed,
        'input_pins_exact': {k: observed[k] == expected for k, expected in EXPECTED_BLOBS.items()},
        'read_only': True,
        'not_a_runtime_or_compiler': True,
        'not_owner_approval': True,
        'build_executed': False,
        'ci_dispatched': False,
    }
    if not all(result['input_pins_exact'].values()):
        result.update(status='HOLD_CHANGED_OR_MISSING_SOURCE_EVIDENCE', reasons=['PIN_MISMATCH'])
        return result
    try:
        work = historic_workflow.decode('utf-8')
        code = ticket_code.decode('utf-8')
        station = gradle_station.decode('utf-8')
        ticket = json.loads(ticket_receipt)
    except (ValueError, UnicodeError) as e:
        result.update(status='HOLD_UNREADABLE_EVIDENCE', reasons=[type(e).__name__])
        return result

    # These facts are valid for the exact pinned historic Git blob, *not* a YAML
    # parser or an audit of arbitrary workflow files. Report them, never execute.
    checks = {
        'historic_push_trigger_present': '\n  push:\n' in work,
        'historic_dispatch_trigger_present': '\n  workflow_dispatch:' in work,
        'original_ppf_direct_build_present': 'python3 ppf-lab/ppf.py' in work and '--action build' in work,
        'historic_sha256_source_pin_absent': 'sha256sum -c' not in work and 'source_fingerprint' not in work,
        'historic_owner_condition_absent': 'OWNER_APPROVED' not in work and 'owner_build_authorized' not in work,
        'current_ticket_has_source_binding': all(x in code for x in (
            'source_fingerprint', 'stage_receipt', 'snapshot_sha256', 'SOURCE_HASH_HOLD',
            "'owner_build_authorized':False")),
        'ticket_snapshot_matches_pinned_original': ticket.get('snapshot_sha256') == EXPECTED_SOURCE_SNAPSHOT,
        'ticket_fingerprint_matches_pinned_original': ticket.get('source_fingerprint') == EXPECTED_SOURCE_FINGERPRINT,
        'ticket_denies_execution': ticket.get('decision') == 'HOLD_BUILD_APPROVAL_REQUIRED'
            and ticket.get('owner_build_authorized') is False
            and ticket.get('build_executed') is False
            and ticket.get('release_authorized') is False,
        'gradle_station_separate_from_source_and_ppf': 'No network, subprocess, device, CI, installation or Android build' in station
            and 'source_fingerprint' not in station,
    }
    result['checks'] = checks
    result['reasons'] = [name for name, passed in checks.items() if not passed]
    if result['reasons']:
        result['status'] = 'HOLD_INCONSISTENT_PROTECTED_HISTORY'
    else:
        # Positive finding is identifying a dangerous bridge and keeping it
        # CLOSED, never a successful build/approval.
        result['status'] = 'HOLD_UNGUARDED_HISTORICAL_WORKFLOW_NOT_REUSABLE_DIRECTLY'
    result['new_build_permitted'] = False
    result['next'] = ('Retain original source-pinned RC4 approval ticket and separately approve '
        'any future bounded build. Do not copy/dispatch historical workflow unchanged.')
    return result


def main() -> int:
    p = argparse.ArgumentParser(description='Read-only SHA-pinned historic R&R workflow check')
    for key in ('historic-workflow', 'original-ticket-code', 'original-ticket-receipt', 'gradle-station'):
        p.add_argument('--' + key, required=True, type=Path)
    p.add_argument('--output', required=True, type=Path)
    a = p.parse_args()
    if a.output.exists():
        p.error('Refuse overwrite existing evidence')
    try:
        data = [getattr(a, key.replace('-', '_')).read_bytes() for key in
                ('historic-workflow', 'original-ticket-code', 'original-ticket-receipt', 'gradle-station')]
    except OSError as ex:
        p.error(f'Input unavailable: {ex}')
    result = inspect(*data)
    result['observed_utc'] = datetime.now(timezone.utc).isoformat()
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    print(result['status'])
    return 0 if result['status'] == 'HOLD_UNGUARDED_HISTORICAL_WORKFLOW_NOT_REUSABLE_DIRECTLY' else 2

if __name__ == '__main__':
    raise SystemExit(main())
