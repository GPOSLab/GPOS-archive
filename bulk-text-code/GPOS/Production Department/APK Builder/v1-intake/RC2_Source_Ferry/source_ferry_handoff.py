#!/usr/bin/env python3
"""GPOS Universal APK Builder candidate: invoke EXISTING Source Ferry on admitted inputs.

This deliberately does NOT implement a second source exporter or an APK build.
Its only capability is to feed pinned Android source + optional UFO-produced assets
into a SHA-pinned original GPOS Source Ferry v0.1 RC1 engine, and verify the ZIP.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import zipfile

import apk_intake

SOURCE_FERRY_0_1_RC1_SHA256 = "9acf5ebcceb55c34ff5fc944fdaeca7d886e392b2a07d6b46f8a66baf989ecf8"


class HandoffError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def _is_inside(child: Path, parent: Path) -> bool:
    return child == parent or parent in child.parents


def _sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _original_ferry(path: Path):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 100_000:
        raise HandoffError("FERRY_SOURCE_UNQUALIFIED", "Original Source Ferry must be a regular source file")
    if _sha256(path) != SOURCE_FERRY_0_1_RC1_SHA256:
        raise HandoffError("FERRY_SOURCE_UNQUALIFIED", "Original Source Ferry v0.1 RC1 identity mismatched")
    modspec = importlib.util.spec_from_file_location("gpos_pinned_source_ferry_0_1", str(path))
    if modspec is None or modspec.loader is None:
        raise HandoffError("FERRY_SOURCE_UNQUALIFIED", "Cannot load pinned original Source Ferry")
    module = importlib.util.module_from_spec(modspec)
    modspec.loader.exec_module(module)
    if module.VERSION != "0.1-rc1":
        raise HandoffError("FERRY_SOURCE_UNQUALIFIED", "Source Ferry version mismatched")
    return module


def admit_and_export(workspace: Path, work_order: dict, ferry_path: Path, output_dir: Path):
    """Only snapshots; no build, Gradle, signer, phone, uploader or remote action."""
    workspace = workspace.resolve(strict=True)
    if not workspace.is_dir():
        raise HandoffError("BAD_WORKSPACE", "Expected a real project workspace")
    if output_dir.is_symlink() or not output_dir.is_dir():
        raise HandoffError("UNSAFE_DESTINATION", "Use an existing non-symlink evidence directory")
    output_dir = output_dir.resolve(strict=True)
    if _is_inside(output_dir, workspace) or _is_inside(workspace, output_dir):
        raise HandoffError("UNSAFE_DESTINATION", "Export destination must be separate from the entire workspace")

    admission, status = apk_intake.inspect(workspace, work_order)
    if status != 0 or admission["decision"] != "STATIC_ADMISSION_PASS_ONLY":
        raise HandoffError("STATIC_ADMISSION_HOLD", admission.get("decision", "NO_STATIC_ADMISSION"))
    if work_order["request"]["road"] == "legacy-v099":
        raise HandoffError("LEGACY_ENGINE_UNVERIFIED", "Original builder execution not qualified")

    # Original GPOS Source Ferry owns ALL allowlist, secret-name, symlink, size,
    # traversal and archive integrity validation. Do not weaken its contract.
    original = _original_ferry(Path(ferry_path))
    project = (workspace / work_order["source"]["root"]).resolve(strict=True)
    paths = list(work_order["source"]["pins"])
    paths.extend(item["path"] for item in work_order.get("ufo_inputs", []))
    adapter = {
        "schema": "gpos-source-ferry/0.1",
        "project": "GPOS APK Builder intake: " + work_order["project_id"],
        "source_root": str(project),
        "output_dir": str(output_dir),
        "files": sorted(set(paths)),
    }
    # Source Ferry's original config and inventory methods fail closed before
    # any actual ZIP export. This is a separate GPOS tool, not our own exporter.
    try:
        # Original source owns adapter policy and source-export execution.
        with tempfile.TemporaryDirectory(prefix="gpos_ferry_adapter_", dir=output_dir) as folder:
            config = Path(folder) / "ferry-adapter.json"
            config.write_text(json.dumps(adapter, sort_keys=True, indent=2) + "\n", encoding="utf-8")
            original.read_adapter(config)
            snapshot = original.export(config)
    except (original.FerryError, OSError, ValueError) as exc:
        raise HandoffError("SOURCE_FERRY_HOLD", str(exc)) from exc

    zipped = Path(snapshot["zip_path"])
    try:
        verified = original.verify(zipped)
        with zipfile.ZipFile(zipped, "r") as archive:
            man = json.loads(archive.read("manifest.json"))
        received = {x["path"][7:]: x["sha256"] for x in man["files"]}
        expected = dict(work_order["source"]["pins"])
        expected.update({x["path"]: x["sha256"] for x in work_order.get("ufo_inputs", [])})
        if received != expected or verified["files_verified"] != len(expected):
            raise HandoffError("SNAPSHOT_CONTENT_HOLD", "Source Ferry member pins differ from admitted pins")
        # Protect against after-export modifications of source and a stale
        # admission receipt. This is a recheck, not a promise of future currency.
        again, final_status = apk_intake.inspect(workspace, work_order)
        if final_status != 0 or again["source_fingerprint"] != admission["source_fingerprint"]:
            raise HandoffError("SOURCE_CHANGED", "Source changed during export")
        return {
            "schema": "gpos.apkbuilder.source-ferry-handoff/1",
            "decision": "SOURCE_SNAPSHOT_VERIFIED_NOT_BUILT",
            "project_id": work_order["project_id"],
            "static_admission": admission["decision"],
            "source_fingerprint": admission["source_fingerprint"],
            "source_ferry_version": original.VERSION,
            "source_ferry_sha256": SOURCE_FERRY_0_1_RC1_SHA256,
            "source_ferry_zip_sha256": snapshot["zip_sha256"],
            "source_ferry_zip_path": str(zipped),
            "source_files_verified": verified["files_verified"],
            "source_bytes": snapshot["bytes_source"],
            "ufo_inputs_verified": len(admission["ufo_verified_inputs"]),
            "build_executed": False,
            "apk_generated": False,
            "signing_performed": False,
            "installed_on_device": False,
            "release_authorized": False,
            "note": "Real file bytes exported and verified; not a build, SDK, device or signer proof",
        }
    except Exception as exc:
        # The Ferry just created a unique file in this call. If our additional
        # source-pin review fails, withdraw ONLY that unqualified candidate,
        # never the original project, a prior archive or an unrelated file.
        zipped.unlink(missing_ok=True)
        if isinstance(exc, HandoffError):
            raise
        raise HandoffError("SNAPSHOT_CONTENT_HOLD", str(exc)) from exc


def main(argv=None):
    p = argparse.ArgumentParser(description="GPOS APK Builder → existing GPOS Source Ferry v0.1 (source-only)")
    p.add_argument("--workspace", required=True)
    p.add_argument("--spec", required=True)
    p.add_argument("--original-source-ferry", required=True)
    p.add_argument("--output-dir", required=True)
    p.add_argument("--receipt", help="Write new receipt OUTSIDE workspace; no overwrites")
    args = p.parse_args(argv)
    try:
        workspace = Path(args.workspace).resolve(strict=True)
        spec_path = apk_intake.safe_file(workspace, args.spec)
        work_order = json.loads(spec_path.read_text(encoding="utf-8"))
        receipt_file = Path(args.receipt).absolute() if args.receipt else None
        if receipt_file is not None:
            if not receipt_file.parent.is_dir():
                raise HandoffError("UNSAFE_RECEIPT", "Receipt parent must exist")
            actual_parent = receipt_file.parent.resolve(strict=True)
            if receipt_file.is_symlink() or _is_inside(actual_parent, workspace) or _is_inside(workspace, actual_parent) or receipt_file.exists():
                raise HandoffError("UNSAFE_RECEIPT", "Receipt must be new, outside source and in existing real directory")
        result = admit_and_export(workspace, work_order, Path(args.original_source_ferry), Path(args.output_dir))
        if receipt_file is not None:
            flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
            with os.fdopen(os.open(receipt_file, flags, 0o600), "w", encoding="utf-8") as stream:
                json.dump(result, stream, sort_keys=True, indent=2)
                stream.write("\n")
        print(json.dumps(result, sort_keys=True))
        return 0
    except (HandoffError, apk_intake.IntakeError, OSError, ValueError, UnicodeError) as exc:
        print(json.dumps({"decision": "HOLD", "error": getattr(exc, "code", "INVALID_INPUT"), "reason": str(exc), "build_executed": False}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
