#!/usr/bin/env python3
"""GPOS TOOL002 T2-A03/A04/A05 — read-only Media Player ingredient probe RC04.

Not an APK builder. Does not run external commands, install packages, contact
services, access keys, sign APKs, or change any filesystem data.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import xml.etree.ElementTree as ET
import zipfile

SCHEMA = "gpos.tool002.grandma-media-ingredients.rc04/1"
APP_ID = "com.gpos.mediaplayer"
ANDROID = "{http://schemas.android.com/apk/res/android}"
EXPECTED = {
    ".gpos-apk.conf": "f21805843d0d418cafd4e75f9cafb26df5a7728080609437ced926bbe9fcb93c",
    "AndroidManifest.xml": "03ec84f53d7176ba8674225afdbdaf718be788d28203b7ad084d8096d3b718e0",
    "res/layout/activity_main.xml": "f4ea0c6b8f5a8bf2bd1b6ad62c093f9d8066f94dd82dd0e08b0176e0cddf897e",
    "src/com/gpos/mediaplayer/MainActivity.java": "12981c444884d63e044b02b76d131a383e08f1c15e04fab918441e8c9c64d8ed",
    "src/com/gpos/mediaplayer/MediaControlService.java": "3171022da535a70fd6d43f1654c9ea10bf72e934ce4215935fa27b4df79ecaaa",
    "src/com/gpos/mediaplayer/PlaybackController.java": "22e858dbe26817736cc24052c910b772324faeb29394391bbb0f6fcbcf4b12fa",
}
PRODUCERS = {
    "Projects/GPOSMediaPlayer/build-media-player.sh": "bd254b94c0fe2b6b8840748572554e6181518a825b5a7f9a7960e0b7a9cbad6a",
    "Builder/APKBuilder/bin/gpos-apk-build.sh": "c509c7dbd7c221198d410073a3c075ed0c062b3cc45b8d786f477df280771ac9",
}
AAR_REL = "Projects/GPOSMediaPlayer/deps/libvlc-all-3.7.6.aar"
AAR_SHA = "6b438ab75eb3b307d9699f4594c043f46b0a9a697521bd03729c02c0a400eb8a"
ROLLBACK_REL = "APKs/GPOSMediaPlayer/GPOS-Media-Player-v0.1-debug.apk"
ROLLBACK_SHA = "ccaeeadf06286032ac7eef326ad041b6e5e91cda744309ac0210e49594db3c2b"
REQUIRED_TOOLS = ("aapt2", "d8", "zipalign", "apksigner", "javac", "java", "jar", "unzip")


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for part in iter(lambda: f.read(1024 * 1024), b""):
            h.update(part)
    return h.hexdigest()


def file_observation(path, pin):
    outcome = {"present": path.is_file(), "expected_sha256": pin, "match": False}
    if path.is_symlink():
        outcome["reason"] = "SYMLINK_REFUSED"
        return outcome
    if not outcome["present"]:
        outcome["reason"] = "MISSING"
        return outcome
    try:
        outcome["observed_sha256"] = sha256(path)
        outcome["match"] = outcome["observed_sha256"] == pin
        if not outcome["match"]:
            outcome["reason"] = "HISTORICAL_PIN_MISMATCH_OR_VALID_NEWER_SOURCE"
    except (OSError, PermissionError) as exc:
        outcome["reason"] = f"UNREADABLE_{type(exc).__name__}"
    return outcome


def inspect_manifest(path):
    out = {"observed": False, "matches_code16_identity": False}
    try:
        if path.is_symlink():
            out["reason"] = "SYMLINK_REFUSED"
            return out
        if not path.is_file() or path.stat().st_size > 256 * 1024:
            out["reason"] = "MISSING_OR_OVERSIZED"
            return out
        root = ET.fromstring(path.read_bytes())
        out["observed"] = True
        out["package"] = root.attrib.get("package")
        try:
            out["version_code"] = int(root.attrib.get(ANDROID + "versionCode", "-1"))
        except ValueError:
            out["version_code"] = None
        uses = root.find("uses-sdk")
        if uses is not None:
            out["min_sdk"] = uses.attrib.get(ANDROID + "minSdkVersion")
            out["target_sdk"] = uses.attrib.get(ANDROID + "targetSdkVersion")
        out["matches_code16_identity"] = out["package"] == APP_ID and out["version_code"] == 16
    except (OSError, ET.ParseError, UnicodeError) as exc:
        out["reason"] = type(exc).__name__
    return out


def inspect_aar(path, pin):
    out = file_observation(path, pin)
    out["arm64_components_present"] = False
    if not out["present"] or out.get("reason") == "SYMLINK_REFUSED":
        return out
    try:
        with zipfile.ZipFile(path) as z:
            names = set(z.namelist())
            required = ["classes.jar", "jni/arm64-v8a/libvlc.so", "jni/arm64-v8a/libvlcjni.so", "jni/arm64-v8a/libc++_shared.so"]
            out["arm64_components_present"] = all(x in names for x in required)
            out["missing_zip_entries"] = [x for x in required if x not in names]
    except (OSError, zipfile.BadZipFile, zipfile.LargeZipFile) as exc:
        out["zip_error"] = type(exc).__name__
    return out


def assess(gpos_root, *, which=shutil.which, expected=None, producers=None, aar_pin=None, rollback_pin=None):
    """A file-only check. Optional pin injection is for disposable QA, not CLI."""
    gpos_root = Path(gpos_root).expanduser().absolute()
    expected = EXPECTED if expected is None else expected
    producers = PRODUCERS if producers is None else producers
    aar_pin = AAR_SHA if aar_pin is None else aar_pin
    rollback_pin = ROLLBACK_SHA if rollback_pin is None else rollback_pin
    project = gpos_root / "Projects/GPOSMediaPlayer"
    player_files = {name: file_observation(project / name, pin) for name, pin in expected.items()}
    producer_files = {name: file_observation(gpos_root / name, pin) for name, pin in producers.items()}
    aar = inspect_aar(gpos_root / AAR_REL, aar_pin)
    rollback = file_observation(gpos_root / ROLLBACK_REL, rollback_pin)
    tool_paths = {tool: which(tool) for tool in REQUIRED_TOOLS}
    cache = {x: (gpos_root / x).is_file() for x in (
        "Builder/APKBuilder/cache/android-api35-official.jar",
    )}
    prefix = Path(os.environ.get("PREFIX", "/data/data/com.termux/files/usr"))
    cache["Termux resource android.jar"] = (prefix / "share/aapt/android.jar").is_file()
    core_identity = inspect_manifest(project / "AndroidManifest.xml")
    java_dir = project / "src/com/gpos/mediaplayer"
    java_file_count = len([x for x in java_dir.glob("*.java") if x.is_file() and not x.is_symlink()]) if java_dir.is_dir() else 0
    observations = {
        "schema": SCHEMA,
        "product": "CDU Media Player / original protected code16 baseline",
        "platform": "Android",
        "job_type": "READ_ONLY_INGREDIENT_CHECK",
        "build_attempted": False,
        "phone_install_attempted": False,
        "signing_key_accessed": False,
        "external_command_executed": False,
        "gpos_root": str(gpos_root),
        "manifest_identity": core_identity,
        "java_source_file_count_observed_not_completeness_proof": java_file_count,
        "historical_java_source_count_reference": 16,
        "old_ui_forge_webp_present_not_verified": (project / "res/drawable/ui_forge_player_ref.webp").is_file(),
        "historical_write_pins": player_files,
        "historical_producer_pins": producer_files,
        "libvlc": aar,
        "rollback_specimen": rollback,
        "native_tool_paths": tool_paths,
        "platform_jar_presence_only": cache,
    }
    blockers = []
    if not core_identity["matches_code16_identity"]:
        blockers.append("HOLD_CODE16_SOURCE_IDENTITY_UNVERIFIED")
    if not all(v["match"] for v in player_files.values()):
        blockers.append("HOLD_CRITICAL_SOURCE_DIFFERS_FROM_HISTORICAL_WRITE_PINS")
    if not all(v["match"] for v in producer_files.values()):
        blockers.append("HOLD_HISTORICAL_PRODUCER_SOURCE_NOT_MATCHED")
    if not (aar["match"] and aar["arm64_components_present"]):
        blockers.append("HOLD_LIBVLC_AAR_SHA_OR_ABI_UNVERIFIED")
    if not rollback["match"]:
        blockers.append("HOLD_PROTECTED_LKG_ROLLBACK_SPECIMEN_UNVERIFIED")
    if not all(tool_paths.values()) or not all(cache.values()):
        blockers.append("HOLD_NATIVE_BUILD_TOOLCHAIN_NOT_CONFIRMED")
    # Even every local match cannot prove full 52-file LKG/release custody.
    blockers.append("HOLD_FULL_SOURCE_SNAPSHOT_AND_SIGNER_CONTINUITY_OWNER_GATE")
    observations["blockers"] = blockers
    observations["verdict"] = "HOLD_FOR_QUALIFICATION"
    observations["proof_level"] = "LOCAL_FILES_OBSERVED_ONLY_NOT_BUILD_TEST_APK_DEVICE_PROOF"
    observations["next"] = "Use observations to reconcile existing source, AAR, platform and LKG; then make one independently reviewed disposable build ticket. Never run original builder unchanged."
    return observations


def render_brief(result):
    """One-screen Owner handoff; retain full JSON output as the default."""
    identity = result["manifest_identity"]
    source = result["historical_write_pins"]
    producers = result["historical_producer_pins"]
    aar = result["libvlc"]
    rollback = result["rollback_specimen"]
    missing_tools = [name for name, path in result["native_tool_paths"].items() if not path]
    missing_jars = [name for name, present in result["platform_jar_presence_only"].items() if not present]
    lines = [
        "GPOS TOOL002 / RC04 JERRY LAST CALL — READ ONLY",
        "VERDICT: " + result["verdict"] + " (exit code 3 is expected)",
        "PRODUCT: " + str(identity.get("package", "MISSING")) + " code " + str(identity.get("version_code", "MISSING")) + " / " + ("CODE16_ID_OK" if identity["matches_code16_identity"] else "IDENTITY_HOLD"),
        "SOURCE: " + str(sum(x["match"] for x in source.values())) + "/" + str(len(source)) + " historical pins matched (newer source needs reconciliation)",
        "BUILDERS: " + str(sum(x["match"] for x in producers.values())) + "/" + str(len(producers)) + " historical pins matched",
        "LIBVLC: " + ("PIN_AND_ABI_MATCH" if aar["match"] and aar["arm64_components_present"] else "HOLD (missing, different, or incomplete)"),
        "LKG APK: " + ("HASH_MATCH" if rollback["match"] else "HOLD (historical hash not matched)"),
        "TOOLS MISSING: " + (", ".join(missing_tools) if missing_tools else "none of the checked commands"),
        "SDK JARS MISSING: " + (", ".join(missing_jars) if missing_jars else "none of the checked JARs"),
        "NEXT: inspect missing/different ingredients; NO build, key use, install, or release.",
    ]
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description="GPOS TOOL002 — read-only Grandma Media Player ingredient inspection")
    p.add_argument("--gpos-root", default=str(Path.home() / "GPOS"), help="Read-only GPOS root; defaults to ~/GPOS")
    p.add_argument("--brief", action="store_true", help="One-screen summary for Owner; full JSON is the default")
    args = p.parse_args(argv)
    result = assess(args.gpos_root)
    print(render_brief(result) if args.brief else json.dumps(result, indent=2, sort_keys=True))
    return 3  # HOLD is not PASS, even when some ingredients are available.


if __name__ == "__main__":
    sys.exit(main())
