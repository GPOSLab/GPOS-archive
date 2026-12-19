#!/usr/bin/env python3
"""GPOS Universal APK Builder RC4 — preflight a previously staged Source Ferry project.

NO compilation, Gradle execution, signing, networking, SDK installation, phone work,
release, or policy authorization. Produces a factual approval-required *ticket* only.
Uses existing Source Ferry, APK intake and PPF recipe validators; it is NOT an engine.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import sys
import zipfile

import apk_intake
import source_ferry_stage as stage
from source_ferry_handoff import _original_ferry, HandoffError

SCHEMA = 'gpos.apkbuilder.manual-build-ticket/1'
RECEIPT_SCHEMA = stage.SCHEMA
MAX_RECEIPT = 128_000
MAX_SOURCE_FILES = 300


class TicketHold(Exception):
    def __init__(self, code, message):
        self.code = code
        super().__init__(message)


def _regular(path, max_bytes):
    path = Path(path)
    if path.is_symlink() or not path.is_file() or path.stat().st_size > max_bytes:
        raise TicketHold('INPUT_HOLD', 'Expected bounded regular input file')
    return path


def _json_file(path):
    try:
        obj = json.loads(_regular(path, MAX_RECEIPT).read_text('utf-8'))
    except (OSError, ValueError, UnicodeError) as exc:
        raise TicketHold('INPUT_HOLD', 'Invalid JSON input') from exc
    if not isinstance(obj, dict):
        raise TicketHold('INPUT_HOLD', 'Expected JSON object')
    return obj


def _within(path, parent):
    return path != parent and parent in path.parents


def _walk_files_exact(project, pins):
    if len(pins) == 0 or len(pins) > MAX_SOURCE_FILES:
        raise TicketHold('STAGE_HOLD', 'Unsafe source file count')
    found = set()
    # os.walk with followlinks=False; identify symlink directories and ALL unexpected leaves.
    for directory, dirs, files in os.walk(project, followlinks=False):
        here = Path(directory)
        if any((here / name).is_symlink() for name in dirs):
            raise TicketHold('STAGE_HOLD', 'Symlink in staged directory')
        for name in files:
            file = here / name
            if file.is_symlink() or not stat.S_ISREG(file.lstat().st_mode):
                raise TicketHold('STAGE_HOLD', 'Nonregular file in project')
            rel = file.relative_to(project).as_posix()
            if rel not in pins:
                raise TicketHold('STAGE_HOLD', 'Extra unpinned file in staged project')
            found.add(rel)
        if len(found) > MAX_SOURCE_FILES:
            raise TicketHold('STAGE_HOLD', 'Source exceeds file cap')
    if found != set(pins):
        raise TicketHold('STAGE_HOLD', 'Missing staged source files')


def review(stage_receipt, work_order, snapshot, ferry_source, stage_parent):
    """Recompute all trust claims; never blindly trust a supplied RC3 receipt."""
    stage_receipt = dict(stage_receipt)
    order = dict(work_order)
    if stage_receipt.get('schema') != RECEIPT_SCHEMA or stage_receipt.get('decision') != 'DISPOSABLE_PROJECT_STAGED_BUILD_NOT_EXECUTED':
        raise TicketHold('RECEIPT_HOLD', 'No accepted RC3 staging receipt')
    if any(stage_receipt.get(key) is not False for key in ('build_executed','apk_generated','signing_performed','release_authorized','device_tested')):
        raise TicketHold('RECEIPT_HOLD', 'Staging receipt claims forbidden action')
    req = order.get('request')
    if not isinstance(req, dict) or req.get('build_authorized') is not False or req.get('release_authorized') is not False or req.get('road') not in ('auto', 'ppf-gradle'):
        raise TicketHold('AUTHORITY_HOLD', 'No old engine, build or release authority is accepted')
    if order.get('source',{}).get('kind') != 'gradle-groovy':
        raise TicketHold('SOURCE_HOLD', 'Only existing Groovy Gradle source is qualified')
    original = _original_ferry(Path(ferry_source))
    snapshot = _regular(snapshot, stage.SOURCE_LIMIT)
    try:
        verified = original.verify(snapshot)
    except (original.FerryError, zipfile.BadZipFile, ValueError, OSError) as exc:
        raise TicketHold('ARCHIVE_HOLD', 'Original Source Ferry refused snapshot') from exc
    if stage_receipt.get('snapshot_sha256') != verified['zip_sha256']:
        raise TicketHold('RECEIPT_HOLD', 'Snapshot identity differs from RC3 receipt')
    source_sha = apk_intake.sha256(Path(ferry_source))
    if stage_receipt.get('source_ferry_sha256') != source_sha:
        raise TicketHold('RECEIPT_HOLD', 'Original Source Ferry version identity differs')
    with zipfile.ZipFile(snapshot) as archive:
        manifest = json.loads(archive.read('manifest.json'))
        root, pins = stage._validate_spec_and_manifest(order,manifest,original)
        manifest_recipe = stage._ppf_recipe(archive.read('source/.ppf.json'),req['variant'])
    if stage_receipt.get('verified_files') != len(pins) or verified['files_verified'] != len(pins):
        raise TicketHold('RECEIPT_HOLD','Staged file count is inconsistent')
    if stage_receipt.get('project_id') != order.get('project_id'):
        raise TicketHold('RECEIPT_HOLD','Project identity differs')
    if stage_receipt.get('ppf_recipe_reviewed') != manifest_recipe:
        raise TicketHold('RECEIPT_HOLD','PPF recipe differs from archived original')

    parent = Path(stage_parent)
    if parent.is_symlink() or not parent.is_dir():
        raise TicketHold('STAGE_HOLD','Stage parent must exist without symlink')
    parent = parent.resolve(strict=True)
    workspace = Path(stage_receipt.get('stage_workspace',''))
    project = Path(stage_receipt.get('project_dir',''))
    if not workspace.is_absolute() or not project.is_absolute() or workspace.is_symlink() or project.is_symlink():
        raise TicketHold('STAGE_HOLD', 'Staged paths must be absolute, non-symlink')
    if not workspace.is_dir() or not project.is_dir():
        raise TicketHold('STAGE_HOLD','Stage no longer exists')
    workspace = workspace.resolve(strict=True)
    project = project.resolve(strict=True)
    if workspace.parent != parent or not workspace.name.startswith('gpos_apkbuilder_rc3_') or project != workspace / root:
        raise TicketHold('STAGE_HOLD','RC3 workspace/project path relationship wrong')
    if _within(Path(snapshot).resolve(strict=True),workspace) or _within(Path(ferry_source).resolve(strict=True),workspace):
        raise TicketHold('STAGE_HOLD','Source evidence must remain outside staging')
    if workspace.stat().st_mode & 0o077:
        raise TicketHold('STAGE_HOLD','Staging directory is not private')
    _walk_files_exact(project, pins)
    for name,digest in pins.items():
        p = apk_intake.safe_file(project,name)
        if apk_intake.sha256(p) != digest:
            raise TicketHold('SOURCE_HASH_HOLD','Staged source changed')
    try:
        inspection, status = apk_intake.inspect(workspace,order)
    except (apk_intake.IntakeError,ValueError,KeyError) as exc:
        raise TicketHold('STATIC_HOLD', 'Existing intake rejected staged project') from exc
    if status != 0 or inspection.get('decision') != 'STATIC_ADMISSION_PASS_ONLY':
        raise TicketHold('STATIC_HOLD','Existing intake no longer passes')
    if inspection.get('source_fingerprint') != stage_receipt.get('source_fingerprint'):
        raise TicketHold('RECEIPT_HOLD', 'RC3 source fingerprint mismatch')
    if stage_receipt.get('verified_source_bytes') != sum(apk_intake.safe_file(project,n).stat().st_size for n in pins):
        raise TicketHold('RECEIPT_HOLD', 'Staged source total does not match')
    staged_manifest = _json_file(project/'.ppf.json')
    if staged_manifest.get('schema') != 1 or not isinstance(staged_manifest.get('actions'),dict):
        raise TicketHold('PPF_HOLD','Invalid staged PPF manifest')
    action = staged_manifest['actions'].get('build')
    if not isinstance(action,dict) or set(action)-{'command','timeout_seconds','artifacts','working_dir'}:
        raise TicketHold('PPF_HOLD','Unexpected PPF build action fields')
    recipe=stage._ppf_recipe((project/'.ppf.json').read_bytes(),req['variant'])
    if recipe!=manifest_recipe:
        raise TicketHold('PPF_HOLD','Staged build recipe differs')
    # Strictly deny preexisting binary outputs (a fresh build later must prove generation).
    if any(project.rglob('*.apk')):
        raise TicketHold('STAGE_HOLD','APK already present; cannot prove new output')
    digest = hashlib.sha256(json.dumps({'source':inspection['source_fingerprint'],'snapshot':verified['zip_sha256'],
                  'build_recipe':recipe,'project_id':order['project_id']},sort_keys=True,separators=(',',':')).encode()).hexdigest()
    return {
        'schema':SCHEMA, 'decision':'HOLD_BUILD_APPROVAL_REQUIRED',
        'qualification':'SOURCE_REHYDRATION_AND_DEBUG_RECIPE_VALIDATED_ONLY',
        'project_id':order['project_id'], 'project_dir':str(project),
        'source_fingerprint':inspection['source_fingerprint'], 'source_files_verified':len(pins),
        'original_source_ferry_sha256':source_sha, 'snapshot_sha256':verified['zip_sha256'],
        'ppf_action':'build', 'ppf_manifest':'.ppf.json', 'reviewed_command_NOT_EXECUTED':recipe['command'],
        'expected_debug_apk_NOT_CREATED':recipe['artifact'], 'ppf_timeout_cap_seconds':recipe['timeout_seconds'],
        'manual_ticket_sha256':digest,
        'owner_build_authorized':False,'release_authorized':False,'build_executed':False,
        'apk_generated':False,'signing_performed':False,'device_tested':False,
        'original_apk_builder_v099_qualified':False,
        'tool002_evidence':'SOURCE_ONLY_BUILD_APK_INSTALL_DEVICE_NOT_OBSERVED',
        'next':'Check quota/host and obtain separate Owner approval before PPF build; after build run original TOOL002 or matching evidence inspection'
    }


def main(argv=None):
    p=argparse.ArgumentParser(description='RC4 original-Ferry staged source -> manual approval ticket ONLY')
    p.add_argument('--stage-receipt',required=True)
    p.add_argument('--spec',required=True)
    p.add_argument('--snapshot',required=True)
    p.add_argument('--original-source-ferry',required=True)
    p.add_argument('--stage-parent',required=True)
    p.add_argument('--receipt',required=True)
    a=p.parse_args(argv)
    try:
        dest=Path(a.receipt).absolute()
        parent=dest.parent
        if dest.is_symlink() or dest.exists() or parent.is_symlink() or not parent.is_dir():
            raise TicketHold('RECEIPT_HOLD','Receipt destination must be a new file in existing non-symlink directory')
        r=review(_json_file(a.stage_receipt),_json_file(a.spec),Path(a.snapshot),Path(a.original_source_ferry),Path(a.stage_parent))
        project=Path(r['project_dir'])
        if dest == project or _within(dest,project.parent):
            raise TicketHold('RECEIPT_HOLD', 'Evidence must be outside staged source and snapshot location')
        with os.fdopen(os.open(dest, os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'w',encoding='utf-8') as out:
            json.dump(r,out,indent=2,sort_keys=True)
            out.write('\n')
        print(json.dumps(r,sort_keys=True))
        return 0
    except (TicketHold,HandoffError,stage.StageHold,apk_intake.IntakeError,OSError,ValueError,TypeError,KeyError) as exc:
        print(json.dumps({'decision':'HOLD','code':getattr(exc,'code','INVALID_INPUT'),
                 'reason':str(exc),'build_executed':False,'apk_generated':False}),file=sys.stderr)
        return 2


if __name__=='__main__':sys.exit(main())
