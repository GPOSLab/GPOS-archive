"""RC5 Donkey negative-heavy tests: passive host inspector, original Ferry and R&R required."""
import hashlib
import json
import os
from pathlib import Path
from unittest import mock
import tempfile
import unittest
from zipfile import ZipFile

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import rc5_host_preflight as rc5
import source_ferry_stage

ORIGINAL=Path(os.environ.get('GPOS_SOURCE_FERRY_ORIGINAL','/no/verified/ferry'))
EVIDENCE=Path(os.environ.get('GPOS_APK_BUILDER_RC3_EVIDENCE_ZIP','/missing/evidence'))


class RC5HostDonkey(unittest.TestCase):
    def setUp(self):
        if not ORIGINAL.is_file() or not EVIDENCE.is_file():
            self.fail('RC5 HOLD: original Source Ferry + pinned real R&R evidence required')
        self.temp = tempfile.TemporaryDirectory(prefix='gpos_rc5_donkey_')
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.stage_parent=self.root/'stages';self.stage_parent.mkdir()
        self.out=self.root/'qa';self.out.mkdir()
        with ZipFile(EVIDENCE) as zipfile:
            self.snap=self.root/'snapshot.zip';self.snap.write_bytes(zipfile.read('evidence/original_ferry_snapshot.zip'))
            self.order=json.loads(zipfile.read('evidence/original_pinned_workorder.json'))
        self.stage_receipt=source_ferry_stage.receive(self.snap,self.order,ORIGINAL,self.stage_parent)
        self.project=Path(self.stage_receipt['project_dir'])

    def review(self,env=None):
        return rc5.review(self.stage_receipt,self.order,self.snap,ORIGINAL,self.stage_parent, {} if env is None else env)

    @staticmethod
    def binary(path):
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(b'NOT-A-BINARY-DO-NOT-EXECUTE')
        path.chmod(0o755)

    def fake_host(self):
        # Metadata can be forged! Even all-present must not issue an execution permit.
        jdk=self.root/'mock-jdk';jdk.mkdir()
        (jdk/'release').write_text('JAVA_VERSION="17.0.12"\n')
        for name in ('java','javac'):self.binary(jdk/'bin'/name)
        gradle=self.root/'mock-gradle';gradle.mkdir()
        self.binary(gradle/'bin/gradle')
        jar=gradle/'lib/gradle-launcher-8.9.jar';jar.parent.mkdir();jar.write_bytes(b'fake launcher')
        sdk=self.root/'mock-sdk';sdk.mkdir()
        p=sdk/'platforms/android-34';p.mkdir(parents=True)
        (p/'source.properties').write_text('AndroidVersion.ApiLevel=34\n')
        (p/'android.jar').write_bytes(b'fake jar')
        build=sdk/'build-tools/34.0.0';build.mkdir(parents=True)
        (build/'source.properties').write_text('Pkg.Revision=34.0.0\n')
        for name in ('aapt2','d8','apksigner'):self.binary(build/name)
        return {'JAVA_HOME':str(jdk),'GRADLE_HOME':str(gradle),'ANDROID_HOME':str(sdk)}

    def test_real_rr_source_ticket_keeps_hold(self):
        report=self.review()
        self.assertEqual(report['decision'],'HOLD_BUILD_APPROVAL_REQUIRED')
        self.assertEqual(report['project_id'],'rr-file-rescuers')
        self.assertFalse(report['build_authorized'])
        self.assertFalse(report['build_executed'])
        self.assertFalse(report['apk_generated'])
        self.assertEqual(report['reviewed_command_NOT_EXECUTED'],['gradle',':app:assembleDebug','--no-daemon'])

    def test_host_missing_fails_closed(self):
        report=self.review()
        self.assertFalse(report['host']['host_metadata_complete_not_executable_proof'])
        self.assertFalse(report['host']['gradle_8_9_distribution_metadata_and_launcher_present'])

    def test_fake_all_present_still_requires_approval(self):
        report=self.review(self.fake_host())
        self.assertTrue(report['host']['host_metadata_complete_not_executable_proof'])
        self.assertFalse(report['host']['toolchain_binary_integrity_proven'])
        self.assertFalse(report['host']['toolchain_runtime_proven'])
        self.assertEqual(report['decision'],'HOLD_BUILD_APPROVAL_REQUIRED')
        self.assertFalse(report['build_authorized'])

    def test_fake_all_present_never_executes_binary(self):
        with mock.patch('subprocess.run',side_effect=AssertionError('MUST NOT RUN')):
            self.review(self.fake_host())

    def test_wrong_jdk_refused(self):
        env=self.fake_host();(Path(env['JAVA_HOME'])/'release').write_text('JAVA_VERSION="11.0.4"\n')
        self.assertFalse(self.review(env)['host']['jdk_17_or_newer_metadata_and_binaries_present'])

    def test_no_gradle_launcher_refused(self):
        env=self.fake_host();(Path(env['GRADLE_HOME'])/'lib/gradle-launcher-8.9.jar').unlink()
        self.assertFalse(self.review(env)['host']['gradle_8_9_distribution_metadata_and_launcher_present'])

    def test_wrong_gradle_distribution_refused(self):
        env=self.fake_host()
        p=Path(env['GRADLE_HOME'])/'lib/gradle-launcher-8.9.jar';p.rename(p.with_name('gradle-launcher-9.0.jar'))
        self.assertFalse(self.review(env)['host']['gradle_8_9_distribution_metadata_and_launcher_present'])

    def test_missing_aapt2_refused(self):
        env=self.fake_host();(Path(env['ANDROID_HOME'])/'build-tools/34.0.0/aapt2').unlink()
        self.assertFalse(self.review(env)['host']['android_build_tools_34_0_0_metadata_and_files_present'])

    def test_wrong_sdk_api_metadata_refused(self):
        env=self.fake_host();(Path(env['ANDROID_HOME'])/'platforms/android-34/source.properties').write_text('AndroidVersion.ApiLevel=35\n')
        self.assertFalse(self.review(env)['host']['android_platform_34_metadata_and_jar_present'])

    def test_wrong_buildtools_version_refused(self):
        env=self.fake_host();(Path(env['ANDROID_HOME'])/'build-tools/34.0.0/source.properties').write_text('Pkg.Revision=33.0.0\n')
        self.assertFalse(self.review(env)['host']['android_build_tools_34_0_0_metadata_and_files_present'])

    def test_contradictory_sdk_roots_refused(self):
        env=self.fake_host();env['ANDROID_SDK_ROOT']=str(self.root/'other-sdk')
        host=self.review(env)['host'];self.assertTrue(host['sdk_root_conflict'])
        self.assertFalse(host['host_metadata_complete_not_executable_proof'])

    def test_symlinked_gradle_launcher_refused(self):
        env=self.fake_host()
        jar=Path(env['GRADLE_HOME'])/'lib/gradle-launcher-8.9.jar'
        jar.unlink();jar.symlink_to(Path(env['ANDROID_HOME'])/'platforms/android-34/android.jar')
        self.assertFalse(self.review(env)['host']['gradle_8_9_distribution_metadata_and_launcher_present'])

    def test_missing_javac_refused(self):
        env=self.fake_host();(Path(env['JAVA_HOME'])/'bin/javac').unlink()
        self.assertFalse(self.review(env)['host']['jdk_17_or_newer_metadata_and_binaries_present'])

    def test_shortcut_cannot_bypass_rc4_source_check(self):
        (self.project/'settings.gradle').write_text('malicious changes\n')
        with self.assertRaisesRegex(Exception, 'Staged source changed'):
            self.review(self.fake_host())

    def test_extra_unpinned_keystore_refused(self):
        (self.project/'production-keystore.jks').write_bytes(b'no key')
        with self.assertRaisesRegex(Exception,'Extra unpinned file'):
            self.review()

    def test_stale_staged_path_refused(self):
        self.stage_receipt['project_dir']=str(self.root/'missing-stage')
        with self.assertRaises(Exception):self.review()

    def test_receipt_fingerprint_deterministic(self):
        env=self.fake_host();a=self.review(env);b=self.review(env)
        self.assertEqual(a['evidence_fingerprint_sha256'],b['evidence_fingerprint_sha256'])

    def test_source_untouched(self):
        before={p:hashlib.sha256((self.project/p).read_bytes()).hexdigest() for p in self.order['source']['pins']}
        self.review(self.fake_host())
        after={p:hashlib.sha256((self.project/p).read_bytes()).hexdigest() for p in before}
        self.assertEqual(before,after)
        self.assertFalse(any(self.project.rglob('*.apk')))

    def test_cli_external_receipt_exclusive(self):
        r=self.out/'host.json';spec=self.out/'order.json';stage=self.out/'stage.json'
        spec.write_text(json.dumps(self.order));stage.write_text(json.dumps(self.stage_receipt))
        a=['--stage-receipt',str(stage),'--spec',str(spec),'--snapshot',str(self.snap),
           '--original-source-ferry',str(ORIGINAL),'--stage-parent',str(self.stage_parent),'--receipt',str(r)]
        from contextlib import redirect_stdout,redirect_stderr
        import io
        with redirect_stdout(io.StringIO()),redirect_stderr(io.StringIO()):
            self.assertEqual(rc5.main(a),0)
            self.assertEqual(rc5.main(a),2)
        self.assertEqual(json.loads(r.read_text())['decision'],'HOLD_BUILD_APPROVAL_REQUIRED')
        self.assertFalse(any(self.project.rglob('host.json')))

    def test_cli_rejects_receipt_inside_stage(self):
        spec=self.out/'order.json';stage=self.out/'stage.json'
        spec.write_text(json.dumps(self.order));stage.write_text(json.dumps(self.stage_receipt))
        a=['--stage-receipt',str(stage),'--spec',str(spec),'--snapshot',str(self.snap),
           '--original-source-ferry',str(ORIGINAL),'--stage-parent',str(self.stage_parent),
           '--receipt',str(self.project/'bad.json')]
        from contextlib import redirect_stderr
        import io
        with redirect_stderr(io.StringIO()):self.assertEqual(rc5.main(a),2)
        self.assertFalse((self.project/'bad.json').exists())

if __name__=='__main__':unittest.main()
