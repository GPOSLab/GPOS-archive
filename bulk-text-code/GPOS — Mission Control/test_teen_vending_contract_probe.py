import unittest
from teen_vending_contract_probe import route_selection

class TestSafeVendingSelection(unittest.TestCase):
    def test_machine_connection_proof_is_builtin_not_cartridge(self):
        r=route_selection({'slot':'machine_self_check'})
        self.assertEqual(r['type'],'built_in_read_only')
        self.assertIsNone(r['existing_profile'])
        self.assertEqual(r['verdict'],'READ_ONLY_CONNECTED_NATIVE_HOLD')
    def test_lab02_uses_exact_historical_profile_id(self):
        r=route_selection({'slot':'lab02'})
        self.assertEqual(r['existing_profile'],'lil-plugin-creator-lab02-unittest')
        self.assertEqual(r['verdict'],'HOLD_NATIVE_DISPATCH')
    def test_shark_3_candidate_not_auto_promoted(self):
        r=route_selection({'slot':'shark3'})
        self.assertIsNone(r['existing_profile'])
        self.assertEqual(r['verdict'],'HOLD_CANDIDATE_NOT_CONNECTED')
    def test_grandma_not_invented(self):
        self.assertEqual(route_selection({'slot':'grandma'})['verdict'],'HOLD_NO_REGISTERED_CARTRIDGE')
    def test_s24_s25_s26_not_invented(self):
        self.assertEqual(route_selection({'slot':'s24_s25_s26'})['verdict'],'HOLD_NO_REGISTERED_CARTRIDGE')
    def test_iphone14_not_invented(self):
        self.assertEqual(route_selection({'slot':'iphone14'})['verdict'],'HOLD_NO_REGISTERED_CARTRIDGE')
    def test_unknown_slot_rejected(self):
        self.assertEqual(route_selection({'slot':'make-new-test'})['verdict'],'REJECT')
    def test_arbitrary_command_rejected(self):
        self.assertEqual(route_selection({'slot':'lab02','command':'rm -rf /'})['reason'],'STRICT_SLOT_ONLY_NO_COMMANDS')
    def test_url_and_shell_rejected(self):
        self.assertEqual(route_selection({'slot':'lab02','url':'http://example.com'})['verdict'],'REJECT')
    def test_nothing_dispatches_or_modifies_device(self):
        for slot in ['machine_self_check','lab02','shark3','grandma','s24_s25_s26','iphone14']:
            r=route_selection({'slot':slot})
            self.assertFalse(r['native_test_started'])
            self.assertFalse(r['device_touched'])
            self.assertFalse(r['cartridge_created'])

if __name__=='__main__': unittest.main(verbosity=2)
