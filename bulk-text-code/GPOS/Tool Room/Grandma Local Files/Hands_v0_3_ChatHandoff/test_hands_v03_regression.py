from __future__ import annotations
import tempfile, pathlib, shutil, subprocess, os, time, http.client, urllib.parse, hashlib, sys, unittest, re

HERE=pathlib.Path(__file__).parent
class HandsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory(prefix='hands-real-test-'); cls.home=pathlib.Path(cls.temp.name)
        cls.hand=cls.home/'GPOS/LocalTools/Hands_v0_1';cls.hand.mkdir(parents=True)
        for x in ['hands_panel_v0_3.py','gpos_files_v1_1.py','voice_controls_v0_2.js']:
            shutil.copy2(HERE/x,cls.hand/x)
        cls.root=cls.home/'storage/shared/GPOS'; cls.root.mkdir(parents=True)
        for p in ['Downloads','Test','APKs/TEST','APKs/RELEASED','BACKUPS','LIBRARY','Applications','Builder']:
            (cls.root/p).mkdir(parents=True,exist_ok=True)
        (cls.root/'Downloads'/'picture.jpg').write_bytes(b'image test 0123')
        (cls.root/'Downloads'/'ordinary.txt').write_bytes(b'hello test 123')
        (cls.root/'Downloads'/'keygen-secret.txt').write_bytes(b'KEEP')
        (cls.root/'BACKUPS'/'precious.txt').write_bytes(b'KEEP-BACKUPS')
        (cls.root/'APKs/RELEASED'/'release.apk').write_bytes(b'KEEP-RELEASE')
        cls.env={**os.environ,'HOME':str(cls.home)}
        cls.proc=subprocess.Popen([sys.executable, str(cls.hand/'hands_panel_v0_3.py'),'serve'],cwd=cls.home,env=cls.env,stdout=subprocess.PIPE,stderr=subprocess.PIPE, text=True)
        for i in range(60):
            if (cls.hand/'.local_session').exists():
                try:
                    cls.token=(cls.hand/'.local_session').read_text().strip();cls.url=f'/t/{cls.token}/';c=http.client.HTTPConnection('127.0.0.1',8765,timeout=1);c.request('GET',cls.url);r=c.getresponse();r.read();c.close();break
                except (ConnectionError,OSError):pass
            time.sleep(0.05)
        else:
            cls.proc.kill();raise RuntimeError('server did not start')

    @classmethod
    def tearDownClass(cls):
        if cls.proc.poll() is None:
            cls.proc.terminate();cls.proc.wait(timeout=4)
        cls.proc.stdout.close();cls.proc.stderr.close();cls.temp.cleanup()

    def req(self,method='GET',path=None,params=None,headers=None):
        path=path if path is not None else self.url
        data=urllib.parse.urlencode(params).encode() if params is not None else None
        hs={} if headers is None else dict(headers)
        if data is not None:
            hs.setdefault('Content-Type','application/x-www-form-urlencoded')
            hs.setdefault('Origin','http://127.0.0.1:8765')
            hs.setdefault('Content-Length',str(len(data)))
        c=http.client.HTTPConnection('127.0.0.1',8765,timeout=4)
        c.request(method,path,body=data,headers=hs)
        r=c.getresponse();body=r.read().decode('utf8');code=r.status;hh=dict(r.getheaders());c.close()
        return code,body,hh
    def post(self,action,**kwargs):
        return self.req('POST',self.url+'action',{'token':self.token,'act':action,**kwargs})

    def test_01_originals_preserved_at_start(self):
        self.assertEqual((self.root/'BACKUPS/precious.txt').read_bytes(),b'KEEP-BACKUPS')
        self.assertEqual((self.root/'APKs/RELEASED/release.apk').read_bytes(),b'KEEP-RELEASE')
    def test_02_local_dashboard(self):
        code,body,h=self.req();self.assertEqual(code,200);self.assertIn('GPOS Grandma Hands',body);self.assertIn('PREVIEW selected file',body)
        self.assertIn('no-store',h['Cache-Control']);self.assertIn("default-src 'none'",h['Content-Security-Policy'])
    def test_03_bad_token_404(self):
        code,body,_=self.req(path='/t/not-the-key/');self.assertEqual(code,404);self.assertNotIn('keygen-secret.txt',body)
    def test_04_bad_host_404(self):
        code,_,_=self.req(headers={'Host':'hostile.example'});self.assertEqual(code,404)
    def test_05_cross_site_csrf_denied(self):
        code,_,_=self.req('POST',self.url+'action',{'token':self.token,'act':'folders'},headers={'Origin':'https://evil.example'})
        self.assertEqual(code,403)
    def test_06_no_origin_no_referer_denied(self):
        code,_,_=self.req('POST',self.url+'action',{'token':self.token,'act':'folders'},headers={'Origin':''})
        self.assertEqual(code,403)
    def test_07_bad_body_token_denied(self):
        code,_,_=self.req('POST',self.url+'action',{'token':'bad','act':'scan'});self.assertEqual(code,403)
    def test_08_scan_returns_receipt(self):
        code,body,_=self.post('scan');self.assertEqual(code,200);self.assertIn('GPOS_FILES_SCAN_PASS',body)
        self.assertIn('picture.jpg',body)
        self.assertEqual((self.root/'Downloads/ordinary.txt').read_bytes(),b'hello test 123')
    def test_09_plan_returns_receipt(self):
        code,body,_=self.post('plan');self.assertEqual(code,200);self.assertIn('GPOS_FILES_PLAN_PASS',body)
    def test_10_symlink_protection(self):
        (self.root/'Downloads'/'out.link').symlink_to(self.root/'BACKUPS/precious.txt')
        code,body,_=self.post('preview',source='Downloads/out.link',shelf='Test',operation='copy')
        self.assertEqual(code,409);self.assertIn('HOLD',body)
    def test_11_source_protection(self):
        code,body,_=self.post('preview',source='Downloads/keygen-secret.txt',shelf='Test',operation='copy')
        self.assertEqual(code,409);self.assertIn('HOLD',body)
    def test_12_path_traversal_rejection(self):
        code,body,_=self.post('preview',source='Downloads/../BACKUPS/precious.txt',shelf='Test',operation='copy')
        self.assertEqual(code,409)
    def test_13_protected_destination_refusal(self):
        code,body,_=self.post('preview',source='Downloads/ordinary.txt',shelf='APKs/RELEASED',operation='copy')
        self.assertEqual(code,409)
    def test_14_verified_copy_confirm_one_shot(self):
        code,body,_=self.post('preview',source='Downloads/picture.jpg',shelf='Test',operation='copy')
        self.assertEqual(code,200);self.assertIn('CONFIRM COPY',body)
        m=re.search('name="nonce" value="([^"]+)"',body);self.assertTrue(m)
        nonce=m.group(1)
        code,body,_=self.post('confirm',nonce=nonce)
        self.assertEqual(code,200);self.assertIn('GPOS_FILES_COPY_PASS',body)
        self.assertEqual((self.root/'Test/picture.jpg').read_bytes(),(self.root/'Downloads/picture.jpg').read_bytes())
        code,body,_=self.post('confirm',nonce=nonce)
        self.assertEqual(code,409);self.assertIn('REPLAYED',body)
    def test_15_no_overwrite(self):
        code,body,_=self.post('preview',source='Downloads/picture.jpg',shelf='Test',operation='copy')
        self.assertEqual(code,409);self.assertIn('DESTINATION_EXISTS',body)
    def test_16_move_requires_confirmation(self):
        code,body,_=self.post('preview',source='Downloads/ordinary.txt',shelf='Test',operation='move')
        self.assertEqual(code,200)
        self.assertTrue((self.root/'Downloads/ordinary.txt').exists())
    def test_17_move_change_between_preview_and_confirm_refused(self):
        code,body,_=self.post('preview',source='Downloads/ordinary.txt',shelf='Test',operation='move')
        nonce=re.search('name="nonce" value="([^"]+)"',body).group(1)
        with (self.root/'Downloads/ordinary.txt').open('ab') as f:f.write(b'x')
        code,body,_=self.post('confirm',nonce=nonce)
        self.assertEqual(code,409);self.assertIn('FILE_CHANGED',body)
        self.assertFalse((self.root/'Test/ordinary.txt').exists())
    def test_18_verified_move_receipt(self):
        code,body,_=self.post('preview',source='Downloads/ordinary.txt',shelf='Test',operation='move')
        nonce=re.search('name="nonce" value="([^"]+)"',body).group(1)
        code,body,_=self.post('confirm',nonce=nonce)
        self.assertEqual(code,200);self.assertIn('GPOS_FILES_MOVE_PASS',body)
        self.assertFalse((self.root/'Downloads/ordinary.txt').exists())
        self.assertEqual((self.root/'Test/ordinary.txt').read_bytes(),b'hello test 123x')
    def test_19_approved_folder_creation(self):
        code,body,_=self.post('folders');self.assertEqual(code,200);self.assertIn('GPOS_FILES_FOLDERS_PASS',body)
        self.assertTrue((self.root/'APKs/INSTALLED').is_dir());self.assertTrue((self.root/'BACKUPS').is_dir())
    def test_20_security_final_no_leaks(self):
        self.assertEqual((self.root/'BACKUPS/precious.txt').read_bytes(),b'KEEP-BACKUPS')
        self.assertEqual((self.root/'APKs/RELEASED/release.apk').read_bytes(),b'KEEP-RELEASE')
        r=list((self.home/'GPOS/LocalTools/receipts').glob('FILES-*.json'))
        self.assertGreaterEqual(len(r),4)
        self.assertTrue(any(json['operation']=='move_complete' for json in [__import__('json').loads(z.read_text()) for z in r]))
    def test_21_stop(self):
        code,body,_=self.post('stop');self.assertEqual(code,200);self.assertIn('stopped',body)
        self.proc.wait(timeout=5);self.assertEqual(self.proc.returncode,0)

if __name__=='__main__':unittest.main(verbosity=2)
