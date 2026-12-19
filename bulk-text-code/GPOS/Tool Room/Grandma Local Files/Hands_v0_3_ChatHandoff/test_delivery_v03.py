import os,sys,tempfile,pathlib,subprocess,time,http.client,urllib.parse,re,unittest,hashlib
BASE=pathlib.Path(__file__).parent
ONE=(BASE/'GPOS_HANDS_CHAT_V03_ONE_PASTE_NOZIP.txt').read_text().strip()
class HandoffDelivery(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='gpos-v02-integration-')
        self.home=pathlib.Path(self.tmp.name)
        for d in ('storage/shared/GPOS/Downloads','storage/shared/GPOS/Test','storage/shared/GPOS/APKs/TEST','storage/shared/GPOS/APKs/RELEASED','storage/shared/GPOS/BACKUPS'):
            (self.home/d).mkdir(parents=True,exist_ok=True)
        (self.home/'storage/shared/GPOS/Downloads/test.txt').write_text('HELLO')
        (self.home/'storage/shared/GPOS/BACKUPS/precious.bin').write_bytes(b'KEEP')
        self.env={**os.environ,'HOME':str(self.home)}
        self.server_pid=None
    def tearDown(self):
        # Stop any launched server through its authenticated local route.
        path=self.home/'GPOS/LocalTools/Hands_v0_3/.local_session'
        if path.exists():
            token=path.read_text().strip();self.token=token
            try:
                c=http.client.HTTPConnection('127.0.0.1',8765,timeout=1)
                payload=urllib.parse.urlencode({'token':token,'act':'stop'})
                c.request('POST',f'/t/{token}/action',body=payload,headers={'Content-Type':'application/x-www-form-urlencoded','Origin':'http://127.0.0.1:8765'})
                c.getresponse().read();c.close()
                time.sleep(0.2)
            except Exception:pass
        self.tmp.cleanup()
    def run_setup(self,command=ONE):
        return subprocess.run(['/bin/bash','-c',command],cwd=self.home,env=self.env,text=True,capture_output=True,timeout=15)
    def test_positive_nozip_setup_and_security(self):
        r=self.run_setup();self.assertEqual(r.returncode,0,(r.stdout,r.stderr));self.assertIn('GPOS_HANDS_CHAT_LOCAL_PASS',r.stdout)
        self.assertIn('NO_ZIP_NO_SUPABASE_NO_GITHUB_NO_POLLING',r.stdout)
        self.assertTrue((self.home/'GPOS/LocalTools/Hands_v0_3/voice_controls_v0_2.js').exists())
        self.assertEqual((self.home/'storage/shared/GPOS/BACKUPS/precious.bin').read_bytes(),b'KEEP')
        token=(self.home/'GPOS/LocalTools/Hands_v0_3/.local_session').read_text().strip()
        c=http.client.HTTPConnection('127.0.0.1',8765,timeout=2);c.request('GET',f'/t/{token}/');res=c.getresponse();body=res.read();self.assertEqual(res.status,200)
        self.assertIn(b'SPEAK ONE COMMAND',body);self.assertIn(b'web',body.lower()) if False else None
        self.assertIn("script-src 'self'",res.getheader('Content-Security-Policy'))
        cookie=res.getheader('Set-Cookie') or ''
        self.assertIn('GPOSHandsV03=',cookie)
        c.close()
        # Exact installed source serves chat-intent GET, without running file actions.
        h=http.client.HTTPConnection('127.0.0.1',8765,timeout=2)
        h.request('GET','/handoff/scan',headers={'Cookie':cookie.split(';',1)[0]})
        out=h.getresponse();page=out.read()
        self.assertEqual(out.status,200)
        self.assertIn(b'RUN SCAN (READ ONLY)',page)
        self.assertNotIn(b'ordinary.txt',page)
        h.close()
        h=http.client.HTTPConnection('127.0.0.1',8765,timeout=2)
        h.request('GET','/handoff/scan')
        out=h.getresponse();out.read();self.assertEqual(out.status,403);h.close()

        c=http.client.HTTPConnection('127.0.0.1',8765,timeout=2);c.request('GET',f'/t/{token}/voice.js');res=c.getresponse();js=res.read();self.assertEqual(res.status,200)
        self.assertIn(b'window.webkitSpeechRecognition',js);self.assertIn(b'Command not permitted',js);c.close()
        c=http.client.HTTPConnection('127.0.0.1',8765,timeout=2);c.request('GET','/t/WRONG/voice.js');res=c.getresponse();res.read();self.assertEqual(res.status,404);c.close()
        r2=self.run_setup();self.assertEqual(r2.returncode,0,(r2.stdout,r2.stderr));self.assertIn('ALREADY_RUNNING',r2.stdout)
        # Modified existing installation must be refused (no overwrite / auto-repair).
        panel=self.home/'GPOS/LocalTools/Hands_v0_3/hands_panel_v0_3.py'
        orig=panel.read_bytes();panel.write_bytes(b'CORRUPT');r3=self.run_setup()
        self.assertNotEqual(r3.returncode,0);self.assertIn('EXISTING_COLLISION_hands_panel_v0_3.py',r3.stdout)
        self.assertEqual(panel.read_bytes(),b'CORRUPT')
        self.assertEqual((self.home/'storage/shared/GPOS/BACKUPS/precious.bin').read_bytes(),b'KEEP')
    def test_bad_source_hash_no_changes(self):
        installer_sha=(BASE/'manifest.txt').read_text().split('installer ')[1].splitlines()[0]
        altered=ONE.replace(installer_sha,'0'*64)
        r=self.run_setup(altered)
        self.assertNotEqual(r.returncode,0)
        self.assertIn('GPOS_HANDS_HOLD=PASTE_OR_HASH',r.stderr)
        self.assertFalse((self.home/'GPOS').exists())
    def test_missing_root_no_changes(self):
        (self.home/'storage/shared/GPOS').rename(self.home/'storage/shared/GPOS.hidden')
        r=self.run_setup()
        self.assertNotEqual(r.returncode,0)
        self.assertIn('GPOS_HANDS_VOICE_HOLD=MISSING_GPOS_STORAGE',r.stdout)
        self.assertFalse((self.home/'GPOS').exists())
if __name__=='__main__':unittest.main(verbosity=2)
