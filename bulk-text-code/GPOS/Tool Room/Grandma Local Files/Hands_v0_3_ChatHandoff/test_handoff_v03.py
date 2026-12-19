"""Independent, disposable HTTP fixture for ChatGPT→browser local HANDOFF v0.3.
No calls to Google, Supabase, GitHub or actual Android phone.
"""
import http.client, os, pathlib, re, subprocess, sys, tempfile, time, unittest, urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
HOST = '127.0.0.1'
PORT = 8765

class ChatHandoffChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory(prefix='gpos-hands-handoff-v03-')
        cls.home=pathlib.Path(cls.tmp.name)
        cls.path=cls.home/'GPOS/LocalTools/Hands_v0_3'
        cls.path.mkdir(parents=True)
        for nm in ('hands_panel_v0_3.py','gpos_files_v1_1.py','voice_controls_v0_2.js'):
            (cls.path/nm).write_bytes((HERE/nm).read_bytes())
        root=cls.home/'storage/shared/GPOS'
        for d in ('Downloads','Test','APKs/TEST','APKs/RELEASED','BACKUPS','LIBRARY'):
            (root/d).mkdir(parents=True,exist_ok=True)
        (root/'Downloads'/'ordinary.txt').write_text('STAY-PUT')
        (root/'BACKUPS'/'kept.txt').write_text('NO-CHANGES')
        cls.env={**os.environ,'HOME':str(cls.home)}
        cls.proc=subprocess.Popen([sys.executable,str(cls.path/'hands_panel_v0_3.py'),'serve'],env=cls.env,cwd=cls.home,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True)
        for _ in range(80):
            tokenfile=cls.path/'.local_session'
            if tokenfile.exists():
                try:
                    cls.token=tokenfile.read_text().strip()
                    status,_,_=cls.request('GET',f'/t/{cls.token}/')
                    if status==200: break
                except OSError: pass
            time.sleep(.05)
        else:
            cls.proc.terminate()
            raise RuntimeError('Cannot start local fixture HTTP server')

    @classmethod
    def tearDownClass(cls):
        if cls.proc.poll() is None:
            cls.proc.terminate()
            cls.proc.wait(timeout=4)
        cls.proc.stderr.close()
        cls.tmp.cleanup()

    @classmethod
    def request(cls,method,path,body=None,headers=None):
        c=http.client.HTTPConnection(HOST,PORT,timeout=5)
        c.request(method,path,body=body,headers=headers or {})
        r=c.getresponse()
        data=r.read().decode('utf8',errors='replace')
        hh=dict(r.getheaders())
        code=r.status
        c.close()
        return code,data,hh

    @classmethod
    def paired_cookie(cls):
        code,page,h=cls.request('GET',f'/t/{cls.token}/')
        assert code==200
        return h.get('Set-Cookie','').split(';',1)[0]

    def test_01_pairing_requires_unguessable_url(self):
        status,_,head=self.request('GET','/t/WRONG/')
        self.assertEqual(status,404)
        self.assertNotIn('Set-Cookie',head)
        status,body,head=self.request('GET',f'/t/{self.token}/')
        self.assertEqual(status,200)
        self.assertIn('GPOSHandsV03=',head['Set-Cookie'])
        self.assertIn('HttpOnly',head['Set-Cookie'])
        self.assertIn('SameSite=Lax',head['Set-Cookie'])
        self.assertIn('Path=/handoff/',head['Set-Cookie'])
        self.assertNotIn('domain=',head['Set-Cookie'].lower())
    def test_02_read_only_link_requires_cookie(self):
        code,text,_=self.request('GET','/handoff/scan')
        self.assertEqual(code,403)
        self.assertNotIn('ordinary.txt',text)
        self.assertNotIn(self.token,text)
    def test_03_bad_cookie_refused(self):
        code,text,_=self.request('GET','/handoff/scan',headers={'Cookie':'GPOSHandsV03=WRONG'})
        self.assertEqual(code,403)
        self.assertNotIn('ordinary.txt',text)
    def test_04_tampered_host_refused(self):
        code,text,_=self.request('GET','/handoff/scan',headers={'Cookie':self.paired_cookie(),'Host':'wrong.example'})
        self.assertEqual(code,404)
    def test_05_bounded_scan_preview_has_no_side_effect(self):
        before=(self.home/'storage/shared/GPOS/Downloads/ordinary.txt').read_bytes()
        code,body,heads=self.request('GET','/handoff/scan',headers={'Cookie':self.paired_cookie()})
        self.assertEqual(code,200)
        self.assertIn('GPOS Command Card',body)
        self.assertIn('RUN SCAN (READ ONLY)',body)
        self.assertIn('No',body)
        self.assertNotIn('ordinary.txt',body)
        self.assertEqual(before,(self.home/'storage/shared/GPOS/Downloads/ordinary.txt').read_bytes())
        self.assertEqual(list((self.home/'GPOS/LocalTools').glob('receipts/*')),[])
        self.assertEqual(heads['Cache-Control'],'no-store')
    def test_06_bounded_plan_preview(self):
        code,body,_=self.request('GET','/handoff/plan',headers={'Cookie':self.paired_cookie()})
        self.assertEqual(code,200)
        self.assertIn('RUN PLAN (READ ONLY)',body)
        self.assertNotIn('ordinary.txt',body)
    def test_07_status_help_home_inert(self):
        cookie=self.paired_cookie()
        for cmd in ('status','help','home'):
            code,body,_=self.request('GET','/handoff/'+cmd,headers={'Cookie':cookie})
            self.assertEqual(code,200)
            self.assertIn('GPOS Command Card',body)
            self.assertNotIn('ordinary.txt',body)
            self.assertNotIn('RUN SCAN',body)
    def test_08_mutating_commands_not_accepted(self):
        cookie=self.paired_cookie()
        for cmd in ('move','copy','install','rm','delete','sign','shell','folders'):
            code,body,_=self.request('GET','/handoff/'+cmd,headers={'Cookie':cookie})
            self.assertEqual(code,404,cmd)
            self.assertNotIn('ordinary.txt',body)
    def test_09_query_and_percent_traversal_rejected(self):
        cookie=self.paired_cookie()
        for cmd in ('/handoff/scan?x=1','/handoff/scan/','/handoff/%73can','/handoff/../../BACKUPS','/handoff//scan'):
            code,_,_=self.request('GET',cmd,headers={'Cookie':cookie})
            self.assertEqual(code,404,cmd)
    def test_10_GET_cannot_execute_an_action(self):
        for path in (f'/t/{self.token}/action','/handoff/scan'):
            code,body,_=self.request('GET',path,headers={'Cookie':self.paired_cookie()})
            if path.startswith('/handoff'):
                self.assertEqual(code,200)
            else: self.assertEqual(code,404)
            self.assertTrue((self.home/'storage/shared/GPOS/Downloads/ordinary.txt').exists())
    def test_11_confirmed_readonly_scan_generates_receipt(self):
        params=urllib.parse.urlencode({'token':self.token,'act':'scan'}).encode()
        code,text,headers=self.request('POST',f'/t/{self.token}/action',body=params,headers={'Content-Type':'application/x-www-form-urlencoded','Origin':'http://127.0.0.1:8765'})
        self.assertEqual(code,200)
        self.assertIn('GPOS_FILES_SCAN_PASS',text)
        self.assertEqual((self.home/'storage/shared/GPOS/BACKUPS/kept.txt').read_text(),'NO-CHANGES')
    def test_12_external_origin_POST_refused(self):
        params=urllib.parse.urlencode({'token':self.token,'act':'folders'}).encode()
        code,_,_=self.request('POST',f'/t/{self.token}/action',body=params,headers={'Content-Type':'application/x-www-form-urlencoded','Origin':'https://outside.example'})
        self.assertEqual(code,403)
        self.assertFalse((self.home/'storage/shared/GPOS/APKs/INSTALLED').exists())
    def test_13_invalid_long_cookie_does_not_crash(self):
        code,body,_=self.request('GET','/handoff/plan',headers={'Cookie':'GPOSHandsV03='+'z'*1100})
        self.assertEqual(code,403)
        self.assertNotIn(self.token,body)

if __name__=='__main__': unittest.main(verbosity=2)
