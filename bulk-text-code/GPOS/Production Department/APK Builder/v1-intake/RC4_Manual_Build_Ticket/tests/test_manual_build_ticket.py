"""Donkey RC4: real six-file R&R Source Ferry archive -> manual-only build ticket."""
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from zipfile import ZipFile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import apk_intake
import manual_build_ticket as ticket
import source_ferry_stage
from source_ferry_handoff import _original_ferry

ORIGINAL=Path(os.environ.get('GPOS_SOURCE_FERRY_ORIGINAL','/no/verified/ferry'))
EVIDENCE=Path(os.environ.get('GPOS_APK_BUILDER_RC3_EVIDENCE_ZIP','/missing/evidence'))

class TicketDonkeyTest(unittest.TestCase):
    def setUp(self):
        if not ORIGINAL.is_file() or not EVIDENCE.is_file():
            self.fail('RC4 INTEGRATION HOLD: exact original Source Ferry and R&R evidence required; never skip')
        self.tmp=tempfile.TemporaryDirectory(prefix='gpos_rc4_donkey_')
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.out=self.root/'evidence';self.out.mkdir()
        self.stage_parent=self.root/'stage';self.stage_parent.mkdir()
        with ZipFile(EVIDENCE) as z:
            self.snap=self.root/'snapshot.zip';self.snap.write_bytes(z.read('evidence/original_ferry_snapshot.zip'))
            self.order=json.loads(z.read('evidence/original_pinned_workorder.json'))
        self.stage_receipt=source_ferry_stage.receive(self.snap,self.order,ORIGINAL,self.stage_parent)
        self.project=Path(self.stage_receipt['project_dir'])

    def review(self,record=None,order=None,snapshot=None,original=None,parent=None):
        return ticket.review(record if record is not None else self.stage_receipt,
                order if order is not None else self.order,
                snapshot if snapshot is not None else self.snap,
                original if original is not None else ORIGINAL,
                parent if parent is not None else self.stage_parent)

    def holds(self,code,**kw):
        with self.assertRaises(ticket.TicketHold) as caught:self.review(**kw)
        self.assertEqual(caught.exception.code,code)

    def test_real_ticket_requires_owner_approval(self):
        r=self.review()
        self.assertEqual(r['decision'],'HOLD_BUILD_APPROVAL_REQUIRED')
        self.assertEqual(r['source_files_verified'],6)
        self.assertFalse(r['build_executed'])
        self.assertFalse(r['owner_build_authorized'])
        self.assertFalse(r['apk_generated'])
        self.assertFalse(r['signing_performed'])
        self.assertFalse(r['original_apk_builder_v099_qualified'])
        self.assertEqual(r['ppf_action'],'build')
        self.assertEqual(r['reviewed_command_NOT_EXECUTED'],['gradle',':app:assembleDebug','--no-daemon'])
        self.assertEqual(r['expected_debug_apk_NOT_CREATED'],'app/build/outputs/apk/debug/app-debug.apk')

    def test_ticket_deterministic(self):
        r1=self.review();r2=self.review()
        self.assertEqual(r1['manual_ticket_sha256'],r2['manual_ticket_sha256'])

    def test_no_source_mutations(self):
        before={p:apk_intake.sha256(self.project/p) for p in self.order['source']['pins']}
        self.review()
        self.assertEqual(before,{p:apk_intake.sha256(self.project/p) for p in before})
        self.assertFalse(list(self.project.rglob('*.apk')))

    def test_bad_receipt_schema(self):
        r=copy.deepcopy(self.stage_receipt);r['schema']='unknown';self.holds('RECEIPT_HOLD',record=r)

    def test_bad_decision(self):
        r=copy.deepcopy(self.stage_receipt);r['decision']='APK_BUILT';self.holds('RECEIPT_HOLD',record=r)

    def test_forged_build_executed(self):
        r=copy.deepcopy(self.stage_receipt);r['build_executed']=True;self.holds('RECEIPT_HOLD',record=r)

    def test_forged_signature(self):
        r=copy.deepcopy(self.stage_receipt);r['signing_performed']=True;self.holds('RECEIPT_HOLD',record=r)

    def test_forged_release(self):
        r=copy.deepcopy(self.stage_receipt);r['release_authorized']=True;self.holds('RECEIPT_HOLD',record=r)

    def test_wrong_project_id(self):
        r=copy.deepcopy(self.stage_receipt);r['project_id']='other';self.holds('RECEIPT_HOLD',record=r)

    def test_wrong_project_bytes(self):
        r=copy.deepcopy(self.stage_receipt);r['verified_source_bytes']=22;self.holds('RECEIPT_HOLD',record=r)

    def test_snapshot_changed_receipt(self):
        r=copy.deepcopy(self.stage_receipt);r['snapshot_sha256']='f'*64;self.holds('RECEIPT_HOLD',record=r)

    def test_invalid_variant(self):
        o=copy.deepcopy(self.order);o['request']['variant']='Release'
        with self.assertRaises(source_ferry_stage.StageHold):self.review(order=o)

    def test_legacy_engine_never_authorized(self):
        o=copy.deepcopy(self.order);o['request']['road']='legacy-v099';self.holds('AUTHORITY_HOLD',order=o)

    def test_authorized_build_without_owner_policy_refused(self):
        o=copy.deepcopy(self.order);o['request']['build_authorized']=True;self.holds('AUTHORITY_HOLD',order=o)

    def test_authorized_release_without_owner_policy_refused(self):
        o=copy.deepcopy(self.order);o['request']['release_authorized']=True;self.holds('AUTHORITY_HOLD',order=o)

    def test_staged_source_changed(self):
        (self.project/'app/build.gradle').write_text('surprise',encoding='utf8')
        self.holds('SOURCE_HASH_HOLD')

    def test_staged_extra_file_refused(self):
        (self.project/'extra.txt').write_text('extra')
        self.holds('STAGE_HOLD')

    def test_staged_hidden_key_refused(self):
        (self.project/'.prod-signing.keystore').write_bytes(b'fake')
        self.holds('STAGE_HOLD')

    def test_staged_directory_symlink_refused(self):
        (self.project/'symlink').symlink_to(self.out,target_is_directory=True)
        self.holds('STAGE_HOLD')

    def test_staged_extra_apk_refused(self):
        (self.project/'test.apk').write_bytes(b'fake')
        self.holds('STAGE_HOLD')

    def test_staged_missing_source_refused(self):
        (self.project/'settings.gradle').unlink()
        self.holds('STAGE_HOLD')

    def test_changed_ppf_build_recipe_refused(self):
        f=self.project/'.ppf.json'; data=json.loads(f.read_text())
        data['actions']['build']['command']=['bash','-c','echo illicit']
        f.write_text(json.dumps(data))
        self.holds('SOURCE_HASH_HOLD')

    def test_fake_staging_path_refused(self):
        r=copy.deepcopy(self.stage_receipt);r['stage_workspace']=str(self.out)
        self.holds('STAGE_HOLD',record=r)

    def test_staging_path_symlink_refused(self):
        alias=self.root/'aliased';alias.symlink_to(Path(self.stage_receipt['stage_workspace']),target_is_directory=True)
        r=copy.deepcopy(self.stage_receipt);r['stage_workspace']=str(alias)
        self.holds('STAGE_HOLD',record=r)

    def test_stage_world_readable_refused(self):
        src=Path(self.stage_receipt['stage_workspace']);src.chmod(0o755)
        self.holds('STAGE_HOLD')

    def test_source_ferry_source_forgery_refused(self):
        bad=self.root/'source_ferry.py';bad.write_text('print("fake")\n')
        with self.assertRaises(Exception) as ctx:self.review(original=bad)
        self.assertEqual(getattr(ctx.exception,'code',None),'FERRY_SOURCE_UNQUALIFIED')

    def test_wrong_snapshot_refused(self):
        bad=self.root/'tampered.zip';bad.write_bytes(self.snap.read_bytes()[:-9]+b'garbage')
        self.holds('ARCHIVE_HOLD',snapshot=bad)

    def test_missing_snapshot_refused(self):
        self.holds('INPUT_HOLD',snapshot=self.root/'missing.zip')

    def test_fake_hash_or_filelist_receipt(self):
        r=copy.deepcopy(self.stage_receipt);r['verified_files']=999
        self.holds('RECEIPT_HOLD',record=r)

    def test_forged_fingerprint_refused(self):
        r=copy.deepcopy(self.stage_receipt);r['source_fingerprint']='0'*64
        self.holds('RECEIPT_HOLD',record=r)

    def test_build_output_not_created(self):
        self.review()
        self.assertFalse((self.project/'app/build/outputs/apk/debug/app-debug.apk').exists())

    def test_cli_writes_external_exclusive_receipt(self):
        from contextlib import redirect_stdout,redirect_stderr
        import io
        rpath=self.out/'ticket.json';spec=self.out/'order.json';old=self.out/'stage.json'
        spec.write_text(json.dumps(self.order));old.write_text(json.dumps(self.stage_receipt))
        args=['--stage-receipt',str(old),'--spec',str(spec),'--snapshot',str(self.snap),
              '--original-source-ferry',str(ORIGINAL),'--stage-parent',str(self.stage_parent),'--receipt',str(rpath)]
        with redirect_stdout(io.StringIO()),redirect_stderr(io.StringIO()):
            self.assertEqual(ticket.main(args),0)
        self.assertTrue(rpath.is_file())
        self.assertEqual(json.loads(rpath.read_text())['decision'],'HOLD_BUILD_APPROVAL_REQUIRED')
        with redirect_stdout(io.StringIO()),redirect_stderr(io.StringIO()):
            self.assertEqual(ticket.main(args),2)

    def test_no_receipt_within_project(self):
        from contextlib import redirect_stdout,redirect_stderr
        import io
        spec=self.out/'order.json';old=self.out/'stage.json'
        spec.write_text(json.dumps(self.order));old.write_text(json.dumps(self.stage_receipt))
        args=['--stage-receipt',str(old),'--spec',str(spec),'--snapshot',str(self.snap),
              '--original-source-ferry',str(ORIGINAL),'--stage-parent',str(self.stage_parent),
              '--receipt',str(self.project/'new.json')]
        with redirect_stdout(io.StringIO()),redirect_stderr(io.StringIO()):
            self.assertEqual(ticket.main(args),2)
        self.assertFalse((self.project/'new.json').exists())

if __name__=='__main__':unittest.main()
