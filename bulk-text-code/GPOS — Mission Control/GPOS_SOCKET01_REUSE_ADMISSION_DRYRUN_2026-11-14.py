"""GPOS TOOL006 / SOCKET01 — additive OFFLINE admission REVIEW helper.

NO network, credential handling, command dispatch, file I/O, imports of GPOS
production code, or mutations. Designed as a possible pure helper for the
EXISTING TOOL006 Fire Manifest; not a new controller, actual auth verifier,
worker, or ready-to-deploy adapter.

Input is an externally assembled evidence snapshot. This module NEVER
verifies signatures/credentials/Owner approval itself. Even a completely
passing record yields REVIEW_ONLY and MUST be reverified by the qualified
live authorities before any actual dispatch.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Mapping
import re

SHA256_RE = re.compile(r"^[a-fA-F0-9]{64}$")
MAX_WORKER_TTL_SECONDS = 180  # F1 recorded heartbeat timeout; conservative cap
MAX_SNAPSHOT_AGE_SECONDS = 180


def _parse_utc(value: Any) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        ts = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if ts.tzinfo is None:
        return None
    return ts.astimezone(timezone.utc)


def review_socket01(snapshot: Mapping[str, Any], *, now: datetime) -> dict[str, Any]:
    """Evidence-only road check; returns HOLD or REVIEW_ONLY, never a GO.

    The passed mapping is NOT a trusted token or fresh live telemetry.
    Callers must NOT use the result to authorize any action. The only
    intended consumer is a read-only human/Donkey review receipt.
    """
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    now = now.astimezone(timezone.utc)
    if not isinstance(snapshot, Mapping):
        snapshot = {}
    # Malformed/untrusted nested fields must HOLD, never raise or become GO.
    def section(name: str) -> Mapping[str, Any]:
        value = snapshot.get(name)
        return value if isinstance(value, Mapping) else {}
    mission = section("mission")
    atlas = section("atlas")
    tool006 = section("tool006")
    transport = section("transport")
    worker = section("worker")
    blockers: list[str] = []

    if snapshot.get("mode") != "DRY_RUN_READONLY":
        blockers.append("READONLY_MODE_REQUIRED")

    mission_id = mission.get("mission_id")
    if not isinstance(mission_id, str) or not mission_id.strip():
        blockers.append("MISSION_ID_MISSING")
    if not mission.get("owner_intent") or not mission.get("project"):
        blockers.append("MISSION_SCOPE_MISSING")
    if mission.get("owner_gate") != "SCOPED_PERMISSION_EXTERNALLY_VERIFIED" or not mission.get("owner_permission_ref"):
        blockers.append("OWNER_PERMISSION_NOT_PROVEN")
    if not mission.get("current_source_id") or not SHA256_RE.fullmatch(str(mission.get("current_source_sha256", ""))):
        blockers.append("CURRENT_SOURCE_NOT_PINNED")
    if mission.get("duplicate_or_replayed") is not False:
        blockers.append("REPLAY_STATE_NOT_CLEAR")

    method = mission.get("method")
    if not method or tool006.get("selected_method") != method:
        blockers.append("TOOL006_METHOD_MISMATCH")
    if tool006.get("qualified_method") is not True or tool006.get("fire_manifest_admitted") is not True:
        blockers.append("TOOL006_QUALIFICATION_OR_FIRE_GATE_MISSING")
    if atlas.get("destination") != tool006.get("destination") or not atlas.get("destination"):
        blockers.append("ATLAS_DESTINATION_MISMATCH")
    if atlas.get("return_mission_id") != mission_id or tool006.get("mission_id") != mission_id:
        blockers.append("RETURN_TO_ORIGINAL_MISSION_NOT_PROVEN")

    if transport.get("kind") != "factory_f1":
        blockers.append("TRANSPORT_NOT_EXACT_EXISTING_F1")
    if transport.get("bridge_enabled") is not True or transport.get("credential_verified") is not True:
        blockers.append("F1_BRIDGE_HELD_OR_UNVERIFIED")
    if transport.get("authenticated_ingress_verified") is not True:
        blockers.append("AUTHENTICATED_INGRESS_UNPROVEN")
    if transport.get("job_fresh_and_new") is not True:
        blockers.append("F1_JOB_NOT_PROVEN_NEW")
    if transport.get("return_receipt_contract") != "SAME_MISSION_ID":
        blockers.append("F1_RETURN_RECEIPT_CONTRACT_UNPROVEN")

    observed = _parse_utc(transport.get("observed_at_utc"))
    snapshot_age = (now - observed).total_seconds() if observed else None
    if snapshot_age is None or not 0 <= snapshot_age <= MAX_SNAPSHOT_AGE_SECONDS:
        blockers.append("TRANSPORT_SNAPSHOT_NOT_FRESH")

    if not worker.get("worker_id") or worker.get("worker_id") != tool006.get("worker_id"):
        blockers.append("WORKER_ID_NOT_PINNED")
    if worker.get("qualification_for_method") != method:
        blockers.append("WORKER_METHOD_NOT_QUALIFIED")
    if worker.get("state") not in ("online", "busy"):
        blockers.append("WORKER_NOT_ONLINE")
    if worker.get("authenticated_liveness_verified") is not True:
        blockers.append("WORKER_LIVENESS_AUTH_NOT_PROVEN")
    hb = _parse_utc(worker.get("last_heartbeat_utc"))
    worker_age = (now - hb).total_seconds() if hb else None
    ttl = worker.get("heartbeat_ttl_seconds", MAX_WORKER_TTL_SECONDS)
    if not isinstance(ttl, int) or isinstance(ttl, bool) or ttl < 1 or ttl > MAX_WORKER_TTL_SECONDS:
        blockers.append("WORKER_TTL_NOT_QUALIFIED")
        ttl = MAX_WORKER_TTL_SECONDS
    if worker_age is None or not 0 <= worker_age <= ttl:
        blockers.append("WORKER_HEARTBEAT_STALE_OR_INVALID")

    # An input JSON file cannot authenticate itself. REVIEW_ONLY is a
    # deliberate ceiling even if a synthetic/test snapshot meets every field.
    return {
        "schema": "gpos/TOOL006-SOCKET01-readonly-admission-review/0.1",
        "scope": "OFFLINE_NONAUTHORITATIVE_NO_LIVE_DISPATCH",
        "mission_id": mission_id if isinstance(mission_id, str) else None,
        "transport": "factory_f1" if transport.get("kind") == "factory_f1" else None,
        "verdict": "HOLD" if blockers else "REVIEW_ONLY_NOT_AUTHORIZED",
        "blockers": blockers,
        "dispatched": False,
        "owner_permission_verified_by_this_module": False,
        "worker_auth_verified_by_this_module": False,
        "live_state_verified_by_this_module": False,
        "receipt_produced_by_worker": False,
    }
