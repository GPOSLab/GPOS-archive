#!/data/data/com.termux/files/usr/bin/python3
"""GPOS existing Grandma Hands/Job003 transport adapter for S9 Core.

SOURCE-ONLY CANDIDATE. No installation, no daemon, no automatic polling.
Accepts only: --probe (signed NO_MANIFEST query), --poll-once (one existing
Core queue claim restricted to PING/TOOLS), or --offline-status (no network).
Never execute command text, install, download, publish or copy files.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import secrets
import shutil
import stat
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid

CORE = "https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-core"
DEVICE = "core-d881358430718cbea4afcb19"
EXPECTED_PUB_SHA = "d881358430718cbea4afcb19d4c182854f5062d96d07677a85116999df01aa8e"
PROBE_PACKAGE = "com.gpos.s9.probe"
MAX_RESPONSE = 8192
TOOLS = ("python", "openssl", "curl", "jq", "zipalign", "apksigner", "aapt2")
ALLOWED = frozenset(("PING", "TOOLS"))

class Hold(Exception):
    pass


def private_key_location(home: Path) -> Path:
    d = home / "GPOS" / "Hands"
    key = d / "s9-core.key"
    pub = d / "s9-core.pub.der"
    for directory in (home / "GPOS", d):
        if directory.is_symlink() or not directory.is_dir():
            raise Hold("UNSAFE_HANDS_DIRECTORY")
    for path in (key, pub):
        if path.is_symlink() or not path.is_file():
            raise Hold("DEVICE_KEY_MISSING_OR_LINKED")
        meta = path.stat()
        if meta.st_uid != os.getuid() or not stat.S_ISREG(meta.st_mode):
            raise Hold("DEVICE_KEY_OWNER_UNSAFE")
    meta = key.stat()
    if (meta.st_mode & 0o077) != 0:
        raise Hold("PRIVATE_KEY_PERMISSIONS_UNSAFE")
    if hashlib.sha256(pub.read_bytes()).hexdigest() != EXPECTED_PUB_SHA:
        raise Hold("DEVICE_PUBLIC_KEY_PIN_MISMATCH")
    return key


def json_bytes(value: dict) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def signature(method: str, path: str, body: bytes, ts: str, nonce: str, key: Path) -> str:
    canonical = "\n".join((method, path, ts, nonce, hashlib.sha256(body).hexdigest())).encode("utf-8")
    proc = subprocess.run(["openssl", "dgst", "-sha256", "-sign", str(key)], input=canonical,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=10, check=False)
    if proc.returncode or len(proc.stdout) < 128:
        raise Hold("LOCAL_SIGNATURE_FAILED")
    return base64.b64encode(proc.stdout).decode("ascii")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        raise Hold("UNEXPECTED_HTTP_REDIRECT")


def core_post(path: str, value: dict, key: Path, opener=None, clock=None, nonce_factory=None):
    if path not in ("/update-manifest", "/poll", "/receipt"):
        raise Hold("CORE_ROUTE_NOT_ALLOWED")
    body = json_bytes(value)
    now = int((clock or time.time)() * 1000)
    if now < 1700000000000:
        raise Hold("DEVICE_CLOCK_UNSAFE")
    ts = str(now)
    nonce = (nonce_factory or (lambda: secrets.token_hex(16)))()
    if not isinstance(nonce, str) or len(nonce) != 32 or any(c not in "0123456789abcdef" for c in nonce):
        raise Hold("INVALID_NONCE")
    sig = signature("POST", path, body, ts, nonce, key)
    request = urllib.request.Request(CORE + path, data=body, method="POST", headers={
        "Content-Type": "application/json",
        "x-core-device": DEVICE,
        "x-core-ts": ts,
        "x-core-nonce": nonce,
        "x-core-signature": sig,
    })
    if opener is None:
        opener = urllib.request.build_opener(NoRedirect())
    try:
        with opener.open(request, timeout=12) as response:
            code = response.status
            raw = response.read(MAX_RESPONSE + 1)
    except Hold:
        raise
    except (urllib.error.URLError, OSError, TimeoutError) as exc:
        raise Hold("CORE_REQUEST_FAILED") from exc
    if len(raw) > MAX_RESPONSE:
        raise Hold("CORE_RESPONSE_TOO_LARGE")
    if code == 204:
        if raw:
            raise Hold("CORE_204_WITH_BODY")
        return 204, None
    if code != 200:
        raise Hold("CORE_HTTP_UNEXPECTED")
    try:
        value = json.loads(raw.decode("utf-8"))
    except (ValueError, UnicodeError) as exc:
        raise Hold("CORE_JSON_INVALID") from exc
    if not isinstance(value, dict):
        raise Hold("CORE_JSON_NOT_OBJECT")
    return code, value


def offline_actions(action: str) -> dict:
    if action == "PING":
        return {"status": "S9_HANDS_PING_OK", "device_id": DEVICE}
    if action == "TOOLS":
        return {"status": "S9_HANDS_TOOLS_OK", "available": {tool: bool(shutil.which(tool)) for tool in TOOLS}}
    raise Hold("ACTION_NOT_ALLOWED")


def parse_job(value):
    if not isinstance(value, dict):
        raise Hold("JOB_NOT_OBJECT")
    job_id = value.get("id")
    if not isinstance(job_id, str):
        raise Hold("JOB_ID_MISSING")
    try:
        if str(uuid.UUID(job_id)) != job_id.lower():
            raise ValueError("noncanonical uuid")
    except ValueError as exc:
        raise Hold("JOB_ID_INVALID") from exc
    action = value.get("action")
    payload = value.get("payload")
    if not isinstance(action, str) or not isinstance(payload, dict):
        raise Hold("JOB_ENVELOPE_INVALID")
    if action not in ALLOWED or payload:
        return job_id, action, False
    return job_id, action, True


def run(mode: str, key: Path, post=core_post):
    if mode == "probe":
        code, answer = post("/update-manifest", {"package_name": PROBE_PACKAGE}, key)
        if code != 200 or answer != {"package_name": PROBE_PACKAGE, "status": "NO_MANIFEST"}:
            raise Hold("CORE_PROBE_RESPONSE_UNEXPECTED")
        return "S9_HANDS_SIGNED_PROBE_PASS"
    if mode != "poll-once":
        raise Hold("MODE_NOT_ALLOWED")
    code, answer = post("/poll", {}, key)
    if code == 204:
        return "S9_HANDS_CONNECTED_NO_JOB"
    if code != 200:
        raise Hold("JOB_POLL_RESPONSE_INVALID")
    job_id, action, accepted = parse_job(answer)
    if not accepted:
        receipt = {"id": job_id, "ok": False, "error": "S9_HANDS_ACTION_NOT_ALLOWED"}
        expected = "S9_HANDS_REJECTED_UNAUTHORIZED_JOB"
    else:
        receipt = {"id": job_id, "ok": True, "result": offline_actions(action)}
        expected = "S9_HANDS_RECEIPT_SENT"
    result_code, result = post("/receipt", receipt, key)
    if result_code != 200 or result != {"status": "RECORDED"}:
        raise Hold("RECEIPT_NOT_ACKNOWLEDGED")
    return expected


def main(argv=None):
    parser = argparse.ArgumentParser(description="GPOS Grandma Hands S9 Core adapter SOURCE-ONLY candidate")
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--offline-status", action="store_true")
    modes.add_argument("--probe", action="store_true")
    modes.add_argument("--poll-once", action="store_true")
    args = parser.parse_args(argv)
    if args.offline_status:
        print("S9_HANDS_SOURCE_CANDIDATE_NO_INSTALL_NO_WORKER")
        return 0
    try:
        key = private_key_location(Path.home())
        print(run("probe" if args.probe else "poll-once", key))
    except Hold as exc:
        print("S9_HANDS_HOLD=" + str(exc), file=sys.stderr)
        return 40
    return 0

if __name__ == "__main__":
    sys.exit(main())
