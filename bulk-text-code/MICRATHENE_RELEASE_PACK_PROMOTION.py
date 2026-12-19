#!/usr/bin/env python3
"""GPOS existing Release Pack / Micrathene promotion entrypoint, candidate v0.1.

Only promotes a *signed, vetted, existing* APK to the existing approved
GPOS/APK/Projects/Micrathene shelf. NO installs or API calls.

IMPORTANT: This is a LOCAL integration candidate, NOT wired to live Lil Baker.
Owner trust pin + roster live outside product build tree. Test-only credentials
are unconditionally refused. An explicit Owner-approved promotion flag is needed.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from verify_stage13_v02 import check

SAFE_VERSION = re.compile(r'^S[0-9]{2,3}(?:-[A-Za-z0-9_-]{1,24})?$')
SHELF_PARTS = ('GPOS', 'APK', 'Projects', 'Micrathene')

class Hold(Exception): pass

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(131072),b''):h.update(block)
    return h.hexdigest()

def load_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

def stage13_decision(root, candidate, signoffs, approval_root):
    # No candidate-controlled trust input. Resolve these from the established
    # Owner-controlled external trust home, not from the APK or source tree.
    pin = approval_root / 'micrathene.owner-pin.json'
    roster = approval_root / 'micrathene.issuer-roster.json'
    if approval_root.is_symlink() or pin.is_symlink() or roster.is_symlink():
        raise Hold('TRUST_PATH_SYMLINK_FORBIDDEN')
    if not all(x.is_file() for x in (pin,roster)):
        raise Hold('OWNER_TRUST_ANCHOR_NOT_CONFIGURED')
    result = check(root,candidate,roster,signoffs,pin,lab=False)
    if result['result'] != 'SIGNATURES_VALID__SEPARATE_OWNER_RELEASE_EXECUTION_REQUIRED':
        raise Hold('SPIKE_STAGE13_HOLD:'+','.join(result.get('errors',[])[:5]))
    return result

def require_approved_actual_apk_signer(apk, trust_home):
    """Check the APK *bytes* against a separately Owner-controlled cert pin.

    A textual build receipt is not a signing certificate and cannot substitute
    for apksigner verifying the actual final APK.
    """
    policy_path = trust_home / 'micrathene.approved-signers.json'
    if policy_path.is_symlink() or not policy_path.is_file():
        raise Hold('OWNER_APPROVED_SIGNER_POLICY_MISSING')
    policy=load_json(policy_path)
    approved=policy.get('cert_sha256')
    if policy.get('schema')!='gpos/micrathene-approved-android-signers/0.1' or policy.get('test_only',True):
        raise Hold('INVALID_OR_TEST_ONLY_SIGNER_POLICY')
    if not isinstance(approved,str) or not re.fullmatch(r'[0-9a-fA-F]{64}',approved):
        raise Hold('INVALID_APPROVED_SIGNER_FINGERPRINT')
    verifier=shutil.which('apksigner')
    if not verifier: raise Hold('ANDROID_APK_SIGNATURE_INSPECTOR_UNAVAILABLE')
    try:
        completed=subprocess.run([verifier,'verify','--verbose','--print-certs',str(apk)],
            capture_output=True,text=True,timeout=45,check=False)
    except (OSError,subprocess.TimeoutExpired):
        raise Hold('ANDROID_APK_SIGNATURE_INSPECTION_FAILED')
    if completed.returncode != 0:raise Hold('ANDROID_APK_SIGNATURE_INVALID')
    matches=re.findall(r'Signer #\d+ certificate SHA-256 digest:\s*([0-9a-fA-F:]{64,95})',completed.stdout)
    normalize=lambda s:s.replace(':','').lower()
    if len(matches)!=1 or normalize(matches[0])!=approved.lower():
        raise Hold('APK_SIGNER_NOT_OWNER_APPROVED')
    return normalize(matches[0])

def promote(project_root, candidate_path, signoffs_path, trust_home,
            build_receipt_path, shared_home, explicit_approval=False):
    project_root=Path(project_root).resolve()
    candidate_path=Path(candidate_path).resolve()
    signoffs_path=Path(signoffs_path).resolve()
    trust_home=Path(trust_home).absolute()  # DO NOT resolve away a symlink before checking it
    build_receipt_path=Path(build_receipt_path).resolve()
    shared_home=Path(shared_home).resolve()
    if not explicit_approval: raise Hold('NO_EXPLICIT_OWNER_PROMOTION_AUTHORIZATION')
    if not all(x.is_file() for x in (candidate_path,signoffs_path,build_receipt_path)):
        raise Hold('MISSING_VERIFIABLE_RELEASE_INPUT')
    bundle=load_json(candidate_path)
    receipt=load_json(build_receipt_path)
    if bundle.get('product') != 'Micrathene Browser':raise Hold('WRONG_PRODUCT')
    version=bundle.get('version')
    if not isinstance(version,str) or not SAFE_VERSION.fullmatch(version):raise Hold('BAD_VERSION_LABEL')
    # Build provenance must bind to exact source/product, independently of a
    # laboratory build merely returning 0. Debug APK NEVER promotes.
    if receipt.get('project') != 'micrathene' or receipt.get('installed') is not False:
        raise Hold('UNTRUSTWORTHY_BUILD_RECEIPT')
    if receipt.get('debug_signer_only') is not False:
        raise Hold('DEBUG_OR_UNKNOWN_SIGNER_FORBIDDEN')
    listed=bundle.get('artifact_evidence',{}).get('apk',{})
    rel=listed.get('path')
    if (not isinstance(rel,str) or '\\' in rel or rel.startswith('/')
        or any(p in ('','.','..') for p in rel.split('/'))):
        raise Hold('UNSAFE_APK_PATH')
    apk=project_root.joinpath(*rel.split('/'))
    if not apk.is_file() or apk.is_symlink() or not apk.resolve().is_relative_to(project_root):
        raise Hold('NO_SAFE_APK')
    if apk.suffix.lower()!='.apk' or not isinstance(listed.get('sha256'),str):
        raise Hold('INVALID_APK_IDENTITY')
    if receipt.get('apk_sha256')!=listed['sha256'] or digest(apk)!=listed['sha256']:
        raise Hold('BUILD_APK_HASH_DISAGREES')
    # Release admission requires both cryptographic role acceptance AND actual
    # independently pinned Android APK signing-certificate continuity.
    stage13_decision(project_root,candidate_path,signoffs_path,trust_home)
    require_approved_actual_apk_signer(apk,trust_home)
    shelf=shared_home.joinpath(*SHELF_PARTS)
    if not shared_home.is_dir() or shared_home.is_symlink():raise Hold('UNSAFE_SHARED_STORAGE')
    for part in (shared_home, *[shared_home.joinpath(*SHELF_PARTS[:i]) for i in range(1,5)]):
        if part.is_symlink():raise Hold('SYMLINK_SHELF_REFUSED')
    shelf.mkdir(parents=True,exist_ok=True)
    dst=shelf/f'Micrathene-Browser-{version}.apk'
    if dst.exists() or dst.is_symlink():raise Hold('EXISTING_RELEASE_NEVER_OVERWRITE')
    # Stage safely; final exclusive open avoids overwriting a concurrent release.
    tmp_path=None
    try:
        with tempfile.NamedTemporaryFile(prefix='.micrathene-stage-',suffix='.part',dir=shelf,delete=False) as target:
            tmp_path=Path(target.name)
            with apk.open('rb') as source:
                for block in iter(lambda:source.read(131072),b''):target.write(block)
            target.flush();os.fsync(target.fileno())
        if digest(tmp_path)!=listed['sha256']:raise Hold('STAGED_APK_HASH_MISMATCH')
        # Exact destination creation, O_EXCL; no overwrite on concurrency.
        fd=os.open(dst,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        try:
            with os.fdopen(fd,'wb') as writer,tmp_path.open('rb') as data:
                for block in iter(lambda:data.read(131072),b''):writer.write(block)
                writer.flush();os.fsync(writer.fileno())
        except BaseException:
            dst.unlink(missing_ok=True);raise
        if digest(dst)!=listed['sha256']:
            dst.unlink(missing_ok=True);raise Hold('FINAL_APK_HASH_MISMATCH')
        return {'status':'PREPARED_FOR_SEPARATE_OWNER_INSTALL', 'path':str(dst),
                'sha256':listed['sha256'],'version':version,'installed':False}
    finally:
        if tmp_path:tmp_path.unlink(missing_ok=True)

def main():
    p=argparse.ArgumentParser(description='Micrathene existing Release Pack gate; NO device install')
    for name in ('project_root','candidate','signoffs','build_receipt'):p.add_argument(name)
    p.add_argument('--owner-approve-promotion',action='store_true')
    args=p.parse_args()
    home=Path.home()
    try:
        # Phone path is fixed by the established GPOS project convention.
        outcome=promote(args.project_root,args.candidate,args.signoffs,
            home/'GPOS'/'Security'/'ReleaseTrust',args.build_receipt,
            home/'storage'/'shared',args.owner_approve_promotion)
        print(json.dumps(outcome,sort_keys=True));return 0
    except (Hold,OSError,ValueError,TypeError,KeyError) as e:
        print('GPOS_DEPLOYMENT_HOLD: '+str(e),file=sys.stderr);return 70
if __name__=='__main__':sys.exit(main())
