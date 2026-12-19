#!/data/data/com.termux/files/usr/bin/python3
"""GPOS Lil Baker: same S8 ingredient delivery, bounded LAB04 native build.
No GitHub credentials, installation, production keys, overwrite or background service.
Only the verified private files and original LAB04 recipe are accepted.
"""
import hashlib,io,json,os,sys,urllib.request,tempfile,pathlib,shutil,subprocess,zipfile,tarfile,time
H=pathlib.Path.home()
HOME=H/'GPOS'/'LilBaker_KeyGen'
ROOT=HOME/'recipe'
SOURCE=HOME/'key-maker-android'
BASE='https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-keygen-lilbaker-v1'
DEVICE='gpos-s8-pocketworkshop-20261023'
COMMIT='d03750cb2c6ee2433bb88bd8c1c33dd1872a1ea3'
PAIRS={'bcprov-1.80.jar':'libbcprov-java_1.80-3_all.deb','bcutil-1.80.jar':'libbcutil-java_1.80-3_all.deb','bcpkix-1.80.jar':'libbcpkix-java_1.80-3_all.deb'}
PINS={'bcprov-1.80.jar':'caaf68a5fdf4a8e039b7e2623aa8370038614b14fbcd20ab4835db2f1c7e823d','bcutil-1.80.jar':'278f097ff10af9b8f0ae317750fcd831f9a0122f5f1be844d2fd9de972d05c94','bcpkix-1.80.jar':'c4cc7873eda3b123859fc8c6aaa4c0afbb25131e2f796dcfc51beadb54d84993'}
SDK_SHA1='0988cacad01b38a18a47bac14a0695f246bc76c1b06c0eeb8eb0dc825ab0c8e0'
class Hold(Exception):pass
def log(s):print('LIL_BAKER: '+s,flush=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def safe_name(k):
    p=pathlib.PurePosixPath(k)
    if not k or k.startswith('/') or '\\' in k or any(c in ('.','..') or c.startswith('.') for c in p.parts) or not all(x.isascii() for x in k):raise Hold('UNSAFE_RECIPE_PATH')
    return p
def get(url,cap=70000000,headers=None):
    if not url.startswith('https://'):raise Hold('HTTPS_REQUIRED')
    req=urllib.request.Request(url,headers=headers or {'User-Agent':'GPOS-LilBaker-KeyGen/1'})
    with urllib.request.urlopen(req,timeout=45) as resp:
        if resp.status!=200:raise Hold('DOWNLOAD_STATUS_'+str(resp.status))
        buf=bytearray()
        while True:
            block=resp.read(1024*256)
            if not block:break
            buf.extend(block)
            if len(buf)>cap:raise Hold('DOWNLOAD_TOO_LARGE')
        return bytes(buf)
def write_checked(dest,data,expected):
    if sha(data)!=expected:raise Hold('FILE_SHA256_MISMATCH:'+dest.name)
    dest.parent.mkdir(parents=True,exist_ok=True)
    if dest.exists():
        if not dest.is_file() or sha(dest.read_bytes())!=expected:raise Hold('EXISTING_FILE_DIFFERENT:'+dest.name)
        return
    t=dest.with_name(dest.name+'.new')
    if t.exists():raise Hold('STAGING_PREVIOUS_INCOMPLETE:'+dest.name)
    t.write_bytes(data)
    t.replace(dest)
def stage_bundle(bundle):
    if bundle.get('commit')!=COMMIT:raise Hold('WRONG_GIT_COMMIT')
    recipe=bundle['recipe'];source=bundle['source']
    recipe_pins=json.loads(recipe['files']['SOURCE_PINS.json'])
    if recipe_pins['commit']!=COMMIT or len(recipe_pins['protected_file_blobs'])!=22:raise Hold('WRONG_RECIPE_PINS')
    if set(source)!=set(recipe_pins['protected_file_blobs']):raise Hold('SOURCE_SET_DIFFERENT_FROM_22_PINS')
    if set(recipe['files'])!=set(recipe['sha256']):raise Hold('RECIPE_FILE_SET_MISMATCH')
    for k,v in source.items():
        safe_name(k)
        if blob(v.encode('utf-8'))!=recipe_pins['protected_file_blobs'][k]:raise Hold('ORIGINAL_GIT_BLOB_MISMATCH:'+k)
    for k,v in recipe['files'].items():
        safe_name(k)
        if sha(v.encode('utf-8'))!=recipe['sha256'][k]:raise Hold('RECIPE_SHA_MISMATCH:'+k)
    HOME.mkdir(parents=True,exist_ok=True)
    # Verify whole payload before touching existing destination.
    for path,val in source.items():write_checked(SOURCE/path,val.encode('utf-8'),sha(val.encode('utf-8')))
    for path,val in recipe['files'].items():write_checked(ROOT/path,val.encode('utf-8'),recipe['sha256'][path])
    return len(source)
def get_deps():
    dep=ROOT/'deps';dep.mkdir(parents=True,exist_ok=True)
    for name,debname in PAIRS.items():
        target=dep/name
        if target.is_file() and sha(target.read_bytes())==PINS[name]:continue
        if target.exists():raise Hold('WRONG_EXISTING_DEPENDENCY:'+name)
        log('getting existing recipe ingredient '+name)
        u='https://deb.debian.org/debian/pool/main/b/bouncycastle/'+debname
        raw=get(u,cap=12000000)
        if raw[:8]!=b'!<arch>\n':raise Hold('DEBIAN_PACKAGE_INVALID:'+name)
        pos=8;payload=None
        while pos<len(raw):
            hdr=raw[pos:pos+60]
            if len(hdr)<60:break
            nm=hdr[:16].decode('ascii').strip().rstrip('/')
            sz=int(hdr[48:58].decode('ascii').strip())
            body=raw[pos+60:pos+60+sz]
            if nm.startswith('data.tar.'):payload=body;break
            pos+=60+sz+(sz%2)
        if payload is None:raise Hold('DEBIAN_PAYLOAD_MISSING:'+name)
        with tarfile.open(fileobj=io.BytesIO(payload),mode='r:*') as tar:
            names=[x for x in tar.getmembers() if x.isfile() and x.name.endswith('/usr/share/java/'+name)]
            if len(names)!=1:raise Hold('JAR_NOT_IN_DEBIAN_PACKAGE:'+name)
            content=tar.extractfile(names[0]).read()
        write_checked(target,content,PINS[name])
    return True
def android_jar():
    choices=[]
    for env in ['ANDROID_HOME','ANDROID_SDK_ROOT']:
        if os.environ.get(env):choices.append(pathlib.Path(os.environ[env])/'platforms/android-35/android.jar')
    choices.extend([HOME/'sdk/platforms/android-35/android.jar',H/'android-sdk/platforms/android-35/android.jar',H/'GPOS/AndroidSDK/platforms/android-35/android.jar'])
    for p in choices:
        if p.is_file() and p.stat().st_size>1000000:return p
    if shutil.disk_usage(HOME).free<240*1024*1024:raise Hold('PHONE_STORAGE_TOO_LOW_FOR_SDK35')
    log('fetching official Android 35 platform (one-time build ingredient)')
    content=get('https://dl.google.com/android/repository/platform-35_r02.zip',cap=70000000)
    if hashlib.sha1(content).hexdigest()!=SDK_SHA1:raise Hold('OFFICIAL_SDK35_SHA1_MISMATCH')
    with zipfile.ZipFile(io.BytesIO(content)) as z:
        n=[name for name in z.namelist() if name.endswith('/android.jar')]
        if len(n)!=1:raise Hold('SDK35_JAR_NOT_FOUND')
        jar=z.read(n[0])
    if len(jar)<1000000 or not zipfile.is_zipfile(io.BytesIO(jar)):raise Hold('SDK35_JAR_INVALID')
    dest=HOME/'sdk/platforms/android-35/android.jar'
    write_checked(dest,jar,sha(jar))
    return dest
def get_zipalign():
    if shutil.which('zipalign'):return
    # Reuse proven Media Player zipalign helper as a PRIVATE local build helper.
    log('reusing Media Player zipalign compatibility helper')
    raw=get('https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-s8-media-source-v1/zipalign-compat-v1.py',cap=200000)
    import gzip
    if raw.startswith(b'\x1f\x8b'):raw=gzip.decompress(raw)
    if not raw.startswith(b'#!') and not raw.startswith(b'import '):raise Hold('ZIPALIGN_HELPER_INVALID')
    bindir=HOME/'bin';bindir.mkdir(parents=True,exist_ok=True)
    helper=bindir/'zipalign_compat.py';helper.write_bytes(raw)
    wrapper=bindir/'zipalign'
    wrapper.write_text('#!/bin/sh\nexec python3 "'+str(helper)+'" "$@"\n')
    wrapper.chmod(0o700)
    os.environ['PATH']=str(bindir)+os.pathsep+os.environ.get('PATH','')
def do_build():
    run=HOME/'runs';run.mkdir(exist_ok=True)
    dest=run/('LAB04_'+time.strftime('%Y%m%d_%H%M%S'))
    dest.mkdir()
    cmd=['python3',str(ROOT/'build_keygen_lab04.py'),'--project',str(SOURCE),'--out',str(dest),'--android-jar',str(android_jar()),'--allow-androidx-download']
    result=subprocess.run(cmd,env=os.environ.copy(),check=False)
    report=dest/'PACEMAKER_KEYGEN_LAB04.json'
    if report.is_file():
        r=json.loads(report.read_text())
        if r.get('status')=='DISPOSABLE_LAB04_APK_BUILT':
            log('APK_READY='+str(dest/r['apk']))
            log('APK_SHA256='+r['apkSha256'])
            apk=dest/r['apk']
            if sha(apk.read_bytes())!=r['apkSha256']:raise Hold('FINAL_APK_HASH_MISMATCH')
            for downloads in (H/'storage/downloads',pathlib.Path('/sdcard/Download')):
                if downloads.is_dir() and os.access(downloads,os.W_OK):
                    shared=downloads/('GPOS_KeyGen_LAB04_'+r['apkSha256'][:12]+'.apk')
                    if not shared.exists():shutil.copyfile(apk,shared)
                    if sha(shared.read_bytes())!=r['apkSha256']:raise Hold('DOWNLOAD_APK_HASH_MISMATCH')
                    log('APK_IN_PHONE_DOWNLOADS='+str(shared))
                    break
            log('MY ENGLISH: The Key Generator test APK is baked. It has NOT been installed.')
            return 0
        log('BUILD_BLOCKER='+str(r.get('blocker') or r.get('requiredMissing')))
    raise Hold('NATIVE_BUILD_FAILED: receipt='+str(report)+' exit='+str(result.returncode))
def main():
    key=H/'GPOS/Hands/s8.key'
    if not key.is_file():raise Hold('EXISTING_S8_HANDS_KEY_MISSING')
    secret=key.read_text().strip()
    if len(secret)!=44:raise Hold('EXISTING_S8_HANDS_KEY_INVALID')
    log('receiving exact original ingredients using existing S8 key')
    hdr={'x-gpos-hands-device':DEVICE,'x-gpos-hands-key':secret,'User-Agent':'GPOS-LilBaker-KeyGen/1'}
    payload=get(BASE+'/bundle',cap=350000,headers=hdr)
    manifest=json.loads(payload.decode('utf-8'))
    if manifest.get('parts')!=4:raise Hold('INGREDIENT_PART_COUNT_MISMATCH')
    source={}
    for i in range(4):
        segment=json.loads(get(BASE.replace('gpos-s8-keygen-lilbaker-v1','gpos-s8-keygen-part-'+str(i))+'/bundle',cap=350000,headers=hdr).decode('utf-8'))
        if segment.get('commit')!=COMMIT or segment.get('part')!=i:raise Hold('SOURCE_SEGMENT_WRONG_IDENTITY')
        for k,v in segment['source'].items():
            if k in source:raise Hold('DUPLICATE_SOURCE_PATH')
            source[k]=v
    manifest['source']=source
    count=stage_bundle(manifest)
    log('SOURCE_ORIGINAL_FILES_VERIFIED='+str(count))
    get_deps()
    get_zipalign()
    return do_build()
if __name__=='__main__':
    try:sys.exit(main())
    except (Hold,ValueError,KeyError,urllib.error.URLError,zipfile.BadZipFile,tarfile.TarError,OSError) as e:
        log('HOLD='+str(e));sys.exit(69)
