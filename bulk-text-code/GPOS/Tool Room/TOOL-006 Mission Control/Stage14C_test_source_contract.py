from pathlib import Path
import unittest,xml.etree.ElementTree as ET,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
J=ROOT/'android/com/gpos/wake'
class Stage14CSourceGate(unittest.TestCase):
    def test_manifest_permission_exact(self):
        e=ET.parse(ROOT/'android/AndroidManifest.fragment.xml').getroot();ns='{http://schemas.android.com/apk/res/android}'
        perms=[a.attrib[ns+'name'] for a in e.findall('uses-permission')]
        self.assertEqual(set(perms),{'android.permission.INTERNET','com.termux.permission.RUN_COMMAND'})
    def test_service_not_exported(self):
        e=ET.parse(ROOT/'android/AndroidManifest.fragment.xml').getroot();ns='{http://schemas.android.com/apk/res/android}'
        sv=e.find('application').find('service');self.assertEqual(sv.attrib[ns+'exported'],'false')
        self.assertEqual(e.find('application').attrib[ns+'allowBackup'],'false')
    def test_no_cleartext(self):
        e=ET.parse(ROOT/'android/AndroidManifest.fragment.xml').getroot();ns='{http://schemas.android.com/apk/res/android}'
        self.assertEqual(e.find('application').attrib[ns+'usesCleartextTraffic'],'false')
    def test_disabled_default(self):self.assertIn('OWNER_WAKE_ENABLED = false', (J/'WakePins.java').read_text())
    def test_no_production_public_key(self):self.assertIn('AUTHORITY_PUBLIC_KEY_DER_BASE64 = ""', (J/'WakePins.java').read_text())
    def test_no_termux_cert_pin(self):self.assertIn('TERMUX_SIGNER_SHA256_HEX = ""', (J/'WakePins.java').read_text())
    def test_no_secrets(self):
        b=''.join(f.read_text() for f in J.glob('*.java'))
        for secret in ('service_role','SUPABASE_SERVICE_ROLE_KEY','google-services.json','private_key.pem','BEGIN RSA PRIVATE KEY'):self.assertNotIn(secret,b)
    def test_fcm_only_hint(self):
        b=(J/'WakeFcmService.java').read_text();self.assertIn('WakeGate.hint(msg.getData())',b)
        self.assertIn('ExistingWorkPolicy.KEEP',b)
        self.assertNotIn('startService',b)
    def test_fcm_no_token_upload(self):
        b=(J/'WakeFcmService.java').read_text();self.assertIn('onNewToken',b);self.assertNotIn('sendRegistration',b)
    def test_fixed_termux_component(self):
        b=(J/'TermuxLaunchBridge.java').read_text();self.assertIn('"com.termux.app.RunCommandService"',b)
        self.assertIn('"com.termux.RUN_COMMAND"',b)
    def test_fixed_termux_argument(self):
        b=(J/'TermuxLaunchBridge.java').read_text();self.assertIn('new String[]{FIXED_SCRIPT}',b)
        self.assertNotIn('grant.action',b);self.assertNotIn('getInputData()',b)
    def test_termux_permission_checked(self):self.assertIn('checkSelfPermission("com.termux.permission.RUN_COMMAND")', (J/'TermuxLaunchBridge.java').read_text())
    def test_termux_signature_pinned(self):self.assertIn('HOLD_TERMUX_CERT_MISMATCH', (J/'TermuxLaunchBridge.java').read_text())
    def test_claim_requires_android_keystore(self):self.assertIn('AndroidKeyStore', (J/'WakeClaimClient.java').read_text())
    def test_claim_no_follow_redirects(self):self.assertIn('setInstanceFollowRedirects(false)', (J/'WakeClaimClient.java').read_text())
    def test_claim_no_server_route_yet(self):self.assertIn('NOT deployed on Core v16', (J/'WakePins.java').read_text())
    def test_persist_before_command(self):
        b=(J/'WakeClaimWorker.java').read_text();self.assertLess(b.index('reserveOnce(grant.ticketId)'),b.index('requestFixedStart'))
    def test_no_auto_retry(self):self.assertNotIn('Result.retry()', (J/'WakeClaimWorker.java').read_text())
    def test_no_unknown_actions(self):
        b=(ROOT/'java/com/gpos/wake/WakeGate.java').read_text();self.assertIn('WAKE_SUPERVISED_S9',b);self.assertNotIn('PPF_SHELL',b)
    def test_sql_source_only(self):self.assertTrue((ROOT/'wake_ticket_core_SCHEMA_CANDIDATE_ONLY.sql').read_text().startswith('-- GPOS Stage14C SOURCE-ONLY. DO NOT APPLY.'))
    def test_sql_replay_atomic(self):
        b=(ROOT/'wake_ticket_core_SCHEMA_CANDIDATE_ONLY.sql').read_text()
        for s in ('consumed_at IS NULL','UPDATE gpos_internal.s9_wake_tickets','RETURNING t.ticket_id','state IN (\'queued\',\'claimed\')'):
            self.assertIn(s,b)
    def test_sql_no_anon_access(self):self.assertIn('REVOKE ALL ON ALL TABLES IN SCHEMA gpos_internal FROM PUBLIC, anon, authenticated', (ROOT/'wake_ticket_core_SCHEMA_CANDIDATE_ONLY.sql').read_text())
if __name__=='__main__':unittest.main(verbosity=1)
