#!/usr/bin/env python3
"""GPOS existing TOOL006 Stage14B: bounded S9 transport/wake *planning* gate.

SOURCE-ONLY, DO NOT DEPLOY. No remote job insertion, device command, system API,
credential handling or implicit chat authorization. Supplied evidence is untrusted
unless obtained by an independently verified host connector; this module itself
cannot establish chat origin or receiver wake. All verdicts are non-executable.
"""
from __future__ import annotations
import datetime as dt
from dataclasses import dataclass
from typing import Optional

S9 = "core-d881358430718cbea4afcb19"
ACTION = "PPF_DISK_STATUS"
EXPECTED_PROOF = {
    "READY": "LOCK_PID_ALIVE_STOP_ABSENT_SHIFT_STARTED",
    "STOP_VERIFIED": "STOP_0600_LOCK_ABSENT_ENABLE_ABSENT_SHIFT_STOPPED",
}


@dataclass(frozen=True)
class Lifecycle:
    device_id: str
    session_id: str
    phase: str
    proof: str
    received_at: dt.datetime


@dataclass(frozen=True)
class Snapshot:
    device_id: str
    enabled: bool
    last_seen: dt.datetime
    observed_at: dt.datetime
    core_version: int
    outstanding: int
    lifecycle: tuple[Lifecycle, ...]


@dataclass(frozen=True)
class Decision:
    verdict: str
    description: str
    action: str = ACTION
    payload: tuple = ()  # empty immutable payload, never command strings
    may_enqueue: bool = False
    may_wake: bool = False
    chat_authenticated: bool = False


def _utc(v: dt.datetime) -> bool:
    return type(v) is dt.datetime and v.tzinfo is not None and v.utcoffset() == dt.timedelta(0)


def inspect(s: Snapshot, *, now: dt.datetime) -> Decision:
    """Never authorizes action. Calculates the next evidence boundary only."""
    if type(s) is not Snapshot or not _utc(now) or not _utc(s.observed_at) or not _utc(s.last_seen):
        return Decision("HOLD_BAD_EVIDENCE", "Missing trustworthy UTC evidence")
    if type(s.device_id) is not str or s.device_id != S9 or s.enabled is not True:
        return Decision("HOLD_WRONG_DEVICE", "S9 identity/enable mismatch")
    if type(s.core_version) is not int or s.core_version != 16:
        return Decision("HOLD_CORE_DRIFT", "Current Core source requalification needed")
    if type(s.outstanding) is not int or s.outstanding != 0:
        return Decision("HOLD_OUTSTANDING", "Outstanding jobs or invalid queue evidence")
    if not (-dt.timedelta(seconds=10) <= now-s.observed_at <= dt.timedelta(seconds=30)):
        return Decision("HOLD_STALE_SNAPSHOT", "Live connector readback needed")
    if not (-dt.timedelta(seconds=10) <= now-s.last_seen <= dt.timedelta(seconds=90)):
        return Decision("HOLD_HEARTBEAT_STALE", "No current receiver liveness")
    if type(s.lifecycle) is not tuple or len(s.lifecycle) not in (1,2):
        return Decision("HOLD_LIFECYCLE", "Unqualified lifecycle state")
    ids={x.session_id for x in s.lifecycle if type(x) is Lifecycle}
    phases=set()
    if len(ids)!=1 or len(s.lifecycle)!=len([x for x in s.lifecycle if type(x) is Lifecycle]):
        return Decision("HOLD_LIFECYCLE", "Mixed or malformed lifecycle")
    for x in s.lifecycle:
        if (x.device_id != S9 or x.phase not in EXPECTED_PROOF or
            x.proof != EXPECTED_PROOF[x.phase] or x.phase in phases or
            not _utc(x.received_at) or x.received_at > now + dt.timedelta(seconds=10)):
            return Decision("HOLD_LIFECYCLE", "Bad lifecycle proof")
        phases.add(x.phase)
    if 'STOP_VERIFIED' in phases:
        return Decision("HOLD_STOP_PROVEN", "S9 stopped, boot hook cannot wake on demand")
    ready=next((x for x in s.lifecycle if x.phase=='READY'),None)
    if ready is None or now-ready.received_at > dt.timedelta(minutes=5):
        return Decision("HOLD_READY_STALE", "New signed session evidence required")
    return Decision("PREFLIGHT_ONLY", "Potential supervised receiver; tool-host principal proof and owner-scoped action still required")


def wake_path(*, boot_proven: bool, termux_external_command_authorized: bool,
              android_push_listener_field_proven: bool,
              authenticated_owner_ingress_field_proven: bool) -> Decision:
    """Untrusted flags are planner inputs only: NEVER field proof or capability."""
    if boot_proven is not True:
        return Decision("HOLD_NO_NATIVE_BOOT", "No proven native starter")
    if termux_external_command_authorized is not True:
        return Decision("HOLD_NO_LOCAL_BRIDGE", "Termux RUN_COMMAND permission and app boundary not qualified")
    if android_push_listener_field_proven is not True:
        return Decision("HOLD_NO_REMOTE_DOORBELL", "No Android wake-on-demand receiver exists in proven inventory")
    if authenticated_owner_ingress_field_proven is not True:
        return Decision("HOLD_NO_OWNER_INGRESS", "Host-origin/owner proof must be established independently")
    return Decision("DESIGN_READY_NOT_DEPLOYED", "Independent Android and host acceptance required; this code cannot wake or enqueue")
