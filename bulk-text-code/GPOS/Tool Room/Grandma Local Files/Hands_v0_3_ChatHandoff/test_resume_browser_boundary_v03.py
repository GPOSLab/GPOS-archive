"""GPOS Hands v0.3 narrow extra qualification: process restart and browser isolation.
Runs only within a disposable Linux temporary HOME; does not touch S8/production.
"""
import os,sys,time,http.client,urllib.parse,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import test_delivery_v03 as helpers

class ResumeBoundary(unittest.TestCase):
    setUp = helpers.HandoffDelivery.setUp
    tearDown = helpers.HandoffDelivery.tearDown
    run_setup = helpers.HandoffDelivery.run_setup
    def wait(self, want, seconds=4):
        stop=time.monotonic()+seconds
        while time.monotonic()<stop:
            c=http.client.HTTPConnection('127.0.0.1',8765,timeout=.5)
            try:
                c.request('GET','/handoff/status');s=c.getresponse().status;c.getresponse if False else None
                c.close()
                if (s==403)==want:return
            except (OSError,TimeoutError):
                if not want:return
            finally:
                c.close()
            time.sleep(.05)
        self.fail(f'Server state mismatch, want_running={want}')

    def get(self,path,headers=None):
        c=http.client.HTTPConnection('127.0.0.1',8765,timeout=1.5)
        try:
            c.request('GET',path,headers=headers or {})
            r=c.getresponse();return r.status,dict(r.getheaders()),r.read()
        finally:c.close()

    def stop(self,token):
        c=http.client.HTTPConnection('127.0.0.1',8765,timeout=1.5)
        try:
            body=urllib.parse.urlencode({'token':token,'act':'stop'})
            c.request('POST',f'/t/{token}/action',body,headers={'Content-Type':'application/x-www-form-urlencoded','Origin':'http://127.0.0.1:8765'})
            r=c.getresponse();r.read();self.assertEqual(r.status,200)
        finally:c.close()

    def test_phone_like_restart_and_two_browser_cookie_boundary(self):
        r=self.run_setup();self.assertEqual(r.returncode,0,(r.stdout,r.stderr))
        base=self.home/'GPOS/LocalTools/Hands_v0_3'
        tok=(base/'.local_session').read_text().strip()
        before={p.name:p.read_bytes() for p in base.iterdir() if p.is_file() and p.name!='panel.log'}
        self.assertTrue(tok)
        status,headers,body=self.get(f'/t/{tok}/')
        self.assertEqual(status,200)
        cookie=headers.get('Set-Cookie','').split(';',1)[0]
        self.assertTrue(cookie.startswith('GPOSHandsV03='))
        self.assertEqual(self.get('/handoff/scan')[0],403,'unpaired browser must not receive token')
        self.assertEqual(self.get('/handoff/scan',{'Cookie':cookie})[0],200)
        self.stop(tok)
        time.sleep(.5)
        # Retry is bounded; Linux TCP socket release can take a short interval.
        rr=None
        for _ in range(15):
            rr=self.run_setup()
            if rr.returncode==0:break
            time.sleep(.2)
        self.assertEqual(rr.returncode,0,(rr.stdout,rr.stderr))
        self.assertIn('GPOS_HANDS_CHAT_LOCAL_PASS',rr.stdout)
        self.assertEqual((base/'.local_session').read_text().strip(),tok)
        after={p.name:p.read_bytes() for p in base.iterdir() if p.is_file() and p.name!='panel.log'}
        self.assertEqual(before,after,'restart must not rewrite installed scripts or private token')
        self.assertEqual(self.get('/handoff/plan',{'Cookie':cookie})[0],200)
        self.assertEqual(self.get('/handoff/plan')[0],403)
        self.assertEqual((self.home/'storage/shared/GPOS/BACKUPS/precious.bin').read_bytes(),b'KEEP')

if __name__=='__main__':
    unittest.main(verbosity=2)
