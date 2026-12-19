#!/usr/bin/env python3
"""Receive an ORIGINAL Source Ferry snapshot into a new, disposable PPF project.

GPOS APK Builder 1.0 RC3 adapter; no compile, scripts, Gradle, network,
legacy 0.99 invocation, signing, installation or production release.
The original GPOS Source Ferry owns archive format/integrity validation.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import zipfile

import apk_intake
from source_ferry_handoff import _original_ferry, HandoffError

SCHEMA = "gpos.apkbuilder.rehydrate/1"
SOURCE_LIMIT = 128 * 1024 * 1024


class StageHold(Exception):
    def __init__(self, code, detail):
        self.code = code
        super().__init__(detail)


def _under(child, parent):
    return child == parent or parent in child.parents


def _secure_destination(stage_parent: Path, snapshot: Path):
    if stage_parent.is_symlink() or not stage_parent.is_dir():
        raise StageHold("UNSAFE_STAGE_PARENT", "Stage parent must already exist and not be a symbolic link")
    resolved = stage_parent.resolve(strict=True)
    if resolved == Path(resolved.anchor) or _under(snapshot.resolve(strict=True), resolved):
        raise StageHold("UNSAFE_STAGE_PARENT", "Stage parent may not contain the input snapshot")
    return resolved


def _ppf_recipe(raw: bytes, variant: str):
    """Review one existing PPF debug recipe as data; NEVER execute it."""
    try:
        manifest = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        raise StageHold("PPF_RECIPE_HOLD", "Invalid JSON PPF recipe") from exc
    if not isinstance(manifest, dict) or manifest.get("schema") != 1 or not isinstance(manifest.get("actions"), dict):
        raise StageHold("PPF_RECIPE_HOLD", "Unexpected PPF recipe schema")
    action = manifest["actions"].get("build")
    if not isinstance(action, dict):
        raise StageHold("PPF_RECIPE_HOLD", "No named build action; no build-ready label")
    cap = variant[0].upper() + variant[1:]
    wanted = ":app:assemble" + cap
    command = action.get("command")
    if command not in (["gradle", wanted, "--no-daemon"], ["gradle", "--no-daemon", wanted]):
        raise StageHold("PPF_RECIPE_HOLD", "Only exactly matched, bounded Gradle debug assembly recipe is admitted")
    if not isinstance(action.get("timeout_seconds", 120), int) or not 1 <= action.get("timeout_seconds", 120) <= 900:
        raise StageHold("PPF_RECIPE_HOLD", "Unsafe PPF timeout")
    if action.get("working_dir", ".") != ".":
        raise StageHold("PPF_RECIPE_HOLD", "Build must operate within the rehydrated project root")
    artifact = action.get("artifacts", [])
    if not isinstance(artifact, list) or len(artifact) != 1 or not isinstance(artifact[0], str):
        raise StageHold("PPF_RECIPE_HOLD", "Exactly one debug APK output path must be declared")
    out = artifact[0]
    # Match the *same* debug variant's expected output. A release APK path
    # declared behind :app:assembleDebug must never receive a build-ready PASS.
    flavor = variant[:-5].lower() if variant.endswith("Debug") else ""
    expected_path = ("app/build/outputs/apk/" + (flavor + "/" if flavor else "")
                     + "debug/app-" + (flavor + "-" if flavor else "") + "debug.apk")
    if out != expected_path:
        raise StageHold("PPF_RECIPE_HOLD", "Build artifact path does not match exact debug variant")
    return {"action": "build", "command": command, "artifact": out,
            "timeout_seconds": action.get("timeout_seconds", 120), "executed": False}


def _validate_spec_and_manifest(work_order, manifest, ferry):
    """No input work order or manifest is trusted without schema/path/hash checks."""
    try:
        apk_intake.validate_fields(work_order, ["schema", "project_id", "source", "expected", "request"], ["ufo_inputs"])
        if work_order["schema"] != apk_intake.SCHEMA:
            raise StageHold("BAD_WORK_ORDER", "Unknown APK Builder intake schema")
        if work_order["request"] != {"road": work_order["request"].get("road"),
                                     "variant": work_order["request"].get("variant"),
                                     "build_authorized": False, "release_authorized": False}:
            raise StageHold("AUTHORITY_HOLD", "No build/release authority admitted")
        if work_order["request"]["road"] == "legacy-v099":
            raise StageHold("LEGACY_ENGINE_HOLD", "Grandma 0.99 original not recovered")
        if work_order["source"]["kind"] != "gradle-groovy":
            raise StageHold("SOURCE_KIND_HOLD", "This RC3 adapter accepts Gradle Groovy only")
        root = work_order["source"]["root"]
        if not isinstance(root, str) or root == "." or not root:
            raise StageHold("BAD_WORK_ORDER", "Expected explicit relative project directory")
        ferry.legal_relative(root)
        pins = work_order["source"]["pins"]
        if not isinstance(pins, dict):
            raise StageHold("BAD_WORK_ORDER", "Pins must be a mapping")
        combined = dict(pins)
        for item in work_order.get("ufo_inputs", []):
            ferry.legal_relative(item["path"])
            if item["path"] in combined:
                raise StageHold("SOURCE_COLLISION", "UFO input collides with pinned source")
            combined[item["path"]] = item["sha256"]
        for filename, digest in combined.items():
            ferry.legal_relative(filename)
            if not isinstance(digest, str) or not apk_intake.HEX.fullmatch(digest):
                raise StageHold("BAD_WORK_ORDER", "Invalid source SHA-256 pin")
        if not all(x in combined for x in apk_intake.GRADLE_FILES):
            raise StageHold("INCOMPLETE_PROJECT", "Missing Gradle source files")
        if "app/src/main/AndroidManifest.xml" not in combined:
            raise StageHold("INCOMPLETE_PROJECT", "Pinned Android manifest is absent")
        if ".ppf.json" not in combined:
            raise StageHold("INCOMPLETE_PROJECT", "Pinned existing GPOS PPF manifest is absent")
        java = [x for x in combined if x.startswith("app/src/main/java/") and x.endswith(".java")]
        if not java:
            raise StageHold("INCOMPLETE_PROJECT", "No pinned Java application source; other languages not qualified here")
        if len(set(x.casefold() for x in combined)) != len(combined):
            raise StageHold("SOURCE_COLLISION", "Path case collisions refused")
        if not isinstance(manifest, dict) or manifest.get("schema") != "gpos-source-ferry-manifest/0.1":
            raise StageHold("ARCHIVE_HOLD", "Unexpected Source Ferry manifest")
        if manifest.get("project") != "GPOS APK Builder intake: " + work_order["project_id"]:
            raise StageHold("PROJECT_ID_HOLD", "Unexpected original project identity")
        expected = {"source/" + filename: digest for filename, digest in combined.items()}
        actual = {entry["path"]:entry["sha256"] for entry in manifest["files"]}
        if expected != actual or len(actual) != len(manifest["files"]):
            raise StageHold("SNAPSHOT_PIN_HOLD", "Snapshot members do not match exact admitted work order")
        return root, combined
    except (KeyError, TypeError, AttributeError, apk_intake.IntakeError, ValueError) as exc:
        if isinstance(exc, StageHold):
            raise
        raise StageHold("BAD_WORK_ORDER", "Malformed work order/manifest") from exc


def receive(source_snapshot: Path, work_order: dict, original_ferry: Path, stage_parent: Path):
    """Reassemble exact pinned source into NEW private directory, then HALT."""
    source_snapshot = Path(source_snapshot)
    if source_snapshot.is_symlink() or not source_snapshot.is_file() or source_snapshot.stat().st_size > SOURCE_LIMIT:
        raise StageHold("ARCHIVE_HOLD", "Expected a bounded, regular snapshot ZIP")
    stage_parent = _secure_destination(Path(stage_parent), source_snapshot)
    ferry = _original_ferry(Path(original_ferry))
    try:
        checked = ferry.verify(source_snapshot)
    except (ferry.FerryError, zipfile.BadZipFile, OSError, ValueError) as exc:
        raise StageHold("ARCHIVE_HOLD", "Original Source Ferry verification refused input") from exc
    with zipfile.ZipFile(source_snapshot) as z:
        manifest = json.loads(z.read("manifest.json"))
        root, pins = _validate_spec_and_manifest(work_order, manifest, ferry)
        recipe = _ppf_recipe(z.read("source/.ppf.json"), work_order["request"]["variant"])
        stage = Path(tempfile.mkdtemp(prefix="gpos_apkbuilder_rc3_", dir=stage_parent))
        stage.chmod(0o700)
        try:
            project = stage / root
            project.mkdir(parents=True, exist_ok=False)
            count, total = 0, 0
            for entry in manifest["files"]:
                name = entry["path"][7:]
                ferry.legal_relative(name)
                # Source Ferry has already verified the member and its SHA-256;
                # copy into a brand-new private project, O_EXCL per file.
                dest = project.joinpath(*name.split("/"))
                if not dest.is_relative_to(project):
                    raise StageHold("ARCHIVE_HOLD", "Path outside the staged project")
                dest.parent.mkdir(parents=True, exist_ok=True)
                with z.open(entry["path"], "r") as src:
                    raw = src.read(ferry.LIMIT_FILE_BYTES + 1)
                if len(raw) != entry["size"] or hashlib.sha256(raw).hexdigest() != pins[name]:
                    raise StageHold("SNAPSHOT_PIN_HOLD", "Archive member changed after verification")
                with dest.open("xb") as output:
                    output.write(raw)
                count += 1
                total += len(raw)
            # Reuse our existing intake; don't write another Gradle parser.
            inspection, status = apk_intake.inspect(stage, work_order)
            if status != 0 or inspection["decision"] != "STATIC_ADMISSION_PASS_ONLY":
                raise StageHold("REHYDRATED_PROJECT_HOLD", "Existing intake rejects staged source declarations")
            if count != checked["files_verified"] or count != len(pins):
                raise StageHold("REHYDRATED_PROJECT_HOLD", "Reassembled source count inconsistent")
            checked_again = ferry.verify(source_snapshot)
            if checked_again["zip_sha256"] != checked["zip_sha256"]:
                raise StageHold("ARCHIVE_HOLD", "Snapshot changed during rehydration")
            return {
                "schema": SCHEMA,
                "decision": "DISPOSABLE_PROJECT_STAGED_BUILD_NOT_EXECUTED",
                "project_id": work_order["project_id"],
                "project_dir": str(project),
                "stage_workspace": str(stage),
                "source_ferry_version": ferry.VERSION,
                "source_ferry_sha256": hashlib.sha256(Path(original_ferry).read_bytes()).hexdigest(),
                "snapshot_sha256": checked["zip_sha256"],
                "verified_files": count,
                "verified_source_bytes": total,
                "source_fingerprint": inspection["source_fingerprint"],
                "ppf_recipe_reviewed": recipe,
                "source_is_complete_for_this_snapshot": True,
                "github_tree_completeness_independently_verified": False,
                "tool002_apk_inspection": "NOT_APPLICABLE_NO_APK",
                "build_executed": False,
                "apk_generated": False,
                "signing_performed": False,
                "device_tested": False,
                "release_authorized": False,
                "next": "Owner-authorized separate PPF build, followed by APK/TOOL002 proof; no automatic execution"
            }
        except Exception:
            shutil.rmtree(stage)
            raise


def main(argv=None):
    p = argparse.ArgumentParser(description="GPOS APK Builder RC3: rehydrate verified Source Ferry source, NEVER BUILD")
    p.add_argument("--source-snapshot", required=True)
    p.add_argument("--spec", required=True)
    p.add_argument("--original-source-ferry", required=True)
    p.add_argument("--stage-parent", required=True)
    p.add_argument("--receipt", required=True)
    a = p.parse_args(argv)
    try:
        spec_file = Path(a.spec)
        if spec_file.is_symlink() or not spec_file.is_file() or spec_file.stat().st_size > 128_000:
            raise StageHold("BAD_WORK_ORDER", "Expected a small regular work order")
        receipt = Path(a.receipt).absolute()
        if receipt.is_symlink() or receipt.exists() or not receipt.parent.is_dir():
            raise StageHold("UNSAFE_RECEIPT", "Receipt destination must be new in an existing directory")
        parent = Path(a.stage_parent).resolve(strict=True)
        if receipt.parent.resolve(strict=True) == parent or _under(receipt.parent.resolve(strict=True), parent):
            raise StageHold("UNSAFE_RECEIPT", "Receipt must be outside the staged source tree")
        work_order = json.loads(spec_file.read_text(encoding="utf-8"))
        result = receive(Path(a.source_snapshot), work_order, Path(a.original_source_ferry), Path(a.stage_parent))
        try:
            with os.fdopen(os.open(receipt, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600),"w",encoding="utf-8") as out:
                json.dump(result,out,indent=2,sort_keys=True)
                out.write("\n")
        except Exception:
            shutil.rmtree(result["stage_workspace"])
            raise
        print(json.dumps(result,sort_keys=True))
        return 0
    except (StageHold, HandoffError, apk_intake.IntakeError, OSError, TypeError, ValueError, UnicodeError) as exc:
        print(json.dumps({"decision":"HOLD", "error": getattr(exc,"code", "INVALID_INPUT"),
                          "reason": str(exc),"build_executed":False}),file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
