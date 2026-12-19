import base64, tempfile, unittest, uuid, os
from pathlib import Path
import receive_only_fix02 as r
class Test(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup);self.p=Path(self.t.name);b=b'GPOS receive-only pilot\n';self.v={'id':str(uuid.uuid4()),'name':'pilot.txt','sha256':r.digest(b),'size':len(b),'body_b64':base64.b64encode(b).decode()}
 def test_accept(self):
  calls=[]
  def request(p,v=None):
   calls.append((p,v));return self.v if p==r.NEXT else {'status':'RECEIVED','id':self.v['id']}
  self.assertTrue(r.once(self.p,request));self.assertEqual([x[0] for x in calls],[r.NEXT,r.ACK]);p=next(self.p.iterdir());self.assertEqual(p.stat().st_mode&0o777,0o600);self.assertEqual(r.digest(p.read_bytes()),self.v['sha256'])
 def test_empty(self):self.assertFalse(r.once(self.p,lambda *x:None));self.assertEqual(list(self.p.iterdir()),[])
 def test_bad(self):
  for k,v in [('name','../escape.py'),('name','key.pem'),('name','x..py'),('sha256','0'*64),('size',True),('size',262145),('id','../x'),('body_b64','***')]:
   with self.subTest(k=k,v=v),self.assertRaises(ValueError):r.stage(self.p,{**self.v,k:v})
  self.assertEqual(list(self.p.iterdir()),[])
 def test_extra(self):
  with self.assertRaises(ValueError):r.stage(self.p,{**self.v,'execute':True})
 def test_replay(self):self.assertEqual(r.stage(self.p,self.v),r.stage(self.p,self.v));self.assertEqual(len(list(self.p.iterdir())),1)
 def test_conflict(self):
  p=self.p/(self.v['id']+'--'+self.v['name']);p.write_bytes(b'old');p.chmod(0o600)
  with self.assertRaises(ValueError):r.stage(self.p,self.v)
  self.assertEqual(p.read_bytes(),b'old')
 def test_symlink(self):
  p=self.p/(self.v['id']+'--'+self.v['name']);p.symlink_to('/dev/null')
  with self.assertRaises(OSError):r.stage(self.p,self.v)
 def test_executable_existing(self):
  r.stage(self.p,self.v);next(self.p.iterdir()).chmod(0o700)
  with self.assertRaises(ValueError):r.stage(self.p,self.v)
 def test_receipt_failure(self):
  with self.assertRaises(ValueError):r.once(self.p,lambda p,v=None:self.v if p==r.NEXT else {'status':'wrong'})
  self.assertEqual(len(list(self.p.iterdir())),1)
 def test_duplicate(self):
  import json
  with self.assertRaises(ValueError):json.loads('{"a":1,"a":2}',object_pairs_hook=r.unique)
 def test_unsafe_inbox(self):
  self.p.chmod(0o755)
  with self.assertRaises(ValueError):r.stage(self.p,self.v)
 def test_script_inert(self):
  b=b'raise RuntimeError("never execute")';v={**self.v,'name':'pilot.py','sha256':r.digest(b),'size':len(b),'body_b64':base64.b64encode(b).decode()};r.stage(self.p,v);self.assertEqual(next(self.p.iterdir()).read_bytes(),b)
 def test_hardlinks_denied(self):
  from unittest.mock import patch
  with patch('os.link',side_effect=PermissionError('Android denies hard links')) as link:
   self.assertEqual(r.stage(self.p,self.v)['sha256'],self.v['sha256']);link.assert_not_called()
 def test_partial_file_no_ack(self):
  p=self.p/(self.v['id']+'--'+self.v['name']);p.write_bytes(b'partial');p.chmod(0o600);calls=[]
  def request(route,value=None):
   calls.append(route);return self.v
  with self.assertRaises(ValueError):r.once(self.p,request)
  self.assertEqual(calls,[r.NEXT]);self.assertEqual(p.read_bytes(),b'partial')
 def test_fsync_failure_no_ack(self):
  from unittest.mock import patch
  calls=[]
  def request(route,value=None):
   calls.append(route);return self.v
  with patch('os.fsync',side_effect=OSError('simulated write failure')):
   with self.assertRaises(OSError):r.once(self.p,request)
  self.assertEqual(calls,[r.NEXT])
if __name__=='__main__':unittest.main(verbosity=2)
