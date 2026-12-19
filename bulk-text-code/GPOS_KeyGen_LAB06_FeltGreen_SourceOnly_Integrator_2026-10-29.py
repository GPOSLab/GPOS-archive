#!/usr/bin/env python3
"""GPOS LAB06 -> KeyGen native *source-only* assembly under existing factory.

Requires the existing verified 22-file original KeyGen source on the operator's
computer. No SDK download, cloud write, APK, key, signer, update or installation.
Never edits project/recipe or an existing output directory. Preserves Owner HOLD.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sys
import shutil
import traceback

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import build_keygen_lab06_pinned_SOURCE_ONLY as native
import lab04_patch
import compact_ui_patch
import lab06_shared_form_patch
import premium_felt_theme_patch

PIN_CORRECTED_KEYCREATOR='57ffe870900005d4e63dd65ab7571296b99f667298dcd6a655460c7afbc7a1dd'
PIN_ORIGINAL_KEYCREATOR='e763e660f562ae743141722281ba257bc960f61341f56b96259aeb0149580b7d'
PIN_ICON='ba5561c4983430c27323d9f5d7a242631943fb9eee10eac6f9a70e1fe5aa806a'
PIN_LAB06_BUILDER='1b4fa5fb2020941b536ac1ced9397f396d9521f4d27c2c831222192091dbcec5'
PIN_LAB05_ORIGINAL='558ec2fe6510d7686e02192ecece74ac48dacabc0db66221a307fa00d32876b6'

class IntegrationHold(Exception): pass

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def must(test,kind):
    if not test: raise IntegrationHold(kind)

def preflight(project:Path, corrected:Path):
    # Admission before ANY output. Retain existing native source_check authority.
    for name,pin in ((ROOT/'build_keygen_lab06_pinned_SOURCE_ONLY.py',PIN_LAB06_BUILDER),
                     (ROOT/'GPOS_KeyMaker_LAB05_Compact_Temp_S8_Baker_2026-10-26.py',PIN_LAB05_ORIGINAL),
                     (ROOT/'protected_original/gpos_gold_key_icon.xml',PIN_ICON),
                     (ROOT/'overlay/app/src/lab04/res/drawable/gpos_gold_key_icon.xml',PIN_ICON),
                     (corrected,PIN_CORRECTED_KEYCREATOR)):
        must(name.is_file() and not name.is_symlink() and sha(name)==pin,
             'PINNED_SOURCE_MISSING_OR_CHANGED:'+name.name)
    source=native.source_check(project)
    k=project/'app/src/main/java/com/gpos/keymakerlab/KeyCreator.java'
    must(k.is_file() and sha(k)==PIN_ORIGINAL_KEYCREATOR,'ORIGINAL_KEYCREATOR_HASH_DRIFT')
    return source

def assemble(project:Path, corrected:Path, out:Path):
    project=project.resolve(strict=True)
    corrected=corrected.resolve(strict=True)
    must(not out.exists() and not out.is_symlink(),'OUTPUT_EXISTS_NO_OVERWRITE')
    must(out.resolve()!=project and project not in out.resolve().parents,'OUTPUT_INSIDE_PROJECT_REFUSED')
    source_receipt=preflight(project,corrected)
    # All checks above are read-only. Only now create new disposable output.
    out.mkdir(parents=True)
    manifest,res,src=native.source_workspace(project,out)
    main=src/'main/com/gpos/keymakerlab/MainActivity.java'
    before=sha(main)
    lab04_sig=lab04_patch.apply_lab04(ROOT,manifest,res,src)
    compact_sig=compact_ui_patch.apply_compact(src)
    shared_sig=lab06_shared_form_patch.apply_shared_form(src)
    # Strict visual-only modification, verified against post-LAB06 rather than old baseline.
    themed=premium_felt_theme_patch.patch(main.read_text('utf-8'))
    main.write_text(themed,'utf-8')
    main_sha=sha(main)
    target_key=src/'main/com/gpos/keymakerlab/KeyCreator.java'
    must(sha(target_key)==PIN_ORIGINAL_KEYCREATOR,'STAGED_KEYCREATOR_PIN_DRIFT')
    target_key.write_bytes(corrected.read_bytes())
    must(sha(target_key)==PIN_CORRECTED_KEYCREATOR,'CORRECTED_KEYCREATOR_STAGE_HOLD')
    app=main.read_text('utf-8')
    must('private static final boolean LAB06_PERMANENT_CREATION_APPROVED = false;' in app,
         'LAB06_PERMANENT_CREATION_GATE_MISSING')
    must('if (!LAB06_PERMANENT_CREATION_APPROVED)' in app and
         'if (!LAB06_PERMANENT_CREATION_APPROVED || !PERMANENT_UI_ENABLED)' in app,
         'LAB06_PERMANENT_DOUBLE_GUARD_MISSING')
    must('createButton.setText("CREATE PERMANENT KEY")' in app and
         'section(page, "6  PERMANENT KEY • ENCRYPTED BACKUP")' not in app,
         'SHARED_FORM_MISSING_OR_DUPLICATE')
    must(sha(res/'drawable/gpos_gold_key_icon.xml')==PIN_ICON,'APPROVED_ICON_CHANGED')
    # Never mark a source-only candidate as a built/installable APK.
    receipt={
      'schema':'gpos.keygen.lab06.feltgreen.corrected_source_assembly/1',
      'status':'SOURCE_ONLY_CANDIDATE_NOT_APK',
      'original_revision':source_receipt['pinnedGitHead'],
      'original_files_verified':source_receipt['completeSourceFilesVerified'],
      'original_main_sha256':before,
      'lab04_main_sha256':lab04_sig,
      'lab05_main_sha256':compact_sig,
      'lab06_main_sha256':shared_sig['after_sha256'],
      'feltgreen_main_sha256':main_sha,
      'corrected_keycreator_sha256':PIN_CORRECTED_KEYCREATOR,
      'original_icon_sha256':PIN_ICON,
      'original_project_modified':False,
      'native_android_compiled':False,
      'apk_built':False,'production_key_generated':False,
      'permanent_creation_approved':False,'installed':False,
      'release_authorized':False,
      'app_identity':'HOLD_PENDING_OWNER_SIGNER_LINEAGE',
    }
    (out/'SOURCE_ONLY_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n','utf-8')
    return receipt

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project',type=Path,required=True)
    parser.add_argument('--corrected-keycreator',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    try:
        result=assemble(args.project,args.corrected_keycreator,args.out)
        print('GPOS_KEYGEN_SOURCE_ONLY=PASS; NO_APK_NO_KEYS_NO_INSTALL')
        print('ASSEMBLED_MAIN_SHA256='+result['feltgreen_main_sha256'])
        return 0
    except (IntegrationHold,native.Hold,lab04_patch.PatchRefused,
            compact_ui_patch.CompactPatchRefused,lab06_shared_form_patch.SharedFormHold,
            premium_felt_theme_patch.ThemeHold,ValueError,OSError) as exc:
        print('GPOS_KEYGEN_SOURCE_ONLY=HOLD '+type(exc).__name__+':'+str(exc),file=sys.stderr)
        return 69
if __name__=='__main__':sys.exit(main())
