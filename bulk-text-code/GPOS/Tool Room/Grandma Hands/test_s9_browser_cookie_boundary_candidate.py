"""GPOS S9 Hands v0.3: disposable separate-browser boundary QA only.
No Android field operation, cloud request, daemon, job queue, or changed original files.
"""
import http.client
import http.cookiejar
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.parse
import urllib.request

HERE = Path(__file__).resolve().parent
URL = 'http://127.0.0.1:8765'
FILES = ('hands_panel_v0_3.py','gpos_files_v1_1.py','voice_controls_v0_2.js')

class S9IsolatedBrowserBoundary(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory(prefix='GPOS_S9_BROWSER_BOUNDARY_')
        cls.home=Path(cls.tmp.name)
        cls.inst=cls.home/'GPOS/LocalTools/Hands_v0_3'
        cls.inst.mkdir(parents=True)
        for name in FILES:
            (cls.inst/name).write_bytes((HERE/name).read_bytes())
        root=cls.home/'storage/shared/GPOS'
        for d in ('Downloads','Test','APKs/TEST','APKs/RELEASED','BACKUPS','_ASSISTANT'):
            (root/d).mkdir(parents=True,exist_ok=True)
        (root/'Downloads/ordinary.txt').write_text('PRESERVE_ME')
        (root/'BACKUPS/precious.bin').write_bytes(b'NO_TOUCH')
        env={**os.environ,'HOME':str(cls.home)}
        cls.proc=subprocess.Popen([sys.executable,str(cls.inst/'hands_panel_v0_3.py'),'serve'],cwd=cls.home,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        for _ in range(70):
            tok=cls.inst/'.local_session'
            if tok.exists() and tok.read_text().strip():
                cls.token=tok.read_text().strip()
                try:
                    x=urllib.request.urlopen(URL+f'/t/{cls.token}/',timeout=0.5)
                    x.close()
                    break
                except (OSError,urllib.error.HTTPError):
                    pass
            time.sleep(.05)
        else:
            raise RuntimeError('LOCAL_BROWSER_FIXTURE_NOT_READY')
        cls.cookiesA=http.cookiejar.CookieJar()
        cls.cookiesB=http.cookiejar.CookieJar()
        cls.browserA=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cls.cookiesA),urllib.request.ProxyHandler({}))
        cls.browserB=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cls.cookiesB),urllib.request.ProxyHandler({}))
    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        try: cls.proc.wait(timeout=3)
        except subprocess.TimeoutExpired: cls.proc.kill();cls.proc.wait(timeout=3)
        cls.proc.stdout.close();cls.proc.stderr.close()
        cls.tmp.cleanup()
    def call(self,browser,path,request=None):
        try:
            with browser.open(request or (URL+path),timeout=3) as r:return r.status,r.read().decode(),dict(r.headers)
        except urllib.error.HTTPError as e:return e.code,e.read().decode(errors='replace'),dict(e.headers)
    def test_01_unpaired_new_browser_is_denied(self):
        code,body,_=self.call(self.browserB,'/handoff/scan')
        self.assertEqual(code,403)
        self.assertNotIn(self.token,body)
    def test_02_pair_browser_A_by_private_url(self):
        code,body,headers=self.call(self.browserA,f'/t/{self.token}/')
        self.assertEqual(code,200)
        self.assertIn('HttpOnly',headers.get('Set-Cookie',''))
        self.assertIn('SameSite=Lax',headers.get('Set-Cookie',''))
        self.assertEqual(len(list(self.cookiesA)),1)
        cookie=next(iter(self.cookiesA))
        self.assertEqual(cookie.path,'/handoff/')
    def test_03_paired_browser_displays_inert_card(self):
        code,body,_=self.call(self.browserA,'/handoff/scan')
        self.assertEqual(code,200)
        self.assertIn('RUN SCAN (READ ONLY)',body)
        self.assertNotIn('PRESERVE_ME',body)
        self.assertFalse((self.home/'GPOS/LocalTools/receipts').exists())
    def test_04_unpaired_browser_remains_denied(self):
        code,body,_=self.call(self.browserB,'/handoff/scan')
        self.assertEqual(code,403)
        self.assertNotIn('RUN SCAN',body)
    def test_05_direct_move_link_not_authorized(self):
        code,body,_=self.call(self.browserA,'/handoff/move')
        self.assertEqual(code,404)
    def test_06_no_get_side_effects(self):
        for action in ('plan','status','help','home'):
            code,_,_=self.call(self.browserA,'/handoff/'+action)
            self.assertEqual(code,200)
        self.assertEqual((self.home/'storage/shared/GPOS/Downloads/ordinary.txt').read_text(),'PRESERVE_ME')
        self.assertEqual((self.home/'storage/shared/GPOS/BACKUPS/precious.bin').read_bytes(),b'NO_TOUCH')
        self.assertFalse((self.home/'GPOS/LocalTools/receipts').exists())
    def test_07_wrong_origin_POST_rejected(self):
        body=urllib.parse.urlencode({'token':self.token,'act':'scan'}).encode()
        req=urllib.request.Request(URL+f'/t/{self.token}/action',body,headers={'Content-Type':'application/x-www-form-urlencoded','Origin':'https://other.example'},method='POST')
        code,_,_=self.call(self.browserA,'',req)
        self.assertEqual(code,403)
        self.assertFalse((self.home/'GPOS/LocalTools/receipts').exists())
    def test_08_explicit_local_confirmation_creates_readonly_receipt(self):
        body=urllib.parse.urlencode({'token':self.token,'act':'scan'}).encode()
        req=urllib.request.Request(URL+f'/t/{self.token}/action',body,headers={'Content-Type':'application/x-www-form-urlencoded','Origin':URL},method='POST')
        code,text,_=self.call(self.browserA,'',req)
        self.assertEqual(code,200)
        self.assertIn('GPOS_FILES_SCAN_PASS',text)
        self.assertEqual((self.home/'storage/shared/GPOS/Downloads/ordinary.txt').read_text(),'PRESERVE_ME')
        self.assertEqual((self.home/'storage/shared/GPOS/BACKUPS/precious.bin').read_bytes(),b'NO_TOUCH')
    def test_09_private_token_not_in_hand_off_403(self):
        code,body,_=self.call(self.browserB,'/handoff/plan')
        self.assertEqual(code,403)
        self.assertNotIn(self.token,body)
    def test_10_cross_site_query_not_rescued(self):
        code,_,_=self.call(self.browserA,'/handoff/scan?run=1')
        self.assertEqual(code,404)

if __name__ == '__main__':unittest.main(verbosity=2)
