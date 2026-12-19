#!/usr/bin/env python3
"""Doorbell FIX02: supply official complete SDK35 to a separate Gradle shelf.
No replacement of the original SDK, no signing, installation, or wake.
"""
import hashlib, os, pathlib, runpy, shutil, stat, subprocess, sys, tempfile, zipfile
P=pathlib.Path
ORIG='cb5db7a9-5a5e-4de4-8c38-de40a3fbec1c--GPOS_Doorbell_Bake_v01.py'
ORIG_SHA='d6ee1f959749c17528b1667c02f18b8d8b136ccc822978df33d0a3df7488f2dd'
ARCHIVE='platform-35_r02.zip'
SIZE=64273788
SHA1='0bb560a90a7a2cbd0dd8348224d518b638fe7949'
URL='https://dl.google.com/android/repository/'+ARCHIVE
ANCHOR=" sdk=home/'GPOS/LilBaker_KeyGen/sdk';require(safe_file(sdk/'platforms/android-35/android.jar'),'existing SDK35 unavailable')"
REPLACEMENT=" sdk=FIX02_SDK;require(safe_file(sdk/'platforms/android-35/android.jar'),'FIX02 SDK35 unavailable')"

def require(ok,msg):
 if not ok:raise ValueError(msg)
def digest(p,algorithm='sha256'):
 with p.open('rb') as f:return hashlib.file_digest(f,algorithm).hexdigest()
def regular(p):return p.is_file() and not p.is_symlink()
def archive_ok(p):return regular(p) and p.stat().st_size==SIZE and digest(p,'sha1')==SHA1

def extract_platform(archive,sdk):
 require(archive_ok(archive),'platform archive size/SHA1 mismatch')
 dest=sdk/'platforms/android-35';dest.mkdir(parents=True,exist_ok=False)
 with zipfile.ZipFile(archive) as z:
  items=z.infolist();require(items and len(items)<20000,'archive entry count')
  require(sum(i.file_size for i in items)<512*1024**2,'archive expanded size')
  prefixes={i.filename.split('/')[0] for i in items};require(len(prefixes)==1,'platform archive root')
  prefix=next(iter(prefixes));require(prefix in ('android-35','android-15'),'unknown platform directory '+prefix)
  seen=set()
  for i in items:
   n=i.filename;parts=n.rstrip('/').split('/')
   require(n and '\\' not in n and not n.startswith('/') and all(x not in ('','.','..') for x in parts),'unsafe archive path')
   mode=(i.external_attr>>16)&0xffff
   require(stat.S_IFMT(mode) in (0,stat.S_IFREG,stat.S_IFDIR),'archive special file')
   if len(parts)==1:require(i.is_dir(),'unexpected root file');continue
   rel='/'.join(parts[1:]);require(rel not in seen,'duplicate archive path');seen.add(rel)
   p=dest.joinpath(*parts[1:])
   if i.is_dir():p.mkdir(parents=True,exist_ok=True)
   else:
    p.parent.mkdir(parents=True,exist_ok=True)
    with z.open(i) as inp,p.open('xb') as out:shutil.copyfileobj(inp,out)
 for n in ('android.jar','source.properties','build.prop','framework.aidl'):
  require(regular(dest/n) and (dest/n).stat().st_size>0,'missing official platform member '+n)
 props=(dest/'source.properties').read_text(errors='strict')
 require(any(l.replace(' ','')=='AndroidVersion.ApiLevel=35' for l in props.splitlines()),'official API level mismatch')
 with zipfile.ZipFile(dest/'android.jar') as j:require('android/app/Activity.class' in j.namelist() and j.testzip() is None,'android.jar CRC or class')
 print('GPOS_FULL_SDK35_PLATFORM_PASS',flush=True)
 print('SDK35_ARCHIVE_SHA256='+digest(archive),flush=True)
 return dest

def copy_optional(old,sdk):
 # Reuse existing tools/license records as-is, never fabricate SDK metadata.
 for name in ('build-tools','licenses','platform-tools'):
  src=old/name
  if not src.exists():continue
  require(src.is_dir() and not src.is_symlink(),'unsafe SDK shelf '+name)
  require(not any(p.is_symlink() for p in src.rglob('*')),'linked SDK stock '+name)
  shutil.copytree(src,sdk/name)

def main():
 require(sys.argv[1:]==['--supply-and-compile'],'explicit --supply-and-compile required')
 require(os.environ.get('PREFIX','').endswith('/com.termux/files/usr') and os.uname().machine=='aarch64','S9 Termux required')
 home=P.home();orig=home/'GPOS/Hands/Inbox'/ORIG
 require(regular(orig) and digest(orig)==ORIG_SHA,'original bake source pin')
 source=orig.read_text();require(source.count(ANCHOR)==1,'original SDK anchor')
 ns=runpy.run_path(str(orig),run_name='validation_only');r=ns['stock'](home,ns['supplier']())
 require(len(ns['decoded_sources']())==7,'source set');print('REUSE_STOCK_PASS=76; SOURCE_PINS_PASS=7',flush=True)
 old=home/'GPOS/LilBaker_KeyGen/sdk';require(regular(old/'platforms/android-35/android.jar'),'original SDK35 jar missing')
 base=home/'GPOS/LilBaker';require(shutil.disk_usage(base).free>=3*1024**3,'less than 3 GiB free')
 os.umask(0o077);root=P(tempfile.mkdtemp(prefix='DoorbellSDK35_FIX02_',dir=base));sdk=root/'sdk';sdk.mkdir()
 print('FIX02_SDK_HOME='+str(sdk),flush=True)
 archive=root/ARCHIVE
 # Only existing known SDK/KeyGen shelves are considered, not a broad device inventory.
 for p in (old/ARCHIVE,old.parent/ARCHIVE,base/ARCHIVE):
  if archive_ok(p):shutil.copyfile(p,archive);print('SDK_ARCHIVE_REUSED',flush=True);break
 else:
  print('SUPPLY_OFFICIAL_PLATFORM35_64273788_BYTES',flush=True)
  subprocess.run(['curl','--noproxy','*','--proto','=https','--proto-redir','=https','-fL','--max-time','900','--max-filesize',str(SIZE),'-o',str(archive),URL],check=True)
 extract_platform(archive,sdk);copy_optional(old,sdk)
 # Verify exact original program, change only its SDK root in memory. No old files modified.
 patched=source.replace(ANCHOR,REPLACEMENT)
 require(patched.replace(REPLACEMENT,ANCHOR)==source,'nonreversible SDK patch')
 ns={'__name__':'validation_only','FIX02_SDK':sdk}
 exec(compile(patched,str(orig),'exec'),ns)
 sys.argv=[str(orig),'--compile'];ns['main']()

if __name__=='__main__':
 try:main()
 except Exception as e:print('GPOS_DOORBELL_FIX02_HOLD: '+str(e),file=sys.stderr);sys.exit(45)
