#!/data/data/com.termux/files/usr/bin/python3
"""GPOS existing Job003/Core -> existing PPF v0.1: one bounded source-inspect action.

No Lil Baker/Froggy recipe, no build, sign, install, arbitrary action, or daemon.
Source-only additive local adapter; requires authorized foreground startup on S9.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import time
import uuid

ACTION = 'PPF_SELF_INSPECT'
DISK_ACTION = 'PPF_DISK_STATUS'
DISK_MANIFEST_NAME = '.ppf-disk-status-v01.json'
DISK_RECIPE_SHA = '2b5bb54db47e99317ed160b9c04d23bb155b931e0e5c448f54f5447870edc663'
DISK_RECIPE_BYTES = b'{\n  "schema": 1,\n  "name": "GPOS S9 PPF Disk Status / read-only candidate / no live admission",\n  "actions": {\n    "inspect": {\n      "command": ["df", "-k", "."],\n      "working_dir": ".",\n      "timeout_seconds": 10,\n      "artifacts": []\n    }\n  }\n}\n'
DEVICE = 'core-d881358430718cbea4afcb19'
CLIENT_SHA = '003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799'
PPF_SHA = 'e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b'
DIR_NAME = 'PPF_v0_1'
MANIFEST_NAME = '.ppf-source-inspect-v01.json'
RECEIPT_DIR = 'receipts'
MANIFEST = {
    'schema': 1,
    'name': 'GPOS S9 exact PPF source inspection only / not Froggy or bakery',
    'actions': {'inspect': {'command': ['sha256sum', 'ppf.py'], 'working_dir': '.',
                            'timeout_seconds': 20, 'artifacts': ['ppf.py']}}
}
MAX_RECEIPT_BYTES = 8192

class Hold(Exception):
    pass


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as inp:
        for chunk in iter(lambda: inp.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


def check_file(path: Path, sha: str, size: int, label: str):
    if path.is_symlink() or not path.is_file() or path.stat().st_size != size or digest(path) != sha:
        raise Hold('HOLD_' + label + '_PIN')
    if not stat.S_ISREG(path.stat().st_mode):
        raise Hold('HOLD_' + label + '_TYPE')


def local_paths(home: Path):
    home = home.resolve()
    hands = home / 'GPOS' / 'Hands'
    root = hands / DIR_NAME
    for p in (home / 'GPOS', hands, root):
        if p.is_symlink() or not p.is_dir():
            raise Hold('HOLD_WORKSHOP_PATH')
    source = root / 'ppf.py'
    client = hands / 's9_job003_core_client_v01.py'
    check_file(source, PPF_SHA, 3780, 'ORIGINAL_PPF')
    check_file(client, CLIENT_SHA, 7464, 'ORIGINAL_CLIENT')
    # No trust in file names alone. The key verifier is the original signed client.
    return hands, root, source, client


def prepare_manifest(root: Path):
    path = root / MANIFEST_NAME
    raw = (json.dumps(MANIFEST, sort_keys=True, separators=(',', ':'), ensure_ascii=True) + '\n').encode('ascii')
    if path.is_symlink() or (path.exists() and (not path.is_file() or path.read_bytes() != raw)):
        raise Hold('HOLD_EXISTING_MANIFEST_CONFLICT')
    if not path.exists():
        flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, 'O_NOFOLLOW', 0)
        try:
            fd = os.open(path, flags, 0o600)
        except FileExistsError as exc:
            raise Hold('HOLD_MANIFEST_RACE') from exc
        with os.fdopen(fd, 'wb') as f:
            f.write(raw)
        if path.read_bytes() != raw:
            raise Hold('HOLD_MANIFEST_WRITE')
    return path


def run_inspect(root: Path, source: Path, jobid: str) -> dict:
    prepare_manifest(root)
    receipts = root / RECEIPT_DIR
    if receipts.is_symlink() or (receipts.exists() and not receipts.is_dir()):
        raise Hold('HOLD_RECEIPT_DIR')
    receipts.mkdir(mode=0o700, exist_ok=True)
    output = receipts / (jobid + '-selfinspect.json')
    if output.exists() or output.is_symlink():
        raise Hold('HOLD_RECEIPT_REPLAY')
    cmd = [sys.executable, str(source), '--project', str(root), '--action', 'inspect',
           '--manifest', MANIFEST_NAME, '--receipt', f'{RECEIPT_DIR}/{jobid}-selfinspect.json']
    try:
        process = subprocess.run(cmd, cwd=root, shell=False, text=True,
                                 capture_output=True, timeout=35, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise Hold('HOLD_PPF_EXECUTION') from exc
    if process.returncode or not output.is_file() or output.is_symlink() or output.stat().st_size > MAX_RECEIPT_BYTES:
        raise Hold('HOLD_PPF_RECEIPT_NOT_WRITTEN')
    try:
        report = json.loads(output.read_text('utf-8'))
    except (OSError, ValueError, UnicodeError) as exc:
        raise Hold('HOLD_PPF_RECEIPT_INVALID') from exc
    if (report.get('ppf_version') != '0.1.0' or report.get('action') != 'inspect'
            or report.get('exit_code') != 0 or report.get('stderr_tail') != ''
            or report.get('stdout_tail', '').strip() != PPF_SHA + '  ppf.py'
            or report.get('artifacts') != [{'path': 'ppf.py', 'bytes': 3780, 'sha256': PPF_SHA}]):
        raise Hold('HOLD_PPF_RECEIPT_MISMATCH')
    check_file(source, PPF_SHA, 3780, 'ORIGINAL_PPF_POST')
    return {'status': 'S9_PPF_SELF_INSPECT_OK', 'device_id': DEVICE,
            'ppf_version': '0.1.0', 'action': 'inspect', 'artifact_sha256': PPF_SHA,
            'ppf_receipt_sha256': digest(output), 'apk_built': False,
            'signed': False, 'installed': False}



def prepare_disk_manifest(root: Path):
    """Stage ONLY the exact, owner-qualified fixed read-only PPF recipe."""
    raw = DISK_RECIPE_BYTES
    if hashlib.sha256(raw).hexdigest() != DISK_RECIPE_SHA:
        raise Hold('HOLD_DISK_RECIPE_PIN')
    path = root / DISK_MANIFEST_NAME
    if path.is_symlink() or (path.exists() and (not path.is_file() or path.read_bytes() != raw)):
        raise Hold('HOLD_DISK_MANIFEST_CONFLICT')
    if not path.exists():
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os,'O_NOFOLLOW',0),0o600)
        with os.fdopen(fd,'wb') as f:
            f.write(raw)
    if path.read_bytes() != raw or path.stat().st_mode & 0o077:
        raise Hold('HOLD_DISK_MANIFEST_POST')
    return path


def run_disk_status(root: Path, source: Path, jobid: str) -> dict:
    """Run original pinned PPF with df -k ., shell=False. No remote shell text."""
    import re
    check_file(source, PPF_SHA, 3780, 'ORIGINAL_PPF_PRE')
    prepare_disk_manifest(root)
    receipts = root / RECEIPT_DIR
    if receipts.is_symlink() or (receipts.exists() and not receipts.is_dir()):
        raise Hold('HOLD_RECEIPT_DIR')
    receipts.mkdir(mode=0o700, exist_ok=True)
    output = receipts / (jobid + '-disk-status.json')
    if output.exists() or output.is_symlink():
        raise Hold('HOLD_RECEIPT_REPLAY')
    cmd = [sys.executable, str(source), '--project', str(root), '--action', 'inspect',
           '--manifest', DISK_MANIFEST_NAME, '--receipt', f'{RECEIPT_DIR}/{jobid}-disk-status.json']
    try:
        run = subprocess.run(cmd, cwd=root, shell=False, capture_output=True, text=True,
                             timeout=25, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise Hold('HOLD_DISK_PPF_EXECUTION') from exc
    if run.returncode != 0 or output.is_symlink() or not output.is_file() or output.stat().st_size > MAX_RECEIPT_BYTES:
        raise Hold('HOLD_DISK_PPF_RECEIPT')
    try:
        report = json.loads(output.read_text('utf-8'))
    except (OSError, ValueError, UnicodeError) as exc:
        raise Hold('HOLD_DISK_PPF_JSON') from exc
    data = report.get('stdout_tail', '')
    if (report.get('ppf_version') != '0.1.0' or report.get('schema') != 1 or
        report.get('project') != 'GPOS S9 PPF Disk Status / read-only candidate / no live admission' or
        report.get('action') != 'inspect' or report.get('exit_code') != 0 or
        report.get('stderr_tail') != '' or report.get('artifacts') != [] or
        type(data) is not str or len(data) > 1500):
        raise Hold('HOLD_DISK_PPF_RECEIPT_MISMATCH')
    # Coreutils df -k returns a fixed-size summary. Reject unrecognised formats
    # rather than accidentally accepting command injection or unrelated text.
    lines = data.splitlines()
    if len(lines) != 2 or not re.search(r'\b(?:1K-blocks|1024-blocks)\b',lines[0]):
        raise Hold('HOLD_DISK_DF_FORMAT')
    match = re.fullmatch(r'\S+\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)%\s+.+',lines[1])
    if match is None:
        raise Hold('HOLD_DISK_DF_FORMAT')
    total,used,available,pct = map(int,match.groups())
    if not 0 <= used <= total or not 0 <= available <= total or not 0 <= pct <= 100:
        raise Hold('HOLD_DISK_DF_VALUES')
    check_file(source, PPF_SHA, 3780, 'ORIGINAL_PPF_POST')
    return {'status':'S9_PPF_DISK_STATUS_OK','device_id':DEVICE,
            'total_kib':total,'used_kib':used,'available_kib':available,
            'used_percent':pct,'ppf_receipt_sha256':digest(output),
            'apk_built':False,'signed':False,'installed':False}


def validate_job(job, now: dt.datetime | None = None) -> tuple[str, str]:
    if not isinstance(job, dict) or type(job.get('id')) is not str:
        raise Hold('HOLD_JOB_ID')
    try:
        u = uuid.UUID(job['id'])
    except ValueError as exc:
        raise Hold('HOLD_JOB_ID') from exc
    if u.version != 4 or str(u) != job['id']:
        raise Hold('HOLD_JOB_ID')
    jobid = job['id']
    if set(job) != {'id', 'action', 'payload', 'created_at'}:
        raise Hold('HOLD_JOB_ENVELOPE')
    if type(job['payload']) is not dict or job['payload'] != {}:
        raise Hold('HOLD_PAYLOAD')
    if type(job['action']) is not str:
        raise Hold('HOLD_ACTION')
    try:
        created = dt.datetime.fromisoformat(job['created_at'].replace('Z', '+00:00'))
    except (AttributeError, ValueError, TypeError) as exc:
        raise Hold('HOLD_TIME') from exc
    if created.tzinfo is None or created.utcoffset() != dt.timedelta(0):
        raise Hold('HOLD_TIMEZONE')
    age = ((now or dt.datetime.now(dt.timezone.utc)) - created).total_seconds()
    if not (-30 <= age <= 300):
        raise Hold('HOLD_JOB_TIME_WINDOW')
    return jobid, job['action']


def load_original_client(file: Path):
    check_file(file, CLIENT_SHA, 7464, 'ORIGINAL_CLIENT')
    spec = importlib.util.spec_from_file_location('gpos_original_core_s9_ppf_selfinspect', file)
    if spec is None or spec.loader is None:
        raise Hold('HOLD_CLIENT_IMPORT')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if module.DEVICE != DEVICE or module.ALLOWED != frozenset(('PING', 'TOOLS')):
        raise Hold('HOLD_CLIENT_ACTIONS_CHANGED')
    return module


def poll_once(root: Path, source: Path, client, key: Path, post) -> str:
    code, job = post('/poll', {}, key)
    if code == 204:
        return 'S9_PPF_SESSION_NO_JOB'
    if code != 200 or type(job) is not dict:
        raise Hold('HOLD_CORE_RESPONSE')
    # Core already claimed. For a parseable id, send a fail receipt on rejection.
    try:
        u = uuid.UUID(str(job.get('id')))
        jobid = str(u)
        if u.version != 4 or jobid != job.get('id'):
            raise ValueError('invalid canonical UUID4')
    except (ValueError, TypeError) as exc:
        raise Hold('HOLD_CLAIMED_BAD_ID') from exc
    try:
        _, action = validate_job(job)
        if action == ACTION:
            result = run_inspect(root, source, jobid)
        elif action == DISK_ACTION:
            result = run_disk_status(root, source, jobid)
        elif action == 'PING':
            result = client.offline_actions('PING')
        else:
            raise Hold('HOLD_ACTION_NOT_ADMITTED')
        receipt = {'id': jobid, 'ok': True, 'result': result}
    except Hold as exc:
        receipt = {'id': jobid, 'ok': False, 'error': str(exc)}
    code, reply = post('/receipt', receipt, key)
    if code != 200 or reply != {'status': 'RECORDED'}:
        raise Hold('HOLD_CLOUD_RECEIPT')
    return 'S9_PPF_RECEIPT_SENT' if receipt['ok'] else 'S9_PPF_REJECTED_RECEIPT_SENT'


def session(home: Path, max_seconds: int = 600, interval: int = 30, post=None, sleep=time.sleep):
    if max_seconds != 600 or interval != 30:
        raise Hold('HOLD_SESSION_SCOPE')
    hands, root, source, original = local_paths(home)
    client = load_original_client(original)
    key = client.private_key_location(home)
    if post is None:
        post = client.core_post
    # Must qualify a genuine PPF inspection before opening remote polling.
    local_receipt = run_inspect(root, source, 'bootstrap-' + uuid.uuid4().hex)
    if local_receipt['status'] != 'S9_PPF_SELF_INSPECT_OK':
        raise Hold('HOLD_LOCAL_PREFLIGHT')
    print('S9_PPF_LOCAL_INSPECT_OK', flush=True)
    print('S9_PPF_SESSION_STARTED', flush=True)
    deadline = time.monotonic() + max_seconds
    polls = 0
    failures = 0
    while time.monotonic() < deadline and polls < 20:
        try:
            polls += 1
            outcome = poll_once(root, source, client, key, post)
            print(outcome, flush=True)
            if outcome == 'S9_PPF_RECEIPT_SENT':
                return 'S9_PPF_SESSION_SUCCESS'
            if outcome == 'S9_PPF_REJECTED_RECEIPT_SENT':
                raise Hold('HOLD_REJECTED_JOB')
            failures = 0
        except (client.Hold, OSError, ValueError) as exc:
            failures += 1
            if failures >= 2:
                raise Hold('HOLD_REPEAT_CORE_ERROR') from exc
        sleep(interval)
    return 'S9_PPF_SESSION_FINISHED_NO_JOB'


def main(argv=None):
    parser = argparse.ArgumentParser(description='S9 original PPF self-inspection work order, Stage 10')
    parser.add_argument('--session', action='store_true')
    args = parser.parse_args(argv)
    if not args.session:
        print('SOURCE_ONLY: requires explicit --session; no daemon or APK operation')
        return 0
    try:
        print(session(Path.home()))
    except (Hold, OSError, ValueError) as exc:
        print('S9_PPF_HOLD=' + str(exc), file=sys.stderr)
        return 45
    return 0

if __name__ == '__main__':
    sys.exit(main())
