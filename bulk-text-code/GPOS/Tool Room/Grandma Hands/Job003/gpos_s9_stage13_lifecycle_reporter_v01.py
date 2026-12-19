#!/data/data/com.termux/files/usr/bin/python3
"""GPOS Job003 Stage13: signed, device-local S9 receiver lifecycle evidence.

SOURCE CANDIDATE, NOT INSTALLED. Calls only existing device RSA signer and the
proposed exact /hands-s9/lifecycle Core route. Does NOT start the worker, remove
STOP, enqueue jobs, authenticate a ChatGPT user, or grant shell commands.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import stat
import sys
import time
import urllib.error
import urllib.request
import uuid

DEVICE = 'core-d881358430718cbea4afcb19'
CLIENT_SHA = '003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799'
CLIENT_LEN = 7464
SOURCE_PINS = (
    ('Auto/s9_job003_ppf_auto_worker_v02.sh', '074c642aff518884af452c1cbe89a7428c94a721eae881f0dfb785e133e49e49',3873),
    ('PPF_v0_1/gpos_s9_ppf_selfinspect_v02.py','200cd3515576380bc65dc0ffa88e61302e5acf95b275d2ebe3a3b926ea3bd10d',14091),
    ('PPF_v0_1/ppf.py','e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b',3780),
)
CORE_ROUTE = '/hands-s9/lifecycle'
SCHEMA = 'gpos/s9-lifecycle/1'
PROOF = {
    'READY': 'LOCK_PID_ALIVE_STOP_ABSENT_SHIFT_STARTED',
    'STOP_VERIFIED': 'STOP_0600_LOCK_ABSENT_ENABLE_ABSENT_SHIFT_STOPPED',
}
class Hold(Exception):
    pass

def pin(path: Path, sha: str, length: int) -> None:
    if (path.is_symlink() or not path.is_file() or path.stat().st_size != length or
            hashlib.sha256(path.read_bytes()).hexdigest() != sha):
        raise Hold('ORIGINAL_CLIENT_PIN')

def canonical_uuid4(value: str) -> str:
    try:
        parsed = uuid.UUID(value)
        if parsed.version != 4 or str(parsed) != value:
            raise ValueError()
    except (TypeError, ValueError, AttributeError) as exc:
        raise Hold('SESSION_ID_NOT_CANONICAL_UUID4') from exc
    return value

def fresh_worker_log(log: Path, offset: int, marker: str) -> bool:
    if (log.is_symlink() or not log.is_file() or offset < 0 or
            log.stat().st_size < offset or log.stat().st_size > 65536):
        return False
    with log.open('rb') as f:
        f.seek(offset)
        data = f.read(65537)
    if len(data) > 65536:
        return False
    return any(re.fullmatch(rb'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ '+marker.encode(), line)
               for line in data.splitlines())

def safe_dir(path: Path, label: str) -> None:
    if path.is_symlink() or not path.is_dir() or path.stat().st_uid != os.getuid():
        raise Hold(label)

def local_evidence(home: Path, phase: str, pid: int, offset: int) -> None:
    h = home / 'GPOS' / 'Hands'
    a = h / 'Auto'
    p = h / 'PPF_v0_1'
    for d in (home/'GPOS',h,a,p):
        safe_dir(d, 'WORKSHOP_PATH')
    if stat.S_IMODE(a.stat().st_mode) != 0o700:
        raise Hold('AUTO_DIRECTORY_MODE')
    for name, sha, length in SOURCE_PINS:
        check_source=(h/name)
        if (check_source.is_symlink() or not check_source.is_file() or
            check_source.stat().st_size!=length or
            hashlib.sha256(check_source.read_bytes()).hexdigest()!=sha):
            raise Hold('ACTIVE_SOURCE_PIN')
    stop,lock,enable,log = (a/x for x in ('STOP','LOCK','OWNER_BOOT_ENABLE','worker.log'))
    if enable.exists() or enable.is_symlink():
        raise Hold('BOOT_ENABLE_PRESENT')
    if phase == 'READY':
        if stop.exists() or stop.is_symlink():
            raise Hold('STOP_PREVENTS_READY')
        pid_path = lock/'pid'
        if (lock.is_symlink() or not lock.is_dir() or pid_path.is_symlink()
                or not pid_path.is_file() or pid_path.read_text().strip() != str(pid)):
            raise Hold('WORKER_LOCK_PID')
        try:
            os.kill(pid,0)
        except OSError as exc:
            raise Hold('WORKER_NOT_ALIVE') from exc
        marker = 'SHIFT_STARTED'
    elif phase == 'STOP_VERIFIED':
        if (not stop.is_file() or stop.is_symlink() or stop.stat().st_size != 0 or
                stat.S_IMODE(stop.stat().st_mode) != 0o600):
            raise Hold('STOP_NOT_RESTORED')
        if lock.exists() or lock.is_symlink():
            raise Hold('WORKER_LOCK_PRESENT')
        marker = 'SHIFT_STOPPED'
    else:
        raise Hold('PHASE_NOT_ALLOWED')
    if not fresh_worker_log(log,offset,marker):
        raise Hold('FRESH_WORKER_LOG_MARKER_MISSING')

def original_client(home: Path):
    path = home/'GPOS'/'Hands'/'s9_job003_core_client_v01.py'
    pin(path,CLIENT_SHA,CLIENT_LEN)
    spec = importlib.util.spec_from_file_location('gpos_pinned_original_s9_core', path)
    if spec is None or spec.loader is None:
        raise Hold('ORIGINAL_CLIENT_IMPORT')
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if mod.DEVICE != DEVICE:
        raise Hold('ORIGINAL_CLIENT_IDENTITY')
    return mod

def submit_lifecycle(mod, key: Path, payload: dict, opener=None, clock=None, nonce_factory=None):
    """Reuse original core client signing; route is fixed, never caller-selected."""
    body=mod.json_bytes(payload)
    if len(body)>512:
        raise Hold('LIFECYCLE_BODY_TOO_LARGE')
    tick = int((clock or time.time)()*1000)
    if tick < 1700000000000:
        raise Hold('DEVICE_CLOCK_UNSAFE')
    ts=str(tick)
    nonce=(nonce_factory or (lambda: __import__('secrets').token_hex(16)))()
    if type(nonce)!=str or not re.fullmatch(r'[0-9a-f]{32}',nonce):
        raise Hold('NONCE_INVALID')
    sig=mod.signature('POST',CORE_ROUTE,body,ts,nonce,key)
    request=urllib.request.Request(mod.CORE+CORE_ROUTE,data=body,method='POST',headers={
        'Content-Type':'application/json','x-core-device':DEVICE,
        'x-core-ts':ts,'x-core-nonce':nonce,'x-core-signature':sig,
    })
    opener=opener or urllib.request.build_opener(mod.NoRedirect())
    try:
        with opener.open(request,timeout=12) as response:
            status=response.status
            raw=response.read(1025)
    except (OSError, urllib.error.URLError, TimeoutError) as exc:
        raise Hold('CORE_LIFECYCLE_REQUEST_FAILED') from exc
    if status!=200 or len(raw)>1024:
        raise Hold('LIFECYCLE_HTTP_NOT_ACK')
    try:
        reply=json.loads(raw)
    except (ValueError, UnicodeError) as exc:
        raise Hold('LIFECYCLE_JSON_BAD') from exc
    if reply != {'status':'LIFECYCLE_RECORDED','phase':payload['phase'],'session_id':payload['session_id']}:
        raise Hold('LIFECYCLE_ACK_MISMATCH')
    return reply

def main(argv=None):
    ap=argparse.ArgumentParser(description='Source-only signed, fail-closed S9 lifecycle receipt')
    ap.add_argument('--phase',choices=list(PROOF),required=True)
    ap.add_argument('--session',required=True)
    ap.add_argument('--worker-pid',required=True,type=int)
    ap.add_argument('--log-offset',required=True,type=int)
    a=ap.parse_args(argv)
    try:
        session=canonical_uuid4(a.session)
        if not 1<=a.worker_pid<=2147483647 or not 0<=a.log_offset<=65536:
            raise Hold('PID_OR_OFFSET_INVALID')
        home=Path.home()
        local_evidence(home,a.phase,a.worker_pid,a.log_offset)
        mod=original_client(home)
        key=mod.private_key_location(home)
        payload={'schema':SCHEMA,'session_id':session,'phase':a.phase,'proof':PROOF[a.phase]}
        submit_lifecycle(mod,key,payload)
        print('S9_STAGE13_SIGNED_'+a.phase+'_CLOUD_RECEIPT_OK')
        return 0
    except (Hold,OSError,ValueError) as exc:
        print('S9_STAGE13_HOLD='+str(exc)[:100],file=sys.stderr)
        return 45
if __name__=='__main__':
    sys.exit(main())
