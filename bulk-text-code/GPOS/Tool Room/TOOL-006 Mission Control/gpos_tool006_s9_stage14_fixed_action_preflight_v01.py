#!/usr/bin/env python3
"""GPOS existing TOOL006 / S9 Stage14 fixed action READ-ONLY preflight candidate.

Input snapshots are UNTRUSTED, even if obtained via a connected tool. The caller
must independently establish the connector principal and provenance. This
module is pure inspection only: no SQL, no network, no job enqueue, no secrets,
no remote shell, no owner authorization. Source-only, not deployed to TOOL006.

The original TOOL006 intent guard remains mandatory and HOLD. Do not interpret
an explicit user string or a synthetic origin field as authenticated ingress.
"""
from __future__ import annotations
import datetime as dt
import hashlib
import json
from pathlib import Path
from typing import Any

import gpos_tool006_owner_intent_guard as original

DEVICE = 'core-d881358430718cbea4afcb19'
ACTION = 'PPF_DISK_STATUS'
PAYLOAD = {}
ORIGINAL_GUARD_PIN = '930c7fd2676f7a7b854c72c2e30fe35a105ccf585af8bb7636fa2ec3c44bdd88'
REQUIRED = frozenset({'checked_at_utc','device','lifecycle','outstanding_jobs','core_version'})
LIVE_AGE_MAX = dt.timedelta(seconds=90)
READY_AGE_MAX = dt.timedelta(minutes=5)
MAX_BYTES = 4096

class Hold(ValueError):
    pass

def _utc(value: Any, field: str) -> dt.datetime:
    if type(value) is not str or not 10 < len(value) < 49:
        raise Hold('HOLD_BAD_' + field)
    try:
        date = dt.datetime.fromisoformat(value.replace('Z','+00:00'))
    except ValueError as e:
        raise Hold('HOLD_BAD_' + field) from e
    if date.tzinfo is None or date.utcoffset() != dt.timedelta(0):
        raise Hold('HOLD_BAD_' + field)
    return date

def unique_pairs(pairs):
    d={}
    for k,v in pairs:
        if k in d: raise Hold('HOLD_DUPLICATE_FIELD')
        d[k]=v
    return d

def parse(raw: bytes) -> dict:
    if type(raw) is not bytes or not 0<len(raw)<=MAX_BYTES: raise Hold('HOLD_PACKET_SIZE')
    try:
        d=json.loads(raw.decode('utf-8'),object_pairs_hook=unique_pairs)
    except (ValueError,UnicodeError,TypeError) as e:
        if isinstance(e,Hold): raise
        raise Hold('HOLD_PACKET_PARSE') from e
    if type(d) is not dict or set(d)!=REQUIRED: raise Hold('HOLD_FIELDS')
    return d

def verify_guard():
    f=Path(original.__file__)
    if f.is_symlink() or not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=ORIGINAL_GUARD_PIN:
        raise Hold('HOLD_EXISTING_TOOL006_PIN')

def inspect(raw: bytes, *, now: dt.datetime) -> dict:
    """Inspect ONLY a short-lived potential phone shift, not authorise a chat."""
    verify_guard()
    if not isinstance(now,dt.datetime) or now.tzinfo is None or now.utcoffset()!=dt.timedelta(0):
        raise Hold('HOLD_BAD_CLOCK')
    d=parse(raw)
    observed=_utc(d['checked_at_utc'],'OBSERVATION_TIME')
    if observed>now+dt.timedelta(seconds=10) or now-observed>dt.timedelta(seconds=30):
        raise Hold('HOLD_STALE_OBSERVATION')
    if d['core_version'] != 16 or type(d['core_version']) is not int: raise Hold('HOLD_CORE_VERSION')
    device=d['device']
    if type(device) is not dict or set(device)!={'device_id','enabled','last_seen'}:
        raise Hold('HOLD_DEVICE_FIELDS')
    if device['device_id'] != DEVICE or device['enabled'] is not True:
        raise Hold('HOLD_DEVICE_IDENTITY')
    beat=_utc(device['last_seen'],'HEARTBEAT')
    if beat>now+dt.timedelta(seconds=10) or now-beat>LIVE_AGE_MAX:
        raise Hold('HOLD_HEARTBEAT_STALE')
    if type(d['outstanding_jobs']) is not int or d['outstanding_jobs']!=0:
        raise Hold('HOLD_QUEUE_NOT_EMPTY')
    life=d['lifecycle']
    if type(life) is not list or not 0<len(life)<=3:
        raise Hold('HOLD_LIFECYCLE_SHAPE')
    seen=set(); ready=None; stopped=False; session=None
    for row in life:
        if type(row) is not dict or set(row)!={'session_id','phase','proof','received_at'}:
            raise Hold('HOLD_LIFECYCLE_FIELDS')
        if type(row['session_id']) is not str or not __import__('re').fullmatch(r'[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}',row['session_id']):
            raise Hold('HOLD_SESSION_ID')
        if session is None:session=row['session_id']
        if session != row['session_id']: raise Hold('HOLD_MIXED_SESSION')
        phase=row['phase']
        if phase in seen:raise Hold('HOLD_DUPLICATE_PHASE')
        seen.add(phase)
        proof={'READY':'LOCK_PID_ALIVE_STOP_ABSENT_SHIFT_STARTED','STOP_VERIFIED':'STOP_0600_LOCK_ABSENT_ENABLE_ABSENT_SHIFT_STOPPED'}.get(phase)
        if not proof or row['proof']!=proof:raise Hold('HOLD_INVALID_LIFECYCLE_PROOF')
        t=_utc(row['received_at'],'LIFECYCLE_TIME')
        if t>now+dt.timedelta(seconds=10):raise Hold('HOLD_FUTURE_LIFECYCLE')
        if phase=='READY':ready=t
        if phase=='STOP_VERIFIED':stopped=True
    if stopped:raise Hold('HOLD_RECEIVER_STOPPED')
    if ready is None or now-ready>READY_AGE_MAX:raise Hold('HOLD_READY_TOO_OLD')
    return {
      'schema':'gpos/tool006-s9-fixed-action-preflight/1',
      'device_id':DEVICE,'action':ACTION,'payload':PAYLOAD,
      'observed_receiver':'RECENT_SIGNED_READY_NOT_STOP_VERIFIED',
      'session_id':session,
      'core_transport':'EXISTING_CORE_V16',
      'original_tool006_guard':'UNMODIFIED_AND_HOLD',
      'chat_origin_authenticated':False,
      'remote_wake_available':False,
      'job_enqueued':False,
      'next_gate':'SEPARATE_AUTHENTICATED_CONNECTOR_OPERATOR_APPROVAL_REQUIRED',
      'disposition':'SOURCE_PREFLIGHT_ONLY_NOT_TOOL006_INGRESS',
    }
