import json, tempfile, unittest, hashlib, importlib.util
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('rc9_handoff_preview',ROOT/'qa/rc9_manual_handoff_preview.py')
rc9=importlib.util.module_from_spec(spec);spec.loader.exec_module(rc9)
rc8=ROOT/'qa/rc8_historical_workflow_handoff_audit.py'
workflow=ROOT/'tests/fixtures/rc8_legacy_ppf_rr_apk.yml'
ticket_code=ROOT/'manual_build_ticket.py'
ticket=ROOT/'qa/RC4_MANUAL_APPROVAL_REQUIRED.json'
station=ROOT/'gradle_station.py'

def inputs():return [p.read_bytes() for p in (rc8,workflow,ticket_code,ticket,station)]

class RC9HandoffTests(unittest.TestCase):
    def test_01_genuine_originals_holds_without_build(self):
        r=rc9.inspect(*inputs())
        self.assertEqual(r['status'],'HOLD_CI_HANDOFF_REVIEW_ONLY')
        self.assertIs(r['build_permitted'],False)
        self.assertIs(r['legacy_ci_direct_reuse_permitted'],False)
        self.assertEqual(r['specimen_files_verified_at_RC4'],6)
    def test_02_source_pin_and_origin(self):
        r=rc9.inspect(*inputs())
        self.assertEqual(r['source_ferry_snapshot_sha256'],'d4a02616daec1365ed86bfe347e21f7a3d13a7158ecda3053c0a1dff630899ec')
        self.assertEqual(r['historical_compiled_RR_commit_NOT_current_build_authority'],'caeea99373c84126ec1c2127c7008dd124566c14')
    def test_03_negative_changed_workflow_same_bytes(self):
        v=inputs();w=v[1];v[1]=w.replace(b'gradle-version: "8.9"',b'gradle-version: "8.8"')
        self.assertEqual(len(w),len(v[1]))
        with self.assertRaises(rc9.PreviewHold):rc9.inspect(*v)
    def test_04_negative_forged_owner(self):
        v=inputs();x=json.loads(v[3]);x['owner_build_authorized']=True;v[3]=(json.dumps(x)+'\n').encode()
        with self.assertRaises(rc9.PreviewHold):rc9.inspect(*v)
    def test_05_negative_changed_source_pin(self):
        v=inputs();x=json.loads(v[3]);x['source_fingerprint']='0'*64;v[3]=(json.dumps(x)+'\n').encode()
        with self.assertRaises(rc9.PreviewHold):rc9.inspect(*v)
    def test_06_negative_stale_rc8_auditor(self):
        v=inputs();v[0]+=b'\n# malicious modified audited code\n'
        with self.assertRaisesRegex(rc9.PreviewHold,'RC8_QA_ENGINE_CHANGED'):rc9.inspect(*v)
    def test_07_negative_changed_gradle_station(self):
        v=inputs();v[4]+=b'\n# no match\n'
        with self.assertRaises(rc9.PreviewHold):rc9.inspect(*v)
    def test_08_negative_changed_ticket_code(self):
        v=inputs();v[2]+=b'\n# changed\n'
        with self.assertRaises(rc9.PreviewHold):rc9.inspect(*v)
    def test_09_negative_fake_ticket_schema(self):
        v=inputs();x=json.loads(v[3]);x['schema']='gpos.fake.ticket';v[3]=(json.dumps(x)+'\n').encode()
        with self.assertRaises(rc9.PreviewHold):rc9.inspect(*v)
    def test_10_negative_changed_ppf_command(self):
        v=inputs();x=json.loads(v[3]);x['reviewed_command_NOT_EXECUTED']=['gradle',':app:assembleRelease'];v[3]=(json.dumps(x)+'\n').encode()
        with self.assertRaises(rc9.PreviewHold):rc9.inspect(*v)
    def test_11_negative_forged_release(self):
        v=inputs();x=json.loads(v[3]);x['release_authorized']=True;v[3]=(json.dumps(x)+'\n').encode()
        with self.assertRaises(rc9.PreviewHold):rc9.inspect(*v)
    def test_12_negative_missing_file_cli(self):
        with tempfile.TemporaryDirectory() as d:
            d=Path(d)
            args=['--rc8-code',str(d/'missing.py'),'--historic-workflow',str(workflow),'--ticket-code',str(ticket_code),'--ticket-json',str(ticket),'--gradle-station',str(station),'--output',str(d/'receipt.json')]
            self.assertEqual(rc9.main(args),2)
            self.assertFalse((d/'receipt.json').exists())
    def test_13_cli_evidence_is_held(self):
        with tempfile.TemporaryDirectory() as d:
            d=Path(d)
            args=['--rc8-code',str(rc8),'--historic-workflow',str(workflow),'--ticket-code',str(ticket_code),'--ticket-json',str(ticket),'--gradle-station',str(station),'--output',str(d/'receipt.json')]
            self.assertEqual(rc9.main(args),0)
            r=json.loads((d/'receipt.json').read_text())
            self.assertEqual(r['status'],'HOLD_CI_HANDOFF_REVIEW_ONLY')
            self.assertEqual(r['safety']['ci_dispatched'],False)
            self.assertIs(r['build_permitted'],False)
    def test_14_no_overwrite_existing_cli(self):
        with tempfile.TemporaryDirectory() as d:
            d=Path(d);(d/'existing.json').write_text('protected')
            args=['--rc8-code',str(rc8),'--historic-workflow',str(workflow),'--ticket-code',str(ticket_code),'--ticket-json',str(ticket),'--gradle-station',str(station),'--output',str(d/'existing.json')]
            with self.assertRaises(SystemExit):rc9.main(args)
            self.assertEqual((d/'existing.json').read_text(),'protected')
    def test_15_no_executing_job_written(self):
        r=rc9.inspect(*inputs())
        self.assertTrue(r['safety']['no_new_approval_authority'])
        self.assertFalse(r['safety']['ci_workflow_created_or_activated'])
        self.assertFalse(r['safety']['gradle_executed'])
        self.assertNotIn('workflow_yaml',r)
    def test_16_snapshot_not_location_authority(self):
        r=rc9.inspect(*inputs())
        self.assertEqual(r['historical_compiled_RR_commit_NOT_current_build_authority'], 'caeea99373c84126ec1c2127c7008dd124566c14')
        self.assertTrue(any('fresh' in x for x in r['needed_before_later_build_approval']))
    def test_17_missing_actual_approval_remains_missing(self):
        r=rc9.inspect(*inputs())
        self.assertTrue(any('explicit Owner approval' in x for x in r['needed_before_later_build_approval']))
        self.assertFalse(r['release_permitted'])

if __name__=='__main__':unittest.main(verbosity=2)
