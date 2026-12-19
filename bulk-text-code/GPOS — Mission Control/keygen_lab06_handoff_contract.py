#!/usr/bin/env python3
"""GPOS existing KeyGen LAB06 handoff: lesson 5, evidence-bearing seam contract.

A narrowly scoped, isolated check of the source-qa -> production handoff.
Not an installed GPOS hook, production gate, cryptographic security audit, or APK.
Run in a disposable scratch clone. No originals are rewritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EXPECTED_LAB05_SHA = '558ec2fe6510d7686e02192ecece74ac48dacabc0db66221a307fa00d32876b6'
EXPECTED_FILES = ('lab06_shared_form_patch.py','test_lab06_shared_form.py','run_lab06_java_child.py')
PROTECTED = ('native_android_compile', 'native_android_runtime', 'physical_s8_test')

class HandoffHold(Exception):
    pass

def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def enforce(condition: bool, label: str):
    if not condition: raise HandoffHold(label)

def validate_receipt(source: Path, receipt: dict, lab05: Path) -> dict:
    enforce(receipt.get('status') == 'YELLOW', 'DISPOSITION_NOT_YELLOW')
    enforce(receipt.get('scope') == 'source and Java stub child only','WRONG_EVIDENCE_SCOPE')
    enforce(receipt.get('permanent_owner_gate') == 'HOLD','OWNER_PERMANENT_GATE_CROSSED')
    for field in PROTECTED:
        enforce(receipt.get(field) == 'NOT_RUN',f'UNSUPPORTED_{field.upper()}_CLAIM')
    enforce(receipt.get('python_source_checks_pass') == 18,'SOURCE_EXPECTATION_CHANGED')
    enforce(receipt.get('java_stub_event_checks_pass') == 16,'JAVA_EXPECTATION_CHANGED')
    enforce(receipt.get('source_original_preserved') is True,'ORIGINAL_NOT_PRESERVED')
    enforce(lab05.is_file() and digest(lab05)==EXPECTED_LAB05_SHA,'ORIGINAL_LAB05_IDENTITY_HOLD')
    pins=receipt.get('files')
    enforce(isinstance(pins,dict),'SOURCE_MANIFEST_MISSING')
    for filename in EXPECTED_FILES:
        path=source/filename
        meta=pins.get(filename)
        enforce(isinstance(meta,dict) and path.is_file(),f'FILE_MISSING_{filename}')
        enforce(meta.get('bytes')==path.stat().st_size,f'SIZE_MISMATCH_{filename}')
        enforce(meta.get('sha256')==digest(path),f'PIN_MISMATCH_{filename}')
    # Verify that the protection resides in the executable patch, not only a card.
    code=(source/'lab06_shared_form_patch.py').read_text('utf-8')
    enforce('LAB06_PERMANENT_CREATION_APPROVED = false;' in code,'CREATE_GUARD_MISSING')
    enforce('if (!LAB06_PERMANENT_CREATION_APPROVED)' in code,'METHOD_GUARD_MISSING')
    enforce('createButton.setText("CREATE PERMANENT KEY")' in code,'MODE_BUTTON_MISSING')
    enforce('permanentBackupFields.setVisibility(View.VISIBLE)' in code,'PERMANENT_FIELDS_MISSING')
    enforce('permanentBackupFields.setVisibility(View.GONE)' in code,'TEMPORARY_FIELDS_MISSING')
    return {f:digest(source/f) for f in EXPECTED_FILES}

def rerun_pinned_tests(source: Path) -> dict:
    # Re-execute exact pinned files, in a fresh scratch folder. Not trust-only receipts.
    with tempfile.TemporaryDirectory(prefix='gpos_lesson5_contract_') as td:
        scratch=Path(td)
        for name in EXPECTED_FILES:
            shutil.copy2(source/name,scratch/name)
        p=subprocess.run([sys.executable,'-B','-m','unittest','-v','test_lab06_shared_form'],
                         cwd=scratch,capture_output=True,text=True,timeout=35)
        results=p.stdout+'\n'+p.stderr
        enforce(p.returncode==0 and re.search(r'Ran 18 tests\b',results) and '\nOK' in results,
                'SOURCE_TEST_EXECUTION_HOLD')
        j=subprocess.run([sys.executable,'-B','run_lab06_java_child.py'],
                         cwd=scratch,capture_output=True,text=True,timeout=50)
        matches=re.findall(r'^PASS ',j.stdout,re.M)
        enforce(j.returncode==0 and len(matches)==16 and 'LAB06_JAVA_CHILD_PASS 16' in j.stdout,
                'JAVA_TEST_EXECUTION_HOLD')
        java_receipt=json.loads((scratch/'LAB06_JAVA_CHILD_VERIFICATION.json').read_text('utf-8'))
        enforce(java_receipt.get('android_runtime_proof') is False and
                java_receipt.get('native_apk_compiled') is False and
                java_receipt.get('passed')==16 and java_receipt.get('failed')==0,
                'JAVA_SCOPE_INFLATION')
        return {'source_suite':'18/18 ACTUALLY RERUN',
                'java_stub_suite':'16/16 ACTUALLY COMPILED_AND_RUN',
                'android_native':'NOT_RUN','s8_phone':'NOT_RUN'}

def qualify(source: Path, receipt: dict, lab05: Path, replay: bool=True) -> dict:
    hashes=validate_receipt(source,receipt,lab05)
    checks=rerun_pinned_tests(source) if replay else {'tests':'NOT_REPLAYED'}
    return {
        'lesson':'Surprise Expedition #5 — Bacterial contracts',
        'scope':'Existing GPOS KeyGen LAB06 SOURCE QA -> Production seam (disposable only)',
        'result':'PASS_SOURCE_HANDOFF_ONLY',
        'next_gate':'HOLD_NATIVE_APK_AND_ANDROID9_REAL_UI',
        'permanent_signer':'OWNER_HOLD',
        'files_sha256':hashes,
        'executed':checks,
        'promotion':'NOT_AUTOMATIC; NOT_INSTALLED_AS_GLOBAL_GPOS_GATE',
    }

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,required=True)
    parser.add_argument('--receipt',type=Path,required=True)
    parser.add_argument('--lab05',type=Path,required=True)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    try:
        data=json.loads(args.receipt.read_text('utf-8'))
        result=qualify(args.source,data,args.lab05)
    except (HandoffHold,ValueError,KeyError,OSError,subprocess.TimeoutExpired) as exc:
        print('LESSON5_HANDOFF_HOLD:',str(exc))
        raise SystemExit(2)
    if args.output:
        args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('LESSON5_SOURCE_HANDOFF_PASS; NATIVE_ANDROID_HOLD')
    return 0

if __name__=='__main__':raise SystemExit(main())
