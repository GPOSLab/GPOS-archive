#!/data/data/com.termux/files/usr/bin/python3
"""GPOS Local Files v1.1: offline, on-demand, restrictive Grandma file tool.

No networking, external services, background process, app install or secret access.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
from pathlib import Path
import stat
import sys
import time

TOOLS = Path.home() / 'GPOS' / 'LocalTools'
ROOT = Path.home() / 'storage' / 'shared' / 'GPOS'
# Intentionally excludes BACKUPS, Builder, LIBRARY, _ASSISTANT, APK (legacy), RELEASED.
READ_SHELVES = ('Downloads', 'Test', 'Applications', 'APKs/TEST', 'APKs/INSTALLED')
SOURCE_SHELVES = ('Downloads', 'Test')
DEST_SHELVES = ('Test', 'Applications', 'APKs/TEST')
# Protected artifact classes must use a dedicated verified GPOS build/app workflow.
SENSITIVE_NAME = re.compile(r'(?i)(keygen|key.generator|permanent|signer|backup|secret|password|token|keystore|credential|private|\.p12|\.pem)')
DEBUG_TEST_NAME = re.compile(r'(?i)(?:^|[-_. ])(?:debug|test)(?:[-_. ]|$)')
REQUIRED = ('Applications', 'Downloads', 'Test', 'APKs', 'APKs/TEST',
            'APKs/RELEASED', 'APKs/ARCHIVE', 'APKs/INSTALLED', '_ASSISTANT')

class Hold(Exception):
    pass


def guarded_root(root: Path):
    if root.is_symlink() or not root.is_dir():
        raise Hold('GPOS_ROOT_UNAVAILABLE_OR_LINK')
    return root


def path_parts(root: Path, rel: str, shelves: tuple[str, ...]):
    # Allow a file under a permitted shelf, never the shelf itself.
    if not rel or rel.startswith('/') or '\\' in rel or '\x00' in rel:
        raise Hold('BAD_RELATIVE_PATH')
    pieces = rel.split('/')
    if any(x in ('', '.', '..') for x in pieces):
        raise Hold('PATH_TRAVERSAL_OR_EMPTY_SEGMENT')
    if len(pieces) < 2 or not any(rel.startswith(s + '/') for s in shelves):
        raise Hold('NOT_ALLOWED_SHELF')
    p = root
    for piece in pieces:
        p = p / piece
        if p.is_symlink():
            raise Hold('SYMLINK_IN_PATH')
    return p


def require_regular(p: Path):
    try:
        st = p.lstat()
    except FileNotFoundError:
        raise Hold('SOURCE_MISSING')
    if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
        raise Hold('SOURCE_NOT_REGULAR')
    return st


def sha(p: Path):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def receipt(tools: Path, record: dict):
    if tools.is_symlink() or tools.parent.is_symlink():
        raise Hold('UNSAFE_TOOL_HOME')
    outdir = tools / 'receipts'
    if outdir.is_symlink():
        raise Hold('UNSAFE_RECEIPT_DIR')
    outdir.mkdir(mode=0o700, parents=True, exist_ok=True)
    token = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime()) + '-' + os.urandom(3).hex()
    fname = outdir / ('FILES-' + token + '.json')
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    fd = os.open(fname, flags, 0o600)
    with os.fdopen(fd, 'w', encoding='utf8') as f:
        json.dump({'tool': 'GPOS_LOCAL_FILES_V1_1', 'time_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), **record}, f, indent=2)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    return fname


def folders(root: Path, tools: Path):
    # All-or-nothing preflight for collisions/symlinks before making directories.
    for rel in REQUIRED:
        p = root
        for part in rel.split('/'):
            p = p / part
            if p.is_symlink() or (p.exists() and not p.is_dir()):
                raise Hold('FOLDER_COLLISION_' + rel)
    created = []
    for rel in REQUIRED:
        p = root / rel
        if not p.is_dir():
            p.mkdir(mode=0o755)
            created.append(rel)
    note = receipt(tools, {'operation':'folders','created':created,'protected':['APK','BACKUPS','LIBRARY','Builder','APKs/RELEASED']})
    print('GPOS_FILES_FOLDERS_PASS created=' + str(len(created)))
    print('RECEIPT=' + str(note))


def scan(root: Path, tools: Path):
    entries = []
    for rel in READ_SHELVES + ('APK',):
        target = root / rel
        p = root
        unsafe = False
        for part in rel.split('/'):
            p = p / part
            if p.is_symlink():
                unsafe = True
                break
        if unsafe:
            entries.append({'shelf':rel,'state':'HOLD_SYMLINK'})
            continue
        if not target.exists():
            entries.append({'shelf':rel,'state':'MISSING'})
            continue
        if not target.is_dir():
            entries.append({'shelf':rel,'state':'HOLD_NOT_DIRECTORY'})
            continue
        total = 0
        names = []
        # Bounded direct-child inventory; don't recursively read protected trees.
        for item in target.iterdir():
            total += 1
            if len(names) < 100:
                try:
                    st = item.lstat()
                    typ = 'link' if item.is_symlink() else 'directory' if stat.S_ISDIR(st.st_mode) else 'file' if stat.S_ISREG(st.st_mode) else 'other'
                    names.append({'name':item.name,'type':typ,'bytes':st.st_size if typ=='file' else None})
                except OSError:
                    names.append({'name':item.name,'type':'unreadable'})
        entries.append({'shelf':rel,'state':'OK','direct_children':total,'items':names,'truncated':total>100})
        print(rel + ': ' + str(total) + ' direct items')
    note = receipt(tools, {'operation':'scan','shelves':entries})
    print('GPOS_FILES_SCAN_PASS')
    print('RECEIPT=' + str(note))


def plan(root: Path, tools: Path):
    # Inspect only GPOS/Downloads names, never read protected/private trees.
    guarded_root(root)
    source = root / 'Downloads'
    if source.is_symlink() or not source.is_dir():
        raise Hold('DOWNLOADS_MISSING_OR_LINK')
    rows = []
    candidates = 0
    for entry in sorted(source.iterdir(), key=lambda x: x.name.casefold()):
        if entry.is_symlink() or not entry.is_file():
            status = 'KEEP_NON_REGULAR_OR_LINK'
        elif SENSITIVE_NAME.search(entry.name):
            status = 'KEEP_PROTECTED_REVIEW'
        elif entry.suffix.casefold() == '.apk' and DEBUG_TEST_NAME.search(entry.stem):
            dest = root / 'Test' / entry.name
            if dest.is_symlink():
                status = 'HOLD_DEST_LINK'
            elif dest.exists():
                status = 'MATCH_ALREADY_STAGED' if dest.is_file() and sha(entry)==sha(dest) else 'HOLD_DEST_EXISTS'
            else:
                status = 'CANDIDATE_COPY_TO_TEST'
                candidates += 1
        else:
            status = 'KEEP_REVIEW'
        rows.append({'name': entry.name, 'status': status})
        print('PLAN=' + status + ' FILE=' + entry.name)
    note = receipt(tools, {'operation': 'plan', 'candidates': candidates, 'entries': rows, 'no_files_moved': True})
    print('GPOS_FILES_PLAN_PASS candidates=' + str(candidates))
    print('RECEIPT=' + str(note))


def transfer(root: Path, tools: Path, src_rel: str, dst_rel: str, move: bool):
    guarded_root(root)
    source = path_parts(root, src_rel, SOURCE_SHELVES)
    destination = path_parts(root, dst_rel, DEST_SHELVES)
    if source == destination:
        raise Hold('SAME_PATH')
    if SENSITIVE_NAME.search(source.name) or SENSITIVE_NAME.search(destination.name):
        raise Hold('PROTECTED_ARTIFACT_REQUIRES_SPECIAL_WORKFLOW')
    if source.parent == destination.parent:
        raise Hold('SAME_SHELF_USE_RENAME_SEPARATELY')
    source_stat = require_regular(source)
    if destination.exists() or destination.is_symlink():
        raise Hold('DESTINATION_EXISTS_NO_OVERWRITE')
    if not destination.parent.is_dir() or destination.parent.is_symlink():
        raise Hold('DESTINATION_PARENT_MISSING_OR_LINK')
    src_hash = sha(source)
    fresh = source.stat()
    if (fresh.st_ino, fresh.st_dev, fresh.st_size, fresh.st_mtime_ns) != (source_stat.st_ino, source_stat.st_dev, source_stat.st_size, source_stat.st_mtime_ns):
        raise Hold('SOURCE_CHANGED_WHILE_HASHING')
    # Stage destination with O_EXCL and verify bytes before considering removal of source.
    # If interrupted mid-copy, a partial destination may remain; source is preserved.
    dest_created = False
    try:
        fd = os.open(destination, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        dest_created = True
        with os.fdopen(fd, 'wb') as out, source.open('rb') as inp:
            while True:
                buf = inp.read(1024 * 1024)
                if not buf:
                    break
                out.write(buf)
            out.flush()
            os.fsync(out.fileno())
        if sha(destination) != src_hash or destination.stat().st_size != source_stat.st_size:
            raise Hold('COPY_VERIFY_MISMATCH_SOURCE_KEPT')
        fresh = source.stat()
        if (fresh.st_ino, fresh.st_dev, fresh.st_size, fresh.st_mtime_ns) != (source_stat.st_ino, source_stat.st_dev, source_stat.st_size, source_stat.st_mtime_ns) or sha(source) != src_hash:
            raise Hold('SOURCE_CHANGED_POST_COPY_SOURCE_KEPT')
        if move:
            # Durable proof of a byte-identical destination BEFORE source removal.
            # If final receipt writing fails, the protected pre-deletion receipt remains.
            pre = receipt(tools, {'operation':'verified_move_predelete', 'source':src_rel,
                                  'destination':dst_rel,'sha256':src_hash,'bytes':source_stat.st_size,
                                  'source_deleted':False})
            if source.is_symlink() or not source.is_file():
                raise Hold('SOURCE_CHANGED_TO_LINK_BEFORE_DELETE')
            source.unlink()
        note = receipt(tools, {'operation':'move_complete' if move else 'copy_complete','source':src_rel,
                               'destination':dst_rel,'sha256':src_hash,'bytes':source_stat.st_size,
                               'source_deleted':bool(move)})
        print('GPOS_FILES_' + ('MOVE' if move else 'COPY') + '_PASS sha256=' + src_hash)
        if move:
            print('PREDELETE_RECEIPT=' + str(pre))
        print('RECEIPT=' + str(note))
    except BaseException:
        # Clean a newly-created incomplete copy only if original still exists.
        # For an interruption after source deletion, keep the verified destination.
        if dest_created and source.exists():
            try:
                destination.unlink()
            except OSError:
                pass
        raise


def main(argv=None, root=ROOT, tools=TOOLS):
    p = argparse.ArgumentParser(prog='gpos-files', description='GPOS offline file tool. No network, no daemons.')
    subs = p.add_subparsers(dest='action', required=True)
    for a in ('scan','plan','folders','copy','move'):
        sub = subs.add_parser(a)
        if a in ('copy','move'):
            sub.add_argument('source', help='relative to GPOS/; Downloads or Test only')
            sub.add_argument('destination', help='relative to GPOS/; Test, Applications, APKs/TEST')
    args = p.parse_args(argv)
    try:
        guarded_root(root)
        if args.action == 'scan': scan(root, tools)
        elif args.action == 'plan': plan(root, tools)
        elif args.action == 'folders': folders(root, tools)
        else: transfer(root, tools, args.source, args.destination, args.action=='move')
        return 0
    except (Hold, OSError) as e:
        print('GPOS_FILES_HOLD=' + str(e), file=sys.stderr)
        return 40

if __name__ == '__main__':
    sys.exit(main())
