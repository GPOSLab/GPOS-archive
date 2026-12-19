"""Donkey Lab negative controls on original pinned Universal APK Builder evidence."""
import importlib.util
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location('rc8_check',ROOT/'qa/rc8_historical_workflow_handoff_audit.py')
mod=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(mod)
FILES=[ROOT/'tests/fixtures/rc8_legacy_ppf_rr_apk.yml', ROOT/'manual_build_ticket.py', ROOT/'qa/RC4_MANUAL_APPROVAL_REQUIRED.json', ROOT/'gradle_station.py']
EXPECTED='HOLD_UNGUARDED_HISTORICAL_WORKFLOW_NOT_REUSABLE_DIRECTLY'

class Contract(unittest.TestCase):
    def setUp(self):
        self.src=[p.read_bytes() for p in FILES]
        self.original=[x[:] for x in self.src]
    def decision(self, files=None):
        return mod.inspect(*(files if files is not None else self.src))
    def test_exact_historical_blobs(self):
        self.assertTrue(all(self.decision()['input_pins_exact'].values()))
    def test_real_history_is_hazard_and_hold(self):
        r=self.decision();self.assertEqual(r['status'],EXPECTED)
        self.assertFalse(r['new_build_permitted'])
        self.assertTrue(all(r['checks'].values()))
    def test_auto_push_is_real_not_inferred_from_any_word(self):
        self.assertIn(b'\n  push:\n',self.src[0])
    def test_dispatch_is_real_not_approval(self):
        self.assertIn(b'\n  workflow_dispatch:',self.src[0])
        self.assertTrue(self.decision()['checks']['historic_owner_condition_absent'])
    def test_source_pin_not_in_legacy_workflow(self):
        self.assertTrue(self.decision()['checks']['historic_sha256_source_pin_absent'])
    def test_original_rc4_ticket_really_denies_build(self):
        self.assertTrue(self.decision()['checks']['ticket_denies_execution'])
    def test_copy_of_legacy_workflow_with_no_auto_push_is_not_misidentified(self):
        fake=list(self.src);fake[0]=fake[0].replace(b'\n  push:\n',b'\n  mush:\n')
        self.assertEqual(self.decision(fake)['status'],'HOLD_CHANGED_OR_MISSING_SOURCE_EVIDENCE')
    def test_tampered_workflow_same_length_is_rejected(self):
        fake=list(self.src);fake[0]=fake[0].replace(b'ppf-lab-v0.1',b'ppf-lab-v0.2')
        self.assertEqual(len(fake[0]),len(self.src[0]));self.assertFalse(self.decision(fake)['input_pins_exact']['historic_workflow'])
    def test_tampered_owner_receipt_denied(self):
        fake=list(self.src);fake[2]=fake[2].replace(b'"owner_build_authorized": false',b'"owner_build_authorized": true ')
        self.assertEqual(self.decision(fake)['status'],'HOLD_CHANGED_OR_MISSING_SOURCE_EVIDENCE')
    def test_tampered_snapshot_denied(self):
        fake=list(self.src);fake[2]=fake[2].replace(b'd4a02616',b'c4a02616')
        self.assertEqual(self.decision(fake)['status'],'HOLD_CHANGED_OR_MISSING_SOURCE_EVIDENCE')
    def test_tampered_ticket_implementation_denied(self):
        fake=list(self.src);fake[1]=fake[1].replace(b'SOURCE_HASH_HOLD',b'SOURCE_HASH_GO__')
        self.assertEqual(self.decision(fake)['status'],'HOLD_CHANGED_OR_MISSING_SOURCE_EVIDENCE')
    def test_tampered_gradle_station_denied(self):
        fake=list(self.src);fake[3]=fake[3].replace(b'not a compiler',b'now a compiler')
        self.assertEqual(self.decision(fake)['status'],'HOLD_CHANGED_OR_MISSING_SOURCE_EVIDENCE')
    def test_absent_source_denied(self):
        fake=list(self.src);fake[0]=b''
        self.assertEqual(self.decision(fake)['status'],'HOLD_CHANGED_OR_MISSING_SOURCE_EVIDENCE')
    def test_original_sources_not_written(self):
        self.decision();self.assertEqual([p.read_bytes() for p in FILES],self.original)

if __name__=='__main__':unittest.main(verbosity=2)
