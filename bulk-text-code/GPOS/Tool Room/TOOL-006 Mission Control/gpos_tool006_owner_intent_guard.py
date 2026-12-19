#!/usr/bin/env python3
"""GPOS TOOL006 -- additive, fail-closed Owner-intent admission guard.

Standalone, standard library. NO ingress server, polling, hidden callback, or machine execution.
It validates a small read-only intent *as untrusted data* for possible future use by
existing TOOL006. It NEVER authenticates a chat origin or authorizes execution.
A separate, qualified connected-app/device security road would have to supply
independently verified principal/permission evidence before any upgrade.
"""
from __future__ import annotations
import datetime as dt
import json
import re
import sys
import uuid
from collections.abc import Mapping

SCHEMA = "gpos/tool006-owner-intent-proposal/1"
KEYS = frozenset({"schema", "request_id", "issued_at_utc", "operation", "mission", "owner_gate"})
MISSIONS = frozenset({"universe", "pitstop", "ndt", "fairy"})
OPERATION = "ROUTE_PREVIEW_READONLY"
MAX_BYTES = 2048
MAX_AGE_SEC = 300
MAX_FUTURE_SEC = 30

class Hold(ValueError):
    pass

def unique_pairs(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise Hold("HOLD_DUPLICATE_FIELD")
        out[k] = v
    return out

def parse_untrusted(raw: bytes):
    if type(raw) is not bytes or not (0 < len(raw) <= MAX_BYTES):
        raise Hold("HOLD_PACKET_SIZE")
    try:
        pkt = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_pairs)
    except (UnicodeError, ValueError, TypeError) as e:
        if isinstance(e, Hold):
            raise
        raise Hold("HOLD_INVALID_JSON") from e
    if type(pkt) is not dict or set(pkt) != KEYS:
        raise Hold("HOLD_UNKNOWN_OR_MISSING_FIELDS")
    if any(type(x) is not str for x in pkt.values()):
        raise Hold("HOLD_WRONG_FIELD_TYPE")
    return pkt

def inspect(raw: bytes, *, now: dt.datetime | None = None, seen: set[str] | None = None):
    """Return a route *proposal* only; never treat any packet content as proof of origin.

    `seen` is a disposable test/session cache, NOT durable replay protection; live
    ingress must use the existing authenticated road's atomic nonce store.
    """
    pkt = parse_untrusted(raw)
    if pkt["schema"] != SCHEMA:
        raise Hold("HOLD_WRONG_SCHEMA")
    if pkt["operation"] != OPERATION or pkt["mission"] not in MISSIONS:
        raise Hold("HOLD_UNQUALIFIED_INTENT")
    if pkt["owner_gate"] != "HOLD":
        raise Hold("HOLD_CANNOT_CLAIM_OWNER_APPROVAL")
    try:
        ident = uuid.UUID(pkt["request_id"])
    except (ValueError, AttributeError) as e:
        raise Hold("HOLD_INVALID_REQUEST_ID") from e
    if ident.version != 4 or str(ident) != pkt["request_id"]:
        raise Hold("HOLD_INVALID_REQUEST_ID")
    if not re.fullmatch(r"20\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ", pkt["issued_at_utc"]):
        raise Hold("HOLD_TIMESTAMP_FORMAT")
    try:
        when = dt.datetime.strptime(pkt["issued_at_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    except ValueError as e:
        raise Hold("HOLD_TIMESTAMP_VALUE") from e
    now = now or dt.datetime.now(dt.timezone.utc)
    if now.tzinfo is None:
        raise Hold("HOLD_UNTRUSTED_CLOCK")
    age = (now.astimezone(dt.timezone.utc) - when).total_seconds()
    if age > MAX_AGE_SEC or age < -MAX_FUTURE_SEC:
        raise Hold("HOLD_STALE_OR_FUTURE_PACKET")
    if seen is not None:
        if pkt["request_id"] in seen:
            raise Hold("HOLD_SESSION_DUPLICATE_REQUEST")
        seen.add(pkt["request_id"])
    return {
        "schema": "gpos/tool006-owner-intent-admission-receipt/1",
        "request_id": pkt["request_id"],
        "mission": pkt["mission"],
        "proposed_operation": OPERATION,
        "route": "EXISTING_TOOL006_SHARED_DISPATCH_PREVIEW_ONLY",
        "source_admission": "STRICT_SYNTAX_AND_AGE_ONLY_NOT_AUTHENTICATION",
        "authenticated_chat_origin_proven": False,
        "remote_delivery_proven": False,
        "qualified_method_executed": False,
        "source_currentness_proven": False,
        "owner_gate": "HOLD",
        "decision": "HOLD_UNAUTHENTICATED_ORIGIN",
        "next_action": "Use previously approved authenticated connector/device ingress; independently verify principal, nonce, purpose and device reachability before TOOL006 execution",
    }

def run_cli():
    import argparse
    p = argparse.ArgumentParser(description="Inspect ONLY untrusted GPOS proposal JSON; no TOOL006 dispatch")
    p.add_argument("--packet", required=True, help="Untrusted JSON proposal file, at most 2KB")
    a = p.parse_args()
    try:
        from pathlib import Path
        path=Path(a.packet)
        if path.is_symlink() or not path.is_file() or path.stat().st_size>MAX_BYTES:
            raise Hold("HOLD_UNSAFE_PACKET_FILE")
        result=inspect(path.read_bytes())
        print(json.dumps(result,sort_keys=True,indent=2))
        return 2  # HOLD is never treated as successful execution.
    except (Hold,OSError) as e:
        print("TOOL006_INGRESS_HOLD="+str(e))
        return 2

if __name__=="__main__":
    sys.exit(run_cli())
