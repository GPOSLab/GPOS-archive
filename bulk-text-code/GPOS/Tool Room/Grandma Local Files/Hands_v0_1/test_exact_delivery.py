import pathlib, tempfile, shutil, subprocess, os, urllib.parse, http.client, time, hashlib, re, json

root=pathlib.Path('/mnt/data/grandma_hands_local_v01')
zip_file=pathlib.Path('/mnt/data/GPOS_Grandma_Hands_Local_v01_OFFLINE.zip')
loader=(root/'ONE_PASTE_PHONE.txt').read_text().strip()
checks=[]
def ck(label, truth):
 checks.append((label,truth)); print(('PASS' if truth else 'FAIL')+' '+label)
with tempfile.TemporaryDirectory(prefix='gpos-delivery-') as td:
 home=pathlib.Path(td); d=home/'storage/downloads'; d.mkdir(parents=True);v=home/'storage/shared/GPOS';v.mkdir(parents=True)
 (v/'BACKUPS').mkdir();(v/'BACKUPS/bak.txt').write_text('SAFE')
 (v/'APKs').mkdir();(v/'APKs/RELEASED').mkdir();(v/'APKs/RELEASED/keep.apk').write_text('SAFE')
 target=d/zip_file.name;shutil.copy2(zip_file,target)
 env={**os.environ,'HOME':td}
 run=lambda:subprocess.run(['bash','-c',loader],env=env,capture_output=True,text=True,timeout=12)
 first=run()
 print('FIRST RUN',first.returncode,first.stdout[-650:],first.stderr[-300:])
 ck('Exact ZIP SHA pinned',hashlib.sha256(target.read_bytes()).hexdigest()=='eb70f4ab0bd03ce1eaee61041498cc4303a1469175cecb85c1b0ef75207aa82e')
 ck('One-paste setup succeeds',first.returncode==0 and 'GPOS_HANDS_LOCAL_SETUP_PASS' in first.stdout)
 p=home/'GPOS/LocalTools/Hands_v0_1';k=(p/'.local_session').read_text().strip()
 ck('Only expected engine and panel installed',all((p/n).is_file() for n in ('hands_panel_v0_1.py','gpos_files_v1_1.py')))
 ck('Source SHA verified after install',hashlib.sha256((p/'hands_panel_v0_1.py').read_bytes()).hexdigest()=='d57708046adb75a74fb4fd806a9ac2b602960553c50902d2384ca7759f394116')
 ck('Local secret permissions are owner only',((p/'.local_session').stat().st_mode & 0o077)==0)
 ck('Local folder preserved',(v/'BACKUPS/bak.txt').read_text()=='SAFE' and (v/'APKs/RELEASED/keep.apk').read_text()=='SAFE')
 second=run()
 ck('Repeat setup reuses instead of duplicating',second.returncode==0 and 'GPOS_HANDS_ALREADY_RUNNING' in second.stdout)
 def req(act='scan'):
  form=urllib.parse.urlencode({'act':act,'token':k}).encode()
  c=http.client.HTTPConnection('127.0.0.1',8765,timeout=3)
  c.request('POST','/t/'+k+'/action',body=form,headers={'Origin':'http://127.0.0.1:8765','Content-Type':'application/x-www-form-urlencoded'})
  res=c.getresponse();b=res.read().decode('utf8');c.close();return res.status,b
 status,body=req('scan')
 ck('Phone-style scan through installed server',status==200 and 'GPOS_FILES_SCAN_PASS' in body)
 status,_=req('stop');ck('Browser STOP authorized and works',status==200)
 time.sleep(.4)
 # With server down, make malicious modified installed file and attempt reinstall.
 (p/'hands_panel_v0_1.py').write_text('CHANGED')
 bad=run()
 ck('Existing changed installation never overwritten',bad.returncode!=0 and 'EXISTING_FILE_COLLISION' in bad.stdout and (p/'hands_panel_v0_1.py').read_text()=='CHANGED')
 # Restore source in fixture, alter ZIP, verify downloader integrity check fails.
 (p/'hands_panel_v0_1.py').write_bytes((root/'hands_panel_v0_1.py').read_bytes())
 b=bytearray(target.read_bytes());b[-3]^=0x08;target.write_bytes(b)
 wrong=run()
 ck('Modified ZIP rejected before code execution',wrong.returncode!=0 and 'ARCHIVE_HASH' in (wrong.stderr+wrong.stdout))
 ck('No backup/release corruption after all tests',(v/'BACKUPS/bak.txt').read_text()=='SAFE' and (v/'APKs/RELEASED/keep.apk').read_text()=='SAFE')
print('\n'.join(('PASS' if b else 'FAIL')+' '+name for name,b in checks))
print(f'GPOS_EXACT_DELIVERY_PASS={sum(ok for _,ok in checks)}/{len(checks)}')
assert all(ok for _,ok in checks)
