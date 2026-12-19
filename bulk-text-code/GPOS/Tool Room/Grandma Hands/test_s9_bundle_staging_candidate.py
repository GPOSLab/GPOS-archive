"""Disposable zip/file/guard tests, simulating S9 private-home staging.
Source-only; does not install on S9 or change actual GPOS/Termux data.
"""
import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest
import zipfile

P=Path(__file__).resolve().parent
B=P/'GPOS_S9_Hands_v03_CORE_SHELF_PAYLOAD_CANDIDATE.zip'
PIN='62f80820db0f96522d48ce05467c07a9051332d512b21c8a94814380dfd11caf'
FILES={
'hands_panel_v0_3.py':'41501f85a4343151ab8109f198a583899a71bf13cea20620c6608d1fb71ddcd2',
'gpos_files_v1_1.py':'f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e',
'voice_controls_v0_2.js':'af0ac21b2dbbd019b1a91b1d085025cf1c9a8253318a88189dd8fcf64c65c931'}
class Hold(Exception):pass
def sha(b):return hashlib.sha256(b).hexdigest()
def validate(blob):
 if sha(blob)!=PIN:raise Hold('HOLD_BUNDLE_HASH')
 import io
 with zipfile.ZipFile(io.BytesIO(blob),'r') as z:
  if z.testzip() is not None:raise Hold('HOLD_ZIP_CRC')
  if set(z.namelist())!=set(FILES)|{'manifest.json'}:raise Hold('HOLD_ENTRIES')
  m=json.loads(z.read('manifest.json'))
  if m['schema']!='gpos/grandma-hands-v03/source-bundle/1':raise Hold('HOLD_SCHEMA')
  for f,pin in FILES.items():
   info=z.getinfo(f)
   if info.is_dir() or (info.external_attr>>16)&0o170000!=0o100000:raise Hold('HOLD_FILE_TYPE')
   data=z.read(f)
   if sha(data)!=pin or data!=(P/f).read_bytes():raise Hold('HOLD_SOURCE_HASH')
   if m['files'][f]!={'sha256':pin,'size':len(data)}:raise Hold('HOLD_MANIFEST')
  return {f:z.read(f) for f in FILES}
def stage_into_disposable_home(blob,home):
 files=validate(blob)
 home=Path(home)
 private=home/'GPOS'
 if private.is_symlink():raise Hold('HOLD_PARENT_LINK')
 private.mkdir(mode=0o700,exist_ok=True)
 parent=private/'LocalTools'
 if parent.is_symlink():raise Hold('HOLD_TOOLS_LINK')
 parent.mkdir(mode=0o700,exist_ok=True)
 dest=parent/'Hands_v0_3'
 if dest.exists() or dest.is_symlink():raise Hold('HOLD_DEST_EXISTS')
 dest.mkdir(mode=0o700)
 for name,data in files.items():
  flags=os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0)
  fd=os.open(dest/name,flags,0o600)
  with os.fdopen(fd,'wb') as f:f.write(data)
  if sha((dest/name).read_bytes())!=FILES[name]:raise Hold('HOLD_POSTWRITE_HASH')
 return dest
class BundleStageTest(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.blob=B.read_bytes()
 def test_01_bundle_pin(self):self.assertEqual(sha(self.blob),PIN)
 def test_02_only_exact_four_files(self):self.assertEqual(len(validate(self.blob)),3)
 def test_03_no_secrets_or_key_material(self):
  with zipfile.ZipFile(B) as z:self.assertFalse(any(('private' in n or 'keystore' in n or n.endswith('.key')) for n in z.namelist()))
 def test_04_integrity_manifest(self):
  with zipfile.ZipFile(B) as z:
   m=json.loads(z.read('manifest.json'))
  self.assertEqual(m['device_id'],'core-d881358430718cbea4afcb19')
 def test_05_source_hashes_are_original(self):
  files=validate(self.blob)
  self.assertTrue(all(sha(files[n])==v for n,v in FILES.items()))
 def test_06_no_unsafe_paths(self):
  with zipfile.ZipFile(B) as z:self.assertTrue(all(n==Path(n).name for n in z.namelist()))
 def test_07_disposable_first_stage_works(self):
  with tempfile.TemporaryDirectory() as h:
   dest=stage_into_disposable_home(self.blob,h)
   self.assertTrue((dest/'hands_panel_v0_3.py').is_file())
   self.assertFalse((dest/'.local_session').exists())
 def test_08_repeat_refused_no_overwrite(self):
  with tempfile.TemporaryDirectory() as h:
   dest=stage_into_disposable_home(self.blob,h)
   before=(dest/'hands_panel_v0_3.py').read_bytes()
   with self.assertRaisesRegex(Hold,'HOLD_DEST_EXISTS'):stage_into_disposable_home(self.blob,h)
   self.assertEqual((dest/'hands_panel_v0_3.py').read_bytes(),before)
 def test_09_symlink_target_refused(self):
  with tempfile.TemporaryDirectory() as h:
   p=Path(h)/'GPOS/LocalTools';p.mkdir(parents=True)
   (p/'Hands_v0_3').symlink_to(Path(h)/'unrelated')
   with self.assertRaisesRegex(Hold,'HOLD_DEST_EXISTS'):stage_into_disposable_home(self.blob,h)
 def test_10_wrong_hash_refused(self):
  modified=bytearray(self.blob);modified[30]^=1
  with self.assertRaisesRegex(Hold,'HOLD_BUNDLE_HASH'):validate(bytes(modified))
 def test_11_original_shared_GPOS_untouched(self):
  with tempfile.TemporaryDirectory() as h:
   p=Path(h)/'storage/shared/GPOS/BACKUPS';p.mkdir(parents=True)
   (p/'keep.txt').write_text('SAFE')
   stage_into_disposable_home(self.blob,h)
   self.assertEqual((p/'keep.txt').read_text(),'SAFE')
 def test_12_no_server_started_by_staging(self):
  with tempfile.TemporaryDirectory() as h:
   dest=stage_into_disposable_home(self.blob,h)
   self.assertEqual(len(list(dest.iterdir())),3)
   self.assertFalse((dest/'.local_session').exists())
 def test_13_private_GPOS_symlink_refused(self):
  with tempfile.TemporaryDirectory() as h:
   (Path(h)/'GPOS').symlink_to(Path(h)/'outside')
   with self.assertRaisesRegex(Hold,'HOLD_PARENT_LINK'):stage_into_disposable_home(self.blob,h)
 def test_14_tools_symlink_refused(self):
  with tempfile.TemporaryDirectory() as h:
   p=Path(h)/'GPOS';p.mkdir()
   (p/'LocalTools').symlink_to(Path(h)/'elsewhere')
   with self.assertRaisesRegex(Hold,'HOLD_TOOLS_LINK'):stage_into_disposable_home(self.blob,h)
if __name__=='__main__':unittest.main(verbosity=2)
