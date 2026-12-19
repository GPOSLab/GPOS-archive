#!/usr/bin/env python3
"""GPOS APK Builder 1.0 candidate: read-only, no-build multi-project admission.

An adapter *for* existing APK Builder 0.99, UFO, and PPF; NOT a replacement
compiler, dependency resolver, APK signer, CI dispatcher, or production releaser.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys

SCHEMA = "gpos.apkbuilder.intake/1"
SOURCE_KINDS = {"gradle-groovy", "legacy-v099"}
ROADS = {"auto", "ppf-gradle", "legacy-v099"}
GRADLE_FILES = ("app/build.gradle", "build.gradle", "settings.gradle")
UFO_PORTS = {"cha.artwork@1", "blue-dragon.icon-pack@1", "ui-forge.ui-package@1"}
HEX = re.compile(r"^[a-f0-9]{64}$")
ID = re.compile(r"^[a-z][a-z0-9._-]{2,63}$")
PACKAGE = re.compile(r"^[a-zA-Z_]\w*(?:\.[a-zA-Z_]\w*)+$")


class IntakeError(Exception):
    def __init__(self, code, detail):
        super().__init__(detail)
        self.code = code


def validate_fields(o, required, optional=()):
    if not isinstance(o, dict):
        raise IntakeError("BAD_SCHEMA", "Expected JSON object")
    if set(required) - set(o) or set(o) - set(required) - set(optional):
        raise IntakeError("BAD_SCHEMA", "Missing or unknown fields: " + ",".join(sorted(set(required) ^ set(o))))


def safe_file(root: Path, name: str, must_exist=True) -> Path:
    if not isinstance(name, str) or not name or "\\" in name:
        raise IntakeError("UNSAFE_PATH", "Invalid path")
    rel = Path(name)
    if rel.is_absolute() or any(p in ("..", "") for p in rel.parts):
        raise IntakeError("UNSAFE_PATH", "Absolute or traversal path rejected")
    cur = root
    for bit in rel.parts:
        cur = cur / bit
        if cur.is_symlink():
            raise IntakeError("UNSAFE_PATH", "Symlink in project path: " + name)
    candidate = (root / rel).resolve()
    if candidate != root and root not in candidate.parents:
        raise IntakeError("UNSAFE_PATH", "Path escapes project")
    if must_exist and (not candidate.is_file() or candidate.stat().st_size > 8_000_000):
        raise IntakeError("MISSING_SOURCE", "Missing, oversized or non-file input: " + name)
    return candidate


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()


def strip_comments(src: str) -> str:
    return "\n".join(line.split("//")[0] for line in src.splitlines())


def decl_number(src: str, term: str):
    found = re.findall(r"\b" + term + r"\s*(?:=\s*)?(\d+)\b", src)
    return int(found[0]) if len(set(found)) == 1 and found else None


def quoted(src: str, name: str):
    found = re.findall(r"\b" + name + r"\s*(?:=\s*)?['\"]([^'\"]+)['\"]", src)
    return found[0] if len(set(found)) == 1 and found else None


def nested_block(src: str, label: str):
    match = re.search(r"\b" + label + r"\s*\{", src)
    if not match:
        return None
    start = match.end()
    depth = 1
    for i in range(start, len(src)):
        if src[i] == "{": depth += 1
        if src[i] == "}": depth -= 1
        if depth == 0: return src[start:i]
    return None


def declaration(text: str, root_text: str):
    app = strip_comments(text)
    root = strip_comments(root_text)
    dependency_block = nested_block(app, "dependencies") or ""
    deps = re.findall(r"\b(?:implementation|api|testImplementation|androidTestImplementation|compileOnly|runtimeOnly)\s*(?:\(\s*)?['\"]([^'\"]+)['\"]", dependency_block)
    agp = re.search(r"\bid\s*['\"]com\.android\.application['\"]\s+version\s*['\"]([^'\"]+)['\"]", root)
    flav = nested_block(app, "productFlavors")
    # Only top-level flavor names (not nested dimension/resValue blocks).
    flavors=[]
    if flav is not None:
        depth=0
        for line in flav.splitlines():
            if depth == 0:
                m = re.match(r"^\s*([A-Za-z][A-Za-z0-9_]*)\s*\{", line)
                if m: flavors.append(m.group(1))
            depth += line.count("{")-line.count("}")
    java = re.findall(r"\bsourceCompatibility\s+(?:=\s*)?JavaVersion\.VERSION_(\d+)\b", app)
    target_java = re.findall(r"\btargetCompatibility\s+(?:=\s*)?JavaVersion\.VERSION_(\d+)\b", app)
    return {
        "application_id": quoted(app,"applicationId"),
        "android_app_plugin": bool(re.search(r"\bid\s*['\"]com\.android\.application['\"]", app)),
        "compile_sdk": decl_number(app,"compileSdk"),
        "min_sdk": decl_number(app,"minSdk"),
        "target_sdk": decl_number(app,"targetSdk"),
        "java_source": int(java[0]) if len(set(java)) == 1 and java else None,
        "java_target": int(target_java[0]) if len(set(target_java)) == 1 and target_java else None,
        "agp": agp.group(1) if agp else None,
        "dependencies": sorted(set(deps)),
        "flavors": sorted(set(flavors)),
    }


def inspect(workspace: Path, spec: dict):
    validate_fields(spec,["schema","project_id","source","expected","request"], ["ufo_inputs"])
    if spec["schema"] != SCHEMA or not isinstance(spec["project_id"],str) or not ID.fullmatch(spec["project_id"]):
        raise IntakeError("BAD_SCHEMA","Unsupported schema or project ID")
    validate_fields(spec["source"],["kind","root","pins"])
    validate_fields(spec["expected"],["application_id","compile_sdk","min_sdk","target_sdk","java","agp","dependencies"])
    validate_fields(spec["request"],["road","variant","build_authorized","release_authorized"])
    source, expected, request = spec["source"],spec["expected"],spec["request"]
    if not isinstance(source["kind"],str) or not isinstance(request["road"],str) or source["kind"] not in SOURCE_KINDS or request["road"] not in ROADS:
        raise IntakeError("BAD_SCHEMA", "Unknown source kind or build road")
    if request["build_authorized"] is not False or request["release_authorized"] is not False:
        raise IntakeError("AUTHORITY_HOLD","This adapter cannot authorize builds or releases")
    if not isinstance(request["variant"],str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9]{0,39}",request["variant"]):
        raise IntakeError("BAD_SCHEMA", "Invalid variant")
    if not isinstance(source["root"],str) or not source["root"]:
        raise IntakeError("BAD_SCHEMA", "Project root must be a relative path")
    if not isinstance(source["pins"],dict):
        raise IntakeError("BAD_SCHEMA", "Pins must be object")
    project = safe_file(workspace, source["root"] + "/.gpos-intake-root", must_exist=False).parent if source["root"] != "." else workspace
    if not project.is_dir():
        raise IntakeError("MISSING_SOURCE", "Project directory missing")
    if source["kind"] == "gradle-groovy" and set(source["pins"]) < set(GRADLE_FILES):
        raise IntakeError("BAD_SCHEMA", "Missing minimum pinned Gradle files")
    pins = {}
    for path, digest in source["pins"].items():
        if not isinstance(path,str): raise IntakeError("BAD_SCHEMA", "Pinned path must be a string")
        if not isinstance(digest,str) or not HEX.fullmatch(digest):
            raise IntakeError("BAD_SCHEMA", "Expected lowercase SHA-256 pin")
        actual=sha256(safe_file(project,path))
        if actual!=digest:
            raise IntakeError("SOURCE_HASH_MISMATCH", "Pinned project file changed: " + path)
        pins[path]=actual
    assets=[]
    ufo=spec.get("ufo_inputs",[])
    if not isinstance(ufo,list):
        raise IntakeError("BAD_SCHEMA", "UFO inputs must be list")
    seen=set()
    for item in ufo:
        validate_fields(item,["port","path","sha256"])
        port=item["port"]
        if not isinstance(port,str) or port not in UFO_PORTS or port in seen:
            raise IntakeError("BAD_UFO_PORT", "Invalid/duplicate UFO port")
        seen.add(port)
        if not isinstance(item["sha256"],str) or not HEX.fullmatch(item["sha256"]):
            raise IntakeError("BAD_SCHEMA","Malformed UFO SHA")
        if sha256(safe_file(project,item["path"]))!=item["sha256"]:
            raise IntakeError("SOURCE_HASH_MISMATCH", "UFO handoff bytes mismatch")
        assets.append({"port":port,"path":item["path"],"sha256":item["sha256"]})
    base={
       "schema":SCHEMA,"project_id":spec["project_id"],"source_kind":source["kind"],
       "read_only":True,"build_executed":False,"apk_generated":False,
       "signing_performed":False,"device_tested":False,
       "release_authorized":False,"verified_source_files":dict(sorted(pins.items())),
       "ufo_verified_inputs":sorted(assets,key=lambda x:x["port"]),
       "source_fingerprint":hashlib.sha256(json.dumps({"pins":sorted(pins.items()),"ufo":sorted(assets,key=lambda x:x["port"])},sort_keys=True,separators=(',',':')).encode()).hexdigest(),
       "requested_road":request["road"], "requested_variant":request["variant"],
       "existing_tools":{"ufo":"verified-input-handoff-only","ppf":"not-executed","tool002":"not-executed","apk_builder_v099":"original-source-unrecovered"}
    }
    if source["kind"] == "legacy-v099" or request["road"] == "legacy-v099":
        base.update({"decision":"HOLD_ORIGINAL_V099_SOURCE","code":"LEGACY_ENGINE_UNVERIFIED","parsed":None,
                     "next":"Recover exact v0.99 engine/adapter and qualify in disposable tests. No builds authorized."})
        return base,3
    actual=declaration(safe_file(project,"app/build.gradle").read_text(encoding="utf-8"),safe_file(project,"build.gradle").read_text(encoding="utf-8"))
    if not isinstance(expected["application_id"],str) or not PACKAGE.fullmatch(expected["application_id"]):
        raise IntakeError("BAD_SCHEMA","Bad application identifier")
    for key in ("compile_sdk","min_sdk","target_sdk","java"):
        if type(expected[key]) is not int or not 1<=expected[key]<=99:
            raise IntakeError("BAD_SCHEMA","Bad expected Android/Java version")
    if not isinstance(expected["agp"],str) or not re.fullmatch(r"\d+\.\d+\.\d+",expected["agp"]):
        raise IntakeError("BAD_SCHEMA", "Bad AGP version")
    if not isinstance(expected["dependencies"],list) or any(not isinstance(x,str) or not x or len(x)>220 for x in expected["dependencies"]):
        raise IntakeError("BAD_SCHEMA", "Bad dependency list")
    match={
      "application_id":actual["application_id"]==expected["application_id"],
      "android_app_plugin":actual["android_app_plugin"],
      "compile_sdk":actual["compile_sdk"]==expected["compile_sdk"],
      "min_sdk":actual["min_sdk"]==expected["min_sdk"],
      "target_sdk":actual["target_sdk"]==expected["target_sdk"],
      "java_source":actual["java_source"]==expected["java"],
      "java_target":actual["java_target"]==expected["java"],
      "agp":actual["agp"]==expected["agp"],
      "dependencies":set(expected["dependencies"]).issubset(actual["dependencies"]),
      "variant":(request["variant"] == "Debug" and not actual["flavors"]) or (request["variant"].endswith("Debug") and request["variant"][:-5] in actual["flavors"])
    }
    base.update({"parsed":actual,"checks":match,
      "unverified_layers":["Gradle evaluation","transitive dependency download","UFO runtime invocation","PPF compile","APK byte/signature/permissions inspection","installation","Android device function","release admission"]})
    if not all(match.values()):
        base.update({"decision":"HOLD_STATIC_SOURCE_MISMATCH","code":"STATIC_REQUIREMENTS_HOLD",
                     "next":"Resolve declared capability/source differences before any build"})
        return base,3
    base.update({"decision":"STATIC_ADMISSION_PASS_ONLY","code":"STATIC_ONLY",
                 "next":"Route to existing PPF/Gradle or recovered v0.99 once independently qualified; obtain separate build permission"})
    return base,0


def main(argv=None):
    p=argparse.ArgumentParser(description="GPOS universal APK Builder candidate - read-only intake")
    p.add_argument("--workspace",required=True)
    p.add_argument("--spec",required=True)
    p.add_argument("--receipt",help="New evidence JSON file outside project; never overwritten")
    a=p.parse_args(argv)
    try:
        root=Path(a.workspace).resolve(strict=True)
        if not root.is_dir():raise IntakeError("BAD_WORKSPACE","Workspace not directory")
        spec_path=safe_file(root,a.spec)
        data=json.loads(spec_path.read_text(encoding="utf-8"))
        receipt,exit_code=inspect(root,data)
        if a.receipt:
            dest=Path(a.receipt).absolute()
            if root==dest or root in dest.parents:
                raise IntakeError("UNSAFE_RECEIPT","Receipt must be outside read-only project")
            if dest.is_symlink() or not dest.parent.is_dir():
                raise IntakeError("UNSAFE_RECEIPT","Receipt parent must exist; symlink disallowed")
            fd=os.open(dest,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
            with os.fdopen(fd,"w",encoding="utf-8") as out:
                json.dump(receipt,out,sort_keys=True,indent=2)
                out.write("\n")
        print(json.dumps(receipt,sort_keys=True))
        return exit_code
    except (IntakeError,ValueError,UnicodeError,OSError) as exc:
        code=exc.code if isinstance(exc,IntakeError) else "INVALID_INPUT"
        print(json.dumps({"decision":"REJECT","error":code,"detail":str(exc),"build_executed":False}),file=sys.stderr)
        return 2


if __name__=="__main__":sys.exit(main())
