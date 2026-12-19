#!/usr/bin/env python3
"""Additive S9 Hands -> Pocket Pockin' Finger binding (isolated candidate).

NOT a controller, cloud admission service, background receiver, installation, or
live callable chat hook. Uses *unchanged* S9 Core transport and *unchanged* PPF.
Only one proposed, read-only, zero-payload local recipe check is supported.
The live gpos_core_jobs constraint still forbids this new action on S9.
"""
from __future__ import annotations

import dataclasses
import datetime as dt
import hashlib
import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import uuid

S9_SHA = '003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799'
PPF_SHA = 'e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b'
RECIPE_NAME = 'GPOS_Froggy_v02_OneStep_Termux_Bake_SDK35_HASH_FIX01_2026-11-05.sh'
RECIPE_SHA = '9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51'
RECIPE_BYTES = 153279
PROPOSED_ACTION = 'LIL_BAKER_PREFLIGHT'
PROPOSED_RESULT = 'LIL_BAKER_RECIPE_INSPECT_OK'
RECEIPT_DIR = 'receipts'
MANIFEST = {
    'schema': 1,
    'name': 'GPOS Froggy v0.2 / approved Lil Baker recipe read-only inspection',
    'actions': {'inspect': {
        'command': ['sha256sum', RECIPE_NAME],
        'working_dir': '.',
        'timeout_seconds': 20,
        'artifacts': [RECIPE_NAME],
    }},
}


class Hold(ValueError):
    pass


@dataclasses.dataclass(frozen=True)
class LocalPins:
    """Local trusted configuration; these paths MUST NOT come from a Core payload."""
    s9_client: pathlib.Path
    ppf: pathlib.Path
    project: pathlib.Path


def sha(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def plain_file(path: pathlib.Path, expected: str, label: str) -> None:
    if path.is_symlink() or not path.is_file() or sha(path) != expected:
        raise Hold('HOLD_' + label + '_SHA_OR_FILE')


def load_s9_client(pins: LocalPins):
    plain_file(pins.s9_client, S9_SHA, 'S9_CLIENT')
    spec = importlib.util.spec_from_file_location('gpos_original_s9_hands_pinned', pins.s9_client)
    if spec is None or spec.loader is None:
        raise Hold('HOLD_S9_IMPORT')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if module.ALLOWED != frozenset(('PING', 'TOOLS')):
        raise Hold('HOLD_S9_ALLOWLIST_DRIFT')
    return module


def check_project(pins: LocalPins) -> None:
    root = pins.project
    if root.is_symlink() or not root.is_dir():
        raise Hold('HOLD_PROJECT_DIRECTORY')
    manifest_path = root / '.ppf.json'
    recipe = root / RECIPE_NAME
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise Hold('HOLD_PPF_MANIFEST_MISSING_OR_LINKED')
    try:
        actual = json.loads(manifest_path.read_text(encoding='utf-8'))
    except (OSError, ValueError, UnicodeError) as exc:
        raise Hold('HOLD_PPF_MANIFEST_PARSE') from exc
    if actual != MANIFEST or type(actual) is not dict:
        raise Hold('HOLD_PPF_MANIFEST_POLICY')
    plain_file(recipe, RECIPE_SHA, 'FROGGY_RECIPE')
    if recipe.stat().st_size != RECIPE_BYTES:
        raise Hold('HOLD_FROGGY_RECIPE_SIZE')
    plain_file(pins.ppf, PPF_SHA, 'ORIGINAL_PPF')
    receipts = root / RECEIPT_DIR
    if receipts.is_symlink() or receipts.exists() and not receipts.is_dir():
        raise Hold('HOLD_RECEIPTS_UNSAFE')
    if receipts.exists() and receipts.resolve().parent != root.resolve():
        raise Hold('HOLD_RECEIPTS_ESCAPE')


def validated_job_id(row: dict) -> str:
    if type(row) is not dict or type(row.get('id')) is not str:
        raise Hold('HOLD_JOB_ID')
    try:
        uid = uuid.UUID(row['id'])
        if str(uid) != row['id'] or uid.version != 4:
            raise ValueError('job not canonical uuid4')
    except (TypeError, AttributeError, ValueError, KeyError) as exc:
        raise Hold('HOLD_JOB_ID') from exc
    return row['id']


def check_envelope(row: dict, *, now=None):
    job_id = validated_job_id(row)
    if set(row) != {'id', 'action', 'payload', 'created_at'}:
        raise Hold('HOLD_JOB_ENVELOPE')
    raw_time = row['created_at']
    if not isinstance(raw_time, str) or len(raw_time) > 44:
        raise Hold('HOLD_JOB_TIME')
    try:
        created = dt.datetime.fromisoformat(raw_time.replace('Z', '+00:00'))
    except ValueError as exc:
        raise Hold('HOLD_JOB_TIME') from exc
    if created.tzinfo is None or created.utcoffset() != dt.timedelta(0):
        raise Hold('HOLD_JOB_TIME')
    now = now or dt.datetime.now(dt.timezone.utc)
    age = (now - created).total_seconds()
    if not (-30 <= age <= 300):
        raise Hold('HOLD_JOB_EXPIRED_OR_FUTURE')
    if type(row['action']) is not str or type(row['payload']) is not dict or row['payload'] != {}:
        raise Hold('HOLD_ACTION_OR_PAYLOAD')
    return job_id, row['action']


def inspect_with_original_ppf(job_id: str, pins: LocalPins) -> dict:
    check_project(pins)
    dst = pins.project / RECEIPT_DIR / (job_id + '-ppf-inspect.json')
    if dst.is_symlink() or dst.exists():
        raise Hold('HOLD_EXISTING_RECEIPT_NO_OVERWRITE')
    cmd = [sys.executable, str(pins.ppf), '--project', str(pins.project), '--action', 'inspect',
           '--manifest', '.ppf.json', '--receipt', f'{RECEIPT_DIR}/{job_id}-ppf-inspect.json']
    try:
        result = subprocess.run(cmd, cwd=pins.project, shell=False, capture_output=True,
                                text=True, timeout=35, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise Hold('HOLD_PPF_PROCESS_FAILED') from exc
    if result.returncode != 0 or not dst.is_file() or dst.is_symlink():
        raise Hold('HOLD_PPF_INSPECT_FAILED')
    try:
        receipt = json.loads(dst.read_text(encoding='utf-8'))
    except (OSError, ValueError, UnicodeError) as exc:
        raise Hold('HOLD_PPF_RECEIPT_INVALID') from exc
    expected_artifact = [{'path': RECIPE_NAME, 'bytes': RECIPE_BYTES, 'sha256': RECIPE_SHA}]
    if (receipt.get('ppf_version') != '0.1.0' or receipt.get('action') != 'inspect' or
        receipt.get('exit_code') != 0 or receipt.get('artifacts') != expected_artifact or
        receipt.get('stdout_tail', '').strip() != f'{RECIPE_SHA}  {RECIPE_NAME}' or
        receipt.get('stderr_tail') != ''):
        raise Hold('HOLD_PPF_RECEIPT_MISMATCH')
    # A file changing while the original PPF executes is not accepted as success.
    check_project(pins)
    return {'status': PROPOSED_RESULT, 'recipe_sha256': RECIPE_SHA,
            'recipe_bytes': RECIPE_BYTES, 'ppf_receipt_sha256': sha(dst),
            'ppf_version': '0.1.0', 'action': 'inspect',
            'apk_built': False, 'installed': False, 'signed': False}


def run_once(pins: LocalPins, key: pathlib.Path, *, post, now=None) -> str:
    """One existing signed Core poll/receipt; caller owns activation and Owner auth.

    For bench QA, `post` is a fake transport. No real cloud call occurs in tests.
    This entrypoint is intentionally not attached to a background loop or CLI.
    """
    s9 = load_s9_client(pins)
    code, job = post('/poll', {}, key)
    if code == 204:
        return 'S9_HANDS_NO_JOB'
    if code != 200:
        raise Hold('HOLD_CORE_POLL_RESPONSE')
    # Core has ALREADY claimed this job. Whenever its UUID is valid, send a
    # matching failure receipt rather than leaving an unsafe claimed job stuck.
    job_id = validated_job_id(job)
    try:
        job_id, action = check_envelope(job, now=now)
        if action in s9.ALLOWED:
            receipt = {'id': job_id, 'ok': True, 'result': s9.offline_actions(action)}
        elif action == PROPOSED_ACTION:
            output = inspect_with_original_ppf(job_id, pins)
            receipt = {'id': job_id, 'ok': True, 'result': output}
        else:
            receipt = {'id': job_id, 'ok': False, 'error': 'S9_HANDS_ACTION_NOT_ALLOWED'}
    except (Hold, s9.Hold) as exc:
        receipt = {'id': job_id, 'ok': False, 'error': str(exc)}
    code, answer = post('/receipt', receipt, key)
    if code != 200 or answer != {'status': 'RECORDED'}:
        raise Hold('HOLD_RECEIPT_NOT_ACKNOWLEDGED')
    return ('S9_HANDS_RECEIPT_SENT' if receipt['ok'] else 'S9_HANDS_REJECTED_OR_HELD')


if __name__ == '__main__':
    print('SOURCE_ONLY: no automatic polling, cloud action admission or S9 installation')
