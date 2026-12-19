"""Disposable child source-contract + negative tests, not Android device runtime QA."""
import hashlib
import tempfile
import unittest
from pathlib import Path
from lab06_shared_form_patch import (
    SECURITY_OLD, RADIO_OLD, PERMANENT_OLD, SharedFormHold,
    transform_main_activity, apply_shared_form,
)

SOURCE_PIN = Path('/mnt/data/GPOS_KeyMaker_LAB05_Compact_Temp_S8_Baker_2026-10-26.py')


def fixture():
    # The exact UI anchor strings from the preserved v3+LAB04+LAB05 source
    # contract, with non-UI callsites represented as immutable sentinels.
    return '''// Android v0.5 COMPACT LAB + LAB04 disposable test only
private static final boolean PERMANENT_UI_ENABLED =
    BuildConfig.DEBUG && "lab04".equals(BuildConfig.FLAVOR);
''' + SECURITY_OLD + '\n' + RADIO_OLD + '\n' + PERMANENT_OLD + '''
// PROTECTED CRYPTO + UPDATE + RECOVERY METHODS
KeyCreator.makeTemporaryKey(name, pass);
KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass);
KeyCreator.recoverPermanentBackup(envelope, backupPass, keyPass,
lab04Updater.chooseApk();
makeCollapsible(permanentRecovery, true);
'''


class Lab06DisposableTests(unittest.TestCase):
    def setUp(self):
        self.original_hash = hashlib.sha256(SOURCE_PIN.read_bytes()).hexdigest()
        self.before = fixture()
        self.after = transform_main_activity(self.before)

    def test_01_exact_prior_builder_preserved(self):
        self.assertEqual(self.original_hash, '558ec2fe6510d7686e02192ecece74ac48dacabc0db66221a307fa00d32876b6')

    def test_02_one_temporary_button_with_dynamic_permanent_title(self):
        self.assertEqual(self.after.count('createButton = button("CREATE TEMPORARY KEY"'), 1)
        self.assertIn('createButton.setText("CREATE PERMANENT KEY")',self.after)
        self.assertIn('createButton.setText("CREATE TEMPORARY KEY")',self.after)

    def test_03_actual_mode_dispatch_uses_existing_crypto(self):
        self.assertIn('if (permanentMode[0]) {',self.after)
        self.assertIn('beginPermanentCreation();',self.after)
        self.assertIn('startCreation();',self.after)
        self.assertIn('KeyCreator.makeTemporaryKey(name, pass)',self.after)
        self.assertIn('KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)',self.after)

    def test_04_one_pair_of_key_password_fields(self):
        self.assertIn('permanentKeyField = passwordField;',self.after)
        self.assertIn('permanentKeyConfirmField = confirmField;',self.after)
        self.assertEqual(self.after.count('permanentKeyField = field('),0)

    def test_05_backup_fields_only_when_permanent_mode_selected(self):
        self.assertIn('permanentBackupFields.setVisibility(View.VISIBLE)',self.after)
        self.assertIn('permanentBackupFields.setVisibility(View.GONE)',self.after)
        self.assertIn('permanentArchiveField = field(permanentBackupFields',self.after)

    def test_06_no_duplicate_permanent_creation_panel(self):
        self.assertNotIn('LinearLayout permanentWorkflow = section(',self.after)
        self.assertNotIn('permanentCreateButton = button(',self.after)
        self.assertIn('permanentCreateButton = createButton;',self.after)

    def test_07_keep_pinned_recovery_separate_and_collapsed(self):
        self.assertIn('makeCollapsible(permanentRecovery, true);',self.after)
        self.assertIn('KeyCreator.recoverPermanentBackup(',self.after)

    def test_08_keeps_lab04_updater_unchanged(self):
        self.assertIn('lab04Updater.chooseApk();',self.after)

    def test_09_no_credential_transfer_between_modes(self):
        self.assertGreaterEqual(self.after.count('passwordField.getText().clear();'),2)
        self.assertGreaterEqual(self.after.count('confirmField.getText().clear();'),2)
        self.assertIn('if (!createButton.isEnabled()) {',self.after)

    def test_10_refuses_duplicate_run(self):
        with self.assertRaises(SharedFormHold):transform_main_activity(self.after)

    def test_11_refuses_duplicate_anchor(self):
        with self.assertRaises(SharedFormHold):transform_main_activity(self.before+RADIO_OLD)

    def test_12_refuses_unexpected_existing_code(self):
        with self.assertRaises(SharedFormHold):transform_main_activity(self.before.replace('createButton.setEnabled(false);','createButton.setEnabled(true);'))

    def test_13_refuses_missing_protected_crypto_method(self):
        with self.assertRaises(SharedFormHold):transform_main_activity(self.before.replace('KeyCreator.makePermanentEncryptedBackup(name, keyPass, backupPass)', 'KEY_CREATOR_REMOVED'))

    def test_14_disposable_only_output(self):
        original=SOURCE_PIN.read_bytes()
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            activity=root/'main/com/gpos/keymakerlab/MainActivity.java'
            activity.parent.mkdir(parents=True)
            activity.write_text(self.before)
            result=apply_shared_form(root)
            self.assertNotEqual(result['before_sha256'],result['after_sha256'])
            self.assertEqual(activity.read_text(),self.after)
        self.assertEqual(SOURCE_PIN.read_bytes(),original)

if __name__ == '__main__':unittest.main(verbosity=2)
