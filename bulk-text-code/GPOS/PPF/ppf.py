#!/usr/bin/env python3
import argparse, hashlib, json, os, pathlib, subprocess, sys, time
from datetime import datetime, timezone

ALLOWED_ACTIONS = {"inspect", "test", "build", "package"}
MAX_TIMEOUT = 900
MAX_CAPTURE = 200_000


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg: str, code: int = 2):
    print(f"PPF_ERROR {msg}", file=sys.stderr)
    raise SystemExit(code)


def safe_rel(root: pathlib.Path, rel: str) -> pathlib.Path:
    p = (root / rel).resolve()
    try:
        p.relative_to(root)
    except ValueError:
        fail(f"PATH_ESCAPE {rel}")
    return p


def main():
    ap = argparse.ArgumentParser(description="PPF — Pocket Pockin' Finger bounded build worker")
    ap.add_argument("--project", required=True)
    ap.add_argument("--action", required=True, choices=sorted(ALLOWED_ACTIONS))
    ap.add_argument("--manifest", default=".ppf.json")
    ap.add_argument("--receipt", default="ppf-receipt.json")
    args = ap.parse_args()

    root = pathlib.Path(args.project).resolve()
    if not root.is_dir():
        fail("PROJECT_NOT_FOUND")

    manifest_path = safe_rel(root, args.manifest)
    if not manifest_path.is_file():
        fail("MANIFEST_NOT_FOUND")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema") != 1:
        fail("BAD_SCHEMA")

    action = manifest.get("actions", {}).get(args.action)
    if not isinstance(action, dict):
        fail("ACTION_NOT_CONFIGURED")

    cmd = action.get("command")
    if not isinstance(cmd, list) or not cmd or not all(isinstance(x, str) and x for x in cmd):
        fail("BAD_COMMAND")

    timeout = int(action.get("timeout_seconds", 120))
    if timeout < 1 or timeout > MAX_TIMEOUT:
        fail("BAD_TIMEOUT")

    workdir = safe_rel(root, action.get("working_dir", "."))
    if not workdir.is_dir():
        fail("WORKDIR_NOT_FOUND")

    receipt_path = safe_rel(root, args.receipt)
    started = now_iso()
    t0 = time.monotonic()

    proc = subprocess.run(
        cmd,
        cwd=workdir,
        shell=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        env={**os.environ, "PPF_ACTION": args.action, "PPF_PROJECT": manifest.get("name", root.name)},
    )

    stdout = proc.stdout[-MAX_CAPTURE:]
    stderr = proc.stderr[-MAX_CAPTURE:]

    artifacts = []
    for rel in action.get("artifacts", []):
        if not isinstance(rel, str) or not rel:
            continue
        p = safe_rel(root, rel)
        if p.is_file():
            artifacts.append({
                "path": rel,
                "bytes": p.stat().st_size,
                "sha256": sha256_file(p),
            })

    receipt = {
        "ppf_version": "0.1.0",
        "schema": 1,
        "project": manifest.get("name", root.name),
        "action": args.action,
        "started_at": started,
        "completed_at": now_iso(),
        "duration_ms": round((time.monotonic() - t0) * 1000),
        "exit_code": proc.returncode,
        "stdout_tail": stdout,
        "stderr_tail": stderr,
        "artifacts": artifacts,
    }
    receipt_path.parent.mkdir(parents=True, exist_ok=True)
    receipt_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")

    print(f"PPF_RECEIPT {receipt_path}")
    print(f"PPF_EXIT {proc.returncode}")
    if artifacts:
        for a in artifacts:
            print(f"PPF_ARTIFACT {a['path']} {a['bytes']} {a['sha256']}")
    raise SystemExit(proc.returncode)


if __name__ == "__main__":
    main()
