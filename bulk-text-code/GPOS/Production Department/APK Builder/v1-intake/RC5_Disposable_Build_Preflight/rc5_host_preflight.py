#!/usr/bin/env python3
"""RC5: read-only toolchain inventory behind the existing RC4 manual build gate.

Never invokes Gradle, Java, a compiler, a CI runner, or network. All input is
untrusted. Metadata presence is NOT a proof of a working or trusted toolchain.
No build permission is issued by this tool, even on a complete metadata match.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys

import apk_intake
import manual_build_ticket as ticket
import source_ferry_stage as stage
from source_ferry_handoff import HandoffError

SCHEMA = 'gpos.apkbuilder.rc5-host-preflight/1'
EXPECTED_PROJECT = 'rr-file-rescuers'
EXPECTED_FERRY_SHA256 = '9acf5ebcceb55c34ff5fc944fdaeca7d886e392b2a07d6b46f8a66baf989ecf8'
EXPECTED_RECIPE = ['gradle', ':app:assembleDebug', '--no-daemon']
MAX_METADATA = 16 * 1024


class PreflightHold(Exception):
    def __init__(self, code, message):
        self.code = code
        super().__init__(message)


def _safe_path(raw):
    """Host paths are observations, never authorities. Reject symlink components."""
    if not isinstance(raw, str) or not raw or '\x00' in raw:
        return None
    candidate = Path(raw)
    if not candidate.is_absolute():
        return None
    try:
        if any(part.is_symlink() for part in (candidate, *candidate.parents)):
            return None
    except OSError:
        return None
    return candidate


def _regular(path, executable=False):
    p = _safe_path(str(path)) if path is not None else None
    if p is None:
        return False
    try:
        mode = p.stat().st_mode
        return stat.S_ISREG(mode) and (not executable or bool(mode & 0o111))
    except OSError:
        return False


def _properties(p):
    if not _regular(p):
        return {}
    try:
        if p.stat().st_size > MAX_METADATA:
            return {}
        values = {}
        for line in p.read_text('utf-8').splitlines():
            if '=' in line and not line.lstrip().startswith('#'):
                k, v = line.split('=', 1)
                values[k.strip()] = v.strip().strip('"')
        return values
    except (OSError, UnicodeError, ValueError):
        return {}


def _jdk_version(p):
    props = _properties(p / 'release')
    value = props.get('JAVA_VERSION', '')
    m = re.fullmatch(r'(\d+)(?:[.+_-].*)?', value)
    if m is None:
        return None
    return int(m.group(1))


def inspect_host(environ=None):
    """Read metadata only. Never run --version (which could execute a shim)."""
    environ = dict(os.environ if environ is None else environ)
    jdk = _safe_path(environ.get('JAVA_HOME', ''))
    gradle = _safe_path(environ.get('GRADLE_HOME', ''))
    sdk = _safe_path(environ.get('ANDROID_HOME', ''))
    alternate_sdk = _safe_path(environ.get('ANDROID_SDK_ROOT', ''))
    if sdk is not None and alternate_sdk is not None and sdk != alternate_sdk:
        sdk = None  # contradictory SDK roots are a HOLD, not an implicit preference
    if sdk is None and alternate_sdk is not None and not environ.get('ANDROID_HOME'):
        sdk = alternate_sdk
    java_major = _jdk_version(jdk) if jdk else None
    jdk_ok = bool(jdk and java_major is not None and java_major >= 17 and
                  _regular(jdk / 'bin/java', executable=True) and
                  _regular(jdk / 'bin/javac', executable=True))
    # Only the exact reviewed external distribution is an eligible candidate.
    gradle_ok = bool(gradle and _regular(gradle/'bin/gradle', executable=True) and
                     _regular(gradle/'lib/gradle-launcher-8.9.jar'))
    sdk_platform_ok = bool(sdk and _regular(sdk/'platforms/android-34/android.jar') and
                           _properties(sdk/'platforms/android-34/source.properties').get('AndroidVersion.ApiLevel') == '34')
    build_tools = sdk/'build-tools/34.0.0' if sdk else None
    build_tools_ok = bool(build_tools and
        _properties(build_tools/'source.properties').get('Pkg.Revision') == '34.0.0' and
        all(_regular(build_tools/name,executable=True) for name in ('aapt2','d8','apksigner')))
    return {
        'schema': 'gpos.apkbuilder.rc5-passive-host-inventory/1',
        'method': 'PASSIVE_FILE_METADATA_ONLY_NO_COMMAND_EXECUTED',
        'jdk_17_or_newer_metadata_and_binaries_present': jdk_ok,
        'jdk_release_major_seen': java_major,
        'gradle_8_9_distribution_metadata_and_launcher_present': gradle_ok,
        'android_platform_34_metadata_and_jar_present': sdk_platform_ok,
        'android_build_tools_34_0_0_metadata_and_files_present': build_tools_ok,
        'sdk_root_conflict': bool(environ.get('ANDROID_HOME') and environ.get('ANDROID_SDK_ROOT') and
                                  environ['ANDROID_HOME'] != environ['ANDROID_SDK_ROOT']),
        'host_metadata_complete_not_executable_proof': all((jdk_ok, gradle_ok,sdk_platform_ok,build_tools_ok)),
        'toolchain_binary_integrity_proven': False,
        'toolchain_runtime_proven': False,
        'network_or_download_used': False,
    }


def review(stage_receipt, order, snapshot, ferry, parent, environ=None):
    """Reuse actual original RC4 trust check; no receipt-only or stale stage pass."""
    rc4 = ticket.review(stage_receipt,order,Path(snapshot),Path(ferry),Path(parent))
    if (rc4['project_id'] != EXPECTED_PROJECT or rc4['source_files_verified'] != 6 or
            rc4['original_source_ferry_sha256'] != EXPECTED_FERRY_SHA256 or
            rc4['reviewed_command_NOT_EXECUTED'] != EXPECTED_RECIPE or
            rc4['expected_debug_apk_NOT_CREATED'] != 'app/build/outputs/apk/debug/app-debug.apk'):
        raise PreflightHold('SPECIMEN_HOLD', 'RC5 only accepts independently reverified real R&R debug source')
    host = inspect_host(environ)
    evidence = {
        'schema': SCHEMA,
        'decision': 'HOLD_BUILD_APPROVAL_REQUIRED',
        'qualification': 'SOURCE_REVERIFIED_HOST_INVENTORY_ONLY',
        'source_fingerprint': rc4['source_fingerprint'],
        'source_snapshot_sha256': rc4['snapshot_sha256'],
        'manual_ticket_sha256': rc4['manual_ticket_sha256'],
        'project_id': EXPECTED_PROJECT,
        'host': host,
        'reviewed_command_NOT_EXECUTED': EXPECTED_RECIPE,
        'build_authorized': False,
        'build_executed': False,
        'apk_generated': False,
        'debug_key_created': False,
        'release_authorized': False,
        'device_installed': False,
        'ci_invoked': False,
        'original_v099_modified': False,
        'next': 'Owner approval plus independently pinned binary provenance and disposable host verification before any debug build',
    }
    evidence['evidence_fingerprint_sha256'] = hashlib.sha256(json.dumps(evidence,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    return evidence


def _json(p):
    obj = ticket._json_file(p)
    return obj


def main(argv=None):
    ap = argparse.ArgumentParser(description='RC5 passive host + original RC4 source pin check; never builds')
    for flag in ('stage-receipt','spec','snapshot','original-source-ferry','stage-parent','receipt'):
        ap.add_argument('--'+flag,required=True)
    args = ap.parse_args(argv)
    try:
        dest = Path(args.receipt).absolute()
        if (dest.exists() or dest.is_symlink() or dest.parent.is_symlink() or
                not dest.parent.is_dir()):
            raise PreflightHold('RECEIPT_HOLD','Receipt must be a new external file')
        report = review(_json(args.stage_receipt),_json(args.spec),args.snapshot,args.original_source_ferry,args.stage_parent)
        stage_root = Path(report_source_dir(_json(args.stage_receipt)))
        # Refuse putting any report inside private staged source/workspace.
        if dest == stage_root or stage_root in dest.parents or stage_root.parent in dest.parents:
            raise PreflightHold('RECEIPT_HOLD','Receipt must not alter staged project')
        with os.fdopen(os.open(dest,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'w',encoding='utf-8') as output:
            json.dump(report,output,indent=2,sort_keys=True)
            output.write('\n')
        print(json.dumps({'decision':report['decision'],'host_metadata_complete':report['host']['host_metadata_complete_not_executable_proof'],'receipt_sha256':apk_intake.sha256(dest)}))
        return 0
    except (PreflightHold,ticket.TicketHold,HandoffError,stage.StageHold,apk_intake.IntakeError,OSError,ValueError,KeyError,TypeError) as exc:
        print(json.dumps({'decision':'HOLD','code':getattr(exc,'code','INVALID_INPUT'), 'build_executed':False, 'apk_generated':False}),file=sys.stderr)
        return 2


def report_source_dir(stage_receipt):
    project = stage_receipt.get('project_dir')
    if not isinstance(project,str):
        raise PreflightHold('RECEIPT_HOLD','Staged project path is missing')
    return project


if __name__ == '__main__':
    sys.exit(main())
