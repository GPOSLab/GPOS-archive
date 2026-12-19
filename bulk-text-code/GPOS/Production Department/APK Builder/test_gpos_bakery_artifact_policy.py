import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from gpos_bakery_artifact_policy import (
    POLICY_ID, PolicyHold, admit, folder, inspect_copy, gate_release_or_archive
)

class LifecycleContract(unittest.TestCase):
    def assertHold(self, fn, *args):
        with self.assertRaises(PolicyHold): fn(*args)

    def test_debug_route(self):
        self.assertEqual(admit('debug','TEST'), 'TEST_ONLY_NOT_RELEASED')
        self.assertEqual(admit('recovery','TEST'), 'TEST_ONLY_NOT_RELEASED')
        for typ in ('debug','recovery','test','candidate'):
            for dst in ('RELEASED','ARCHIVE','SOURCE',''):
                self.assertHold(admit,typ,dst)
        for typ in ('release','production','unknown',''):
            self.assertHold(admit,typ,'TEST')

    def test_no_auto_sensitive_operations(self):
        for op in ('RELEASE','ARCHIVE','DELETE','CLEAN','INSTALL'):
            self.assertHold(gate_release_or_archive,op)

    def test_canonical_paths_and_symlink(self):
        with TemporaryDirectory() as temp:
            p=Path(temp)/'GPOS'; p.mkdir()
            self.assertEqual(folder(p,'TEST','Micrathene'), p/'APKs'/'TEST'/'Micrathene')
            self.assertEqual(folder(p,'RELEASED','Micrathene'), p/'APKs'/'RELEASED'/'Micrathene')
            self.assertEqual(folder(p,'ARCHIVE','Micrathene'), p/'APKs'/'ARCHIVE'/'Micrathene')
            self.assertEqual(folder(p,'SOURCE','Micrathene'), p/'Projects'/'STANDALONE'/'Micrathene')
            for name in ('../escape','', 'Foo/Bar','Foo.Bar'):
                self.assertHold(folder,p,'TEST',name)
            self.assertHold(folder,Path(temp),'TEST','Micrathene')
            (p/'APKs').symlink_to(Path(temp),target_is_directory=True)
            self.assertHold(folder,p,'TEST','Micrathene')

    def test_sha_copy_contract(self):
        with TemporaryDirectory() as temp:
            p=Path(temp); src=p/'source.apk'; dst=p/'test.apk'; src.write_bytes(b'android-apk-fixture'); dst.write_bytes(src.read_bytes())
            h=hashlib.sha256(src.read_bytes()).hexdigest()
            receipt=inspect_copy(src,dst,h)
            self.assertEqual(receipt['policy'],POLICY_ID)
            self.assertEqual(receipt['category'],'TEST')
            self.assertFalse(receipt['installed'])
            self.assertFalse(receipt['release_approved'])
            dst.write_bytes(b'corrupted')
            self.assertHold(inspect_copy,src,dst,h)
            self.assertHold(inspect_copy,src,dst,'0'*64)
            self.assertHold(inspect_copy,src,dst,'invalid')

if __name__=='__main__': unittest.main()
