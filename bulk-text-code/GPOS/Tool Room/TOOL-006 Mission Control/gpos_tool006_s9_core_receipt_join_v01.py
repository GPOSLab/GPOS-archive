#!/usr/bin/env python3
"""TOOL006 additive read-only evidence join for existing Grandma S9 Core receipts.

This is NOT chat authentication, device control, a TOOL006 dispatcher replacement,
or a poller. It reuses the original, pinned TOOL006 owner intent guard, verifies
structure of a supplied *observational* Core readback, and keeps dispatch HOLD.
Input bytes are untrusted: actual Core provenance must be checked independently
through the authorized live connector before any factual field claim.
"""
from __future__ import annotations
import datetime as dt
import hashlib
import json
import pathlib
import uuid
from typing import Any

import gpos_tool006_owner_intent_guard as original_guard

EXPECTED_GUARD_SHA256 = '930c7fd2676f7a7b854c72c2e30fe35a105ccf585af8bb7636fa2ec3c44bdd88'
DEVICE = 'core-d881358430718cbea4afcb19'
RECEIPT_STATUS = 'S9_HANDS_PING_OK'
REQUIRED_FIELDS = frozenset({'id','device_id','action','payload','state','created_at','claimed_at','completed_at','result','error_text'})
MAX_BYTES = 4096

class Hold(ValueError):
    pass

def guard_pinned():
    location = pathlib.Path(original_guard.__file__)
    if location.is_symlink() or not location.is_file() or hashlib.sha256(location.read_bytes()).hexdigest() != EXPECTED_GUARD_SHA256:
        raise Hold('HOLD_TOOL006_GUARD_PIN')

def _utc(s: Any, name: str) -> dt.datetime:
    if type(s) is not str or len(s) > 40:
        raise Hold('HOLD_BAD_' + name)
    try:
        d = dt.datetime.fromisoformat(s.replace('Z','+00:00'))
    except ValueError as e:
        raise Hold('HOLD_BAD_' + name) from e
    if d.tzinfo is None or d.utcoffset() != dt.timedelta(0):
        raise Hold('HOLD_BAD_' + name)
    return d

def _strict_obj(raw: bytes) -> dict:
    if type(raw) is not bytes or not 0 < len(raw) <= MAX_BYTES:
        raise Hold('HOLD_CORE_EVIDENCE_SIZE')
    try:
        data = json.loads(raw.decode('utf-8'),object_pairs_hook=original_guard.unique_pairs)
    except (UnicodeError, ValueError, TypeError, original_guard.Hold) as e:
        raise Hold('HOLD_CORE_EVIDENCE_PARSE') from e
    if type(data) is not dict or set(data) != REQUIRED_FIELDS:
        raise Hold('HOLD_CORE_EVIDENCE_FIELDS')
    return data

def inspect_receipt(raw: bytes) -> dict:
    row = _strict_obj(raw)
    jid = row['id']
    try:
        u = uuid.UUID(jid)
    except (ValueError, TypeError, AttributeError) as e:
        raise Hold('HOLD_BAD_JOB_ID') from e
    if str(u) != jid or u.version != 4:
        raise Hold('HOLD_BAD_JOB_ID')
    if row['device_id'] != DEVICE or row['action'] != 'PING' or row['payload'] != {}:
        raise Hold('HOLD_WRONG_JOB_IDENTITY_OR_ACTION')
    if row['state'] != 'done' or row['error_text'] is not None or row['result'] != {'status':RECEIPT_STATUS,'device_id':DEVICE}:
        raise Hold('HOLD_JOB_NOT_PROVEN_DONE')
    a,b,c=(_utc(row[k],k.upper()) for k in ('created_at','claimed_at','completed_at'))
    if not a <= b <= c:
        raise Hold('HOLD_JOB_TIME_ORDER')
    return {'job_id':jid,'device_id':DEVICE,'action':'PING','observed_state':'done',
            'observed_result':RECEIPT_STATUS,'claimed_at':b.isoformat(), 'completed_at':c.isoformat(),
            'evidence_class':'STRUCTURAL_VALIDATION_OF_SUPPLIED_CORE_ROW_NOT_AUTHENTICATION',
            'device_execution_was_not_triggered_by_this_join':True}

def join(raw_job: bytes, raw_proposal: bytes, *, now: dt.datetime | None = None) -> dict:
    guard_pinned()
    receipt=inspect_receipt(raw_job)
    try:
        proposal=original_guard.inspect(raw_proposal,now=now)
    except original_guard.Hold as e:
        raise Hold(str(e)) from e
    if proposal['mission'] != 'universe' or proposal['proposed_operation'] != original_guard.OPERATION:
        raise Hold('HOLD_WRONG_TOOL006_MISSION')
    if proposal['decision'] != 'HOLD_UNAUTHENTICATED_ORIGIN' or proposal['owner_gate'] != 'HOLD':
        raise Hold('HOLD_UNEXPECTED_TOOL006_ADMISSION')
    return {
        'schema':'gpos/tool006-existing-guard-s9-core-receipt-join/1',
        'tool006_original_guard_sha256':EXPECTED_GUARD_SHA256,
        'mission':'universe',
        'observed_core_receipt':receipt,
        'tool006_owner_intent_guard':proposal,
        'native_chat_ingress_connected':False,
        'chat_origin_authentication_proven':False,
        'phone_worker_installed':False,
        'new_job_enqueued':False,
        'cloud_mutated':False,
        'qualification':'LOCAL_READONLY_JOIN_OF_CONNECTOR_SNAPSHOT_NOT_NATIVE_INGRESS',
        'stage6_disposition':'HOLD_CHAT_ORIGIN_AND_AUTOMATIC_RECEIVER',
    }
