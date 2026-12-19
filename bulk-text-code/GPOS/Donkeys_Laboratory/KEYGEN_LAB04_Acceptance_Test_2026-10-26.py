import ast,unittest,hashlib
from pathlib import Path
ROOT=Path(__file__).parent
source=ROOT/'original_packet/build_keygen_lab04.py'
modified=ROOT/'candidate/build_keygen_lab04.py'
T=ast.parse(modified.read_text())
scope={}
exec(compile(ast.Module(body=[n for n in T.body if isinstance(n,ast.FunctionDef) and n.name in ('manifest_has_sdk','signature_valid_for_api28')],type_ignores=[]),str(modified),'exec'),{'re':__import__('re')},scope)
check_sdk=scope['manifest_has_sdk'];check_sig=scope['signature_valid_for_api28']

def xml(min_sdk=28,target=35):
    return ('N: android=http://schemas.android.com/apk/res/android\n'
     +f' A: android:minSdkVersion(0x0101020c)=(type 0x10)0x{min_sdk:x}\n'
     +f' A: android:targetSdkVersion(0x01010270)=(type 0x10)0x{target:x}\n')

def sign(v2='false',v3='true',signers='1'):
    out=f'''Verifies
Verified using v1 scheme (JAR signing): false
Verified using v2 scheme (APK Signature Scheme v2): {v2}
Verified using v3 scheme (APK Signature Scheme v3): {v3}
'''
    if signers in ('1','2'):
        out+='Signer #1 certificate SHA-256 digest: 112233\n'
    if signers=='2':out+='Signer #2 certificate SHA-256 digest: 445566\n'
    return out

class QA(unittest.TestCase):
 def test_expected_manifest(self):
    self.assertTrue(check_sdk(xml(),'minSdkVersion',28));self.assertTrue(check_sdk(xml(),'targetSdkVersion',35))
 def test_bad_sdk(self):self.assertFalse(check_sdk(xml(min_sdk=29),'minSdkVersion',28))
 def test_bad_target(self):self.assertFalse(check_sdk(xml(target=34),'targetSdkVersion',35))
 def test_missing_sdk(self):self.assertFalse(check_sdk('A: android:targetSdkVersion=(type 0x10)0x23','minSdkVersion',28))
 def test_duplicate_sdk(self):self.assertFalse(check_sdk(xml()+xml(),'minSdkVersion',28))
 def test_malformed_sdk(self):self.assertFalse(check_sdk('A: android:minSdkVersion(0x0101020c)=(type 0x03)0x1c','minSdkVersion',28))
 def test_decimal_xml_attribute(self):self.assertTrue(check_sdk('A: android:minSdkVersion=28','minSdkVersion',28))
 def test_unknown_attribute_refused(self):self.assertFalse(check_sdk(xml(),'fake',28))
 def test_valid_android9_v3_only(self):self.assertTrue(check_sig(sign()))
 def test_valid_android9_v2_only(self):self.assertTrue(check_sig(sign(v2='true',v3='false')))
 def test_valid_dual(self):self.assertTrue(check_sig(sign(v2='true',v3='true')))
 def test_v1_only_hold(self):self.assertFalse(check_sig(sign(v2='false',v3='false')))
 def test_missing_signer_hold(self):self.assertFalse(check_sig(sign(signers='none')))
 def test_multiple_signers_hold(self):self.assertFalse(check_sig(sign(signers='2')))
 def test_signature_unspecified_hold(self):self.assertFalse(check_sig('Signer #1 certificate SHA-256 digest: abc'))
 def test_false_signature_hold(self):self.assertFalse(check_sig(sign(v2='false',v3='false')))
 def test_source_still_equal_archive_hash(self):self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(),'5134029416d3de810d14882d48291633773e17a11c9c3c379ba8ae9539c01ab8')
 def test_surgical_replacement(self):
    a=source.read_text();b=modified.read_text();
    self.assertEqual(a.count("sdkVersion:'28'"),1);self.assertNotIn("sdkVersion:'28'",b)
    self.assertIn("'--min-sdk-version','28'",b);self.assertIn("'--max-sdk-version','28'",b)
    self.assertIn("SDK_API=35",b);self.assertIn("SUPPORTED_MIN_API=28",b);self.assertIn("productionKeyUseAuthorized':False",b)
    self.assertIn("'-f','4'",b)  # historical zipalign left untouched; no cover-up
if __name__=='__main__':unittest.main(verbosity=2)
