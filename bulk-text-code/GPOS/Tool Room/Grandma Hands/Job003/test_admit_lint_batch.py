import tempfile, unittest
from pathlib import Path
from admit_lint_batch import admit,rows,read,canon
NS='https://schema.gradle.org/dependency-verification'
K='<component group="org.jetbrains.kotlin" name="kotlin-stdlib-common" version="2.0.21"><artifact name="kotlin-stdlib-common-2.0.21.module"><sha256 value="'+('a'*64)+'"/></artifact></component>'
C='<component group="a" name="b" version="1"><artifact name="b-1.jar"><sha256 value="'+('b'*64)+'"/></artifact></component>'
def xml(s):return '<verification-metadata xmlns="'+NS+'"><configuration><verify-metadata>true</verify-metadata></configuration><components>'+s+'</components></verification-metadata>'
LOG="Dependency verification failed for configuration ':lintClassPath'\n - lint-checks-31.7.3.jar (com.android.tools.lint:lint-checks:31.7.3) from repository Google\n - lint-checks-31.7.3.pom (com.android.tools.lint:lint-checks:31.7.3) from repository Google\n"
class Test(unittest.TestCase):
 def test_parser(self):self.assertEqual(len(rows(LOG)),2)
 def test_unknown_repo(self):
  with self.assertRaises(SystemExit):rows(LOG.replace('Google','Unknown'))
 def test_bad_path(self):
  with self.assertRaises(SystemExit):rows(LOG.replace('lint-checks-31.7.3.jar','../bad.jar'))
 def run_admit(self,log=LOG,mutate=False,bad=False):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'active.xml';b=Path(d)/'baseline.xml';b.write_text(xml(C));p.write_text(xml(C+K).replace('true','false') if mutate else xml(C+K));old=p.read_bytes()
   try:admit(p,b,log,Path(d),lambda *a: 'x' if bad else 'c'*64)
   except SystemExit:self.assertEqual(p.read_bytes(),old);raise
   self.assertEqual(len(read(p)[4]),4);self.assertEqual((p.parent/'verification-metadata.pre-lint-batch.xml').read_bytes(),old)
 def test_batch(self):self.run_admit()
 def test_policy_change(self):
  with self.assertRaises(SystemExit):self.run_admit(mutate=True)
 def test_existing_entry(self):
  with self.assertRaises(SystemExit):self.run_admit(LOG+' - b-1.jar (a:b:1) from repository Google\n')
 def test_invalid_digest(self):
  with self.assertRaises(SystemExit):self.run_admit(bad=True)
if __name__=='__main__':unittest.main()
