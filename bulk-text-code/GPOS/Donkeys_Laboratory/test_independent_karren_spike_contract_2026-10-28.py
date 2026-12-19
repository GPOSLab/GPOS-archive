#!/usr/bin/env python3
"""Independent bounded policy review of the proposed GPOS Keydrainer/GposKeygen bridge.
No keys, APKs, signing, phone action, or network access. No role impersonation.
Validates prohibited operations fail before prompting or reaching a signer.
"""
import hashlib, importlib.util, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch

BASE=Path(__file__).resolve().parent
SOURCE=BASE/'gpos_keydrainer_termux.py'
CANDIDATE=BASE/'gpos_keydrainer_termux_GPOSKEY1_FIX01.py'
PORT=BASE/'GposKeygenEncryptedSignerPort.java'
PIN_ORIGINAL='cfbc61f9dc6c8eb8ea5e2cac1b458ae6e544db7cf50fe7c4e41597ed22567770'

spec=importlib.util.spec_from_file_location('gpos_keydrainer_bridge_under_review',CANDIDATE)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class IndependentContract(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(prefix='gpos_karren_readonly_')
        self.root=Path(self.temp.name)
        self.previous=module.ROOT
        module.ROOT=self.root
        module.init_root()
    def tearDown(self):
        module.ROOT=self.previous
        self.temp.cleanup()
    def hold(self,fn,part):
        with self.assertRaises(module.Hold) as ctx:fn()
        self.assertIn(part,str(ctx.exception))

    def test_01_archive_original_unchanged(self):
        self.assertEqual(hashlib.sha256(SOURCE.read_bytes()).hexdigest(), PIN_ORIGINAL)
    def test_02_bridge_source_pin(self):
        self.assertEqual(module._GPOSKEY1_PORT_SHA256,hashlib.sha256(PORT.read_bytes()).hexdigest())
    def test_03_no_original_or_lab_package_enroll(self):
        for pkg in ('com.gpos.keymakerlab','com.gpos.keymakerlab.sharedtrial',
                    'com.gpos.keymakerlab.permtrial','com.gpos.keymakerlab.trial'):
            self.hold(lambda:module._gposkey1_new_package(pkg),'PROTECTED_ORIGINAL')
    def test_04_no_nonkeygen_first_enrollment(self):
        self.hold(lambda:module._gposkey1_new_package('com.gpos.materialfactory.stable'),
                  'FIRST_PERMANENT_SIGNER_IS_FOR_KEYGEN_ONLY')
    def test_05_no_sign_without_owner_custody(self):
        self.hold(lambda:module.sign_gposkey1('com.gpos.keymakerlab.stable',
                     'missing.apk','new.apk','missing.gposkey'),'OWNER_CUSTODY')
    def test_06_no_auto_create_keygen_signer(self):
        env=os.environ.copy();env['GPOS_KEYDRAINER_HOME']=str(self.root/'second')
        p=subprocess.run([sys.executable,str(CANDIDATE),'create',
                          'com.gpos.keymakerlab.stable'],env=env,
                         input='',capture_output=True,text=True,timeout=6)
        self.assertEqual(p.returncode,41)
        self.assertIn('FIRST_KEYGEN_SIGNER_MUST_BE_CREATED_IN_KEYGEN',p.stderr)
    def test_07_no_weak_public_pin(self):
        self.hold(lambda:module._gposkey1_owner_pin('x'*64),'PIN_INVALID')
    def test_08_no_unpinned_alias(self):
        self.hold(lambda:module._gposkey1_public_alias('some-generic-alias'),'ALIAS_INVALID')
    def test_09_denies_collision_existing_owner_signer(self):
        pkg='com.gpos.keymakerlab.stable'
        module.appdir(pkg).mkdir()
        self.hold(lambda:module.enroll_gposkey1(pkg,'gpos-keygen','0'*64,
                        'bad','bad'),'SIGNER_ALREADY_REGISTERED')
    def test_10_pinned_original_dependencies(self):
        for name,digest in module._GPOSKEY1_PINS.items():
            self.assertEqual(hashlib.sha256((BASE/name).read_bytes()).hexdigest(),digest)
    def test_11_commands_gated_not_auto_run(self):
        s=CANDIDATE.read_text()
        self.assertIn('Type SIGN-ONE',s)
        self.assertIn('Type YES-I-ATTEST',s)
        self.assertIn('ALREADY_SIGNED_APK_REFUSED',s)
        self.assertIn('ANDROID9_V2_SIGNATURE_OR_PIN_REFUSED',s)
        self.assertNotIn('adb install',s)
        self.assertNotIn('github.com',s)
    def test_12_no_private_material_in_reports(self):
        s=CANDIDATE.read_text()
        self.assertIn('signed_tmp',s)
        self.assertIn('SIGNED_OUTPUT_COPY_HASH_MISMATCH',s)
        self.assertIn('output.unlink(missing_ok=True)',s)
        self.assertIn('transient-password-protected.p12',s)
        self.assertIn('TemporaryDirectory',s)

if __name__=='__main__':
    unittest.main(verbosity=2)
