#!/usr/bin/env python3
"""GPOS APK Builder RC7 -- OFFLINE official Gradle 8.9 station, not a compiler.

No network, subprocess, device, CI, installation or Android build is ever invoked.
No original project is edited.  A candidate distribution and wrapper JAR must
match hashes published by Gradle before either may be staged to a marked,
new disposable output directory. Builds remain separate Owner/PPF gates.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import stat
import sys
import tempfile
import zipfile

VERSION = '8.9'
AGP = '8.7.3'
GRADLE_URL = 'https://services.gradle.org/distributions/gradle-8.9-bin.zip'
BIN_SHA = 'd725d707bfabd4dfdc958c624003b3c80accc03f7037b5122c4b1d0ef15cecab'
WRAPPER_JAR_SHA = '498495120a03b9a6ab5d155f5de3c8f0d986a449153702fb80fc80e134484f17'
MARKER = '.gpos_rc7_disposable_only'
SCHEMA = 'gpos.apkbuilder.gradle-station.rc7/1'
MAX_ZIP_SIZE = 250 * 1024 * 1024  # input ZIP bound; official 8.9 bin ~130 MB
MAX_UNPACKED = 750 * 1024 * 1024
MAX_ENTRIES = 10000
MAX_WRAPPER_JAR = 512 * 1024

class Hold(Exception):
    def __init__(self, code):
        self.code = code
        super().__init__(code)


def sha256_file(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def regular_file(path, max_bytes):
    p = Path(path)
    if not p.is_absolute():
        raise Hold('HOLD_ABSOLUTE_INPUT_REQUIRED')
    try:
        if any(x.is_symlink() for x in (p, *p.parents)):
            raise Hold('HOLD_SYMLINK_INPUT')
        st = p.stat()
        if not stat.S_ISREG(st.st_mode) or st.st_size > max_bytes or st.st_size == 0:
            raise Hold('HOLD_INVALID_INPUT_FILE')
    except (OSError, ValueError):
        raise Hold('HOLD_INPUT_MISSING')
    return p


def verify_official(distribution=None, wrapper=None):
    """Read-only verification; no 'permission to compile' ever returned."""
    result = {'schema': SCHEMA, 'gradle_version': VERSION, 'agp': AGP,
              'gradle_zip_expected_sha256': BIN_SHA,
              'wrapper_jar_expected_sha256': WRAPPER_JAR_SHA,
              'sdk_platform': 'android-34', 'sdk_build_tools_min': '34.0.0',
              'jdk_min': 17, 'build_permission': False,
              'network_used': False, 'commands_executed': False,
              'distribution_status': 'MISSING', 'wrapper_status': 'MISSING'}
    checks = [('distribution_status', distribution, BIN_SHA, MAX_ZIP_SIZE),
              ('wrapper_status', wrapper, WRAPPER_JAR_SHA, MAX_WRAPPER_JAR)]
    for name, raw, expected, limit in checks:
        if raw is None:
            continue
        try:
            path = regular_file(raw, limit)
            digest = sha256_file(path)
            result[name] = 'VERIFIED' if digest == expected else 'HASH_MISMATCH'
            if digest != expected:
                result[name + '_observed_sha256'] = digest
        except Hold as ex:
            result[name] = ex.code
    result['status'] = ('VERIFIED_ASSETS_NOT_BUILD_APPROVAL'
                        if result['distribution_status'] == 'VERIFIED' and
                           result['wrapper_status'] == 'VERIFIED'
                        else 'HOLD_OFFICIAL_BINARIES_NOT_VERIFIED')
    return result


def _safe_archive_entries(z):
    entries = z.infolist()
    if len(entries) > MAX_ENTRIES:
        raise Hold('HOLD_ARCHIVE_TOO_MANY_ENTRIES')
    seen, total = set(), 0
    for f in entries:
        name = f.filename
        parts = name.split('/')
        if (not name.startswith('gradle-8.9/') or name.startswith('/') or
            '\\' in name or '\x00' in name or any(p in ('', '.', '..') for p in parts[:-1]) or
            (not f.is_dir() and parts[-1] in ('', '.', '..')) or
            (len(parts) > 16)):
            raise Hold('HOLD_ARCHIVE_PATH')
        if name in seen:
            raise Hold('HOLD_ARCHIVE_DUPLICATE')
        seen.add(name)
        mode = (f.external_attr >> 16)
        if stat.S_IFMT(mode) == stat.S_IFLNK:
            raise Hold('HOLD_ARCHIVE_SYMLINK')
        if stat.S_IFMT(mode) not in (0, stat.S_IFREG, stat.S_IFDIR):
            raise Hold('HOLD_ARCHIVE_SPECIAL_FILE')
        total += f.file_size
        if total > MAX_UNPACKED:
            raise Hold('HOLD_ARCHIVE_UNPACKED_LIMIT')
    if not {'gradle-8.9/bin/gradle', 'gradle-8.9/lib/gradle-launcher-8.9.jar'} <= seen:
        raise Hold('HOLD_ARCHIVE_MISSING_LAUNCHER')
    return entries


def _check_sandbox(sandbox):
    p = Path(sandbox)
    if not p.is_absolute() or any(q.is_symlink() for q in (p, *p.parents)):
        raise Hold('HOLD_SANDBOX_PATH')
    if not p.is_dir() or not (p / MARKER).is_file() or (p / MARKER).is_symlink():
        raise Hold('HOLD_SANDBOX_MARKER')
    if (p / MARKER).read_bytes() != b'GPOS_RC7_DISPOSABLE\n':
        raise Hold('HOLD_SANDBOX_MARKER')
    return p


def stage_verified(distribution, wrapper, sandbox):
    """Only authentic inputs; stage into a *new* disposable station directory.

    Never edits Android sources or runs Gradle. Does not produce a runnable
    wrapper script: official scripts must be generated by Gradle's wrapper task.
    """
    s = _check_sandbox(sandbox)
    out = s / 'gradle_station_8_9'
    if out.exists() or out.is_symlink():
        raise Hold('HOLD_STATION_ALREADY_EXISTS')
    status = verify_official(distribution, wrapper)
    if status['status'] != 'VERIFIED_ASSETS_NOT_BUILD_APPROVAL':
        raise Hold('HOLD_OFFICIAL_BINARIES_NOT_VERIFIED')
    dist = regular_file(distribution, MAX_ZIP_SIZE)
    jar = regular_file(wrapper, MAX_WRAPPER_JAR)
    with zipfile.ZipFile(dist) as z:
        entries = _safe_archive_entries(z)
        tmp = Path(tempfile.mkdtemp(prefix='.rc7_staging_', dir=s))
        try:
            for item in entries:
                dest = tmp.joinpath(*item.filename.split('/'))
                if item.is_dir():
                    dest.mkdir(parents=True, exist_ok=True)
                else:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    with z.open(item) as src, dest.open('xb') as target:
                        shutil.copyfileobj(src, target, length=1024 * 1024)
            # This is a verified *asset storage* area, not a Gradle Wrapper.
            shutil.copyfile(jar, tmp / 'gradle-8.9-wrapper-verified.jar')
            (tmp / 'gradle_wrapper.properties.reference').write_text(
                'distributionUrl=https\\://services.gradle.org/distributions/gradle-8.9-bin.zip\n'
                f'distributionSha256Sum={BIN_SHA}\n', encoding='utf-8')
            (tmp / 'STATION_HOLD.json').write_text(json.dumps({
                'schema': SCHEMA, 'status': 'ASSETS_STAGED_NOT_EXECUTED',
                'build_permission': False, 'network_used': False,
                'gradle_version': VERSION, 'distribution_sha256': BIN_SHA,
                'wrapper_jar_sha256': WRAPPER_JAR_SHA,
                'next_gate': 'QUALIFY_JDK_SDK_AND_OFFICIAL_WRAPPER_THEN_OWNER_BUILD_GATE'
            }, indent=2) + '\n', encoding='utf-8')
            tmp.rename(out)
        except BaseException:
            shutil.rmtree(tmp, ignore_errors=True)
            raise
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description='GPOS RC7 offline official Gradle station (never builds APK)')
    ap.add_argument('action', choices=('inspect', 'stage'))
    ap.add_argument('--distribution', type=Path)
    ap.add_argument('--wrapper', type=Path)
    ap.add_argument('--sandbox', type=Path)
    args = ap.parse_args(argv)
    if args.action == 'stage' and (not args.distribution or not args.wrapper or not args.sandbox):
        print(json.dumps({'status': 'HOLD_STAGE_NEEDS_VERIFIED_FILES_AND_SANDBOX'}))
        return 2
    if args.action == 'inspect':
        result = verify_official(args.distribution, args.wrapper)
        print(json.dumps(result, sort_keys=True))
        return 0 if result['status'] == 'VERIFIED_ASSETS_NOT_BUILD_APPROVAL' else 2
    try:
        out = stage_verified(args.distribution, args.wrapper, args.sandbox)
        print(json.dumps({'status': 'ASSETS_STAGED_NOT_EXECUTED', 'path': str(out), 'build_permission': False}))
        return 0
    except (Hold, OSError, zipfile.BadZipFile) as exc:
        print(json.dumps({'status': exc.code if isinstance(exc, Hold) else 'HOLD_ARCHIVE_INVALID', 'build_permission': False}))
        return 2

if __name__ == '__main__':
    sys.exit(main())
