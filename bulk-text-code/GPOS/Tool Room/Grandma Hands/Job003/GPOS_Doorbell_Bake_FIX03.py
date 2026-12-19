#!/usr/bin/env python3
"""Job003: repair Gradle build-tools admission, preserve all prior source/stock.
Hybrid shelf: official 34.0.0 support files + existing native Termux tools.
Unused incompatible desktop executables are non-executable, never emulated.
No signing, install, permission change or wake activation.
"""
import hashlib, json, os, pathlib, runpy, shutil, stat, subprocess, sys, tempfile, zipfile
P=pathlib.Path
FIX02='3356836e-60ca-4036-8b83-933422397eae--GPOS_Doorbell_Bake_FIX02.py'
FIX02_PIN='e8b625042b2b01b5d4040f36c9c3de10eb78f47aeca5f5c293f99d1aa1bb0f34'
BT_SHA='e858c4b60069d0431051b225d384413b1643e1289b00a4825aed347f25bd510f'
PLAT_SHA='0988cacad01b38a18a47bac14a0695f246bc76c1b06c0eeb8eb0dc825ab0c8e0'
URL='https://dl.google.com/android/repository/build-tools_r34-linux.zip'

def require(ok,msg):
 if not ok:raise ValueError(msg)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def regular(p):return p.is_file() and not p.is_symlink()
def pinned(p,pin):return regular(p) and sha(p)==pin
def elf_machine(p):
 with p.open('rb') as f:b=f.read(20)
 if b[:4]!=b'\x7fELF':return None
 require(len(b)>=20 and b[5] in (1,2),'ELF header')
 return int.from_bytes(b[18:20], 'little' if b[5]==1 else 'big')

def extract_tools(archive,dest):
 require(pinned(archive,BT_SHA),'build tools archive SHA256')
 dest.mkdir(parents=True,exist_ok=False)
 with zipfile.ZipFile(archive) as z:
  items=z.infolist();require(0<len(items)<10000 and sum(i.file_size for i in items)<600*1024**2,'archive bounds')
  roots={i.filename.split('/')[0] for i in items};require(len(roots)==1,'archive root')
  seen=set()
  for i in items:
   parts=i.filename.rstrip('/').split('/')
   require(all(x not in ('','.','..') for x in parts) and '\\' not in i.filename,'unsafe archive path')
   mode=i.external_attr>>16;require(stat.S_IFMT(mode) in (0,stat.S_IFREG,stat.S_IFDIR),'special file')
   if len(parts)==1:require(i.is_dir(),'unexpected archive root');continue
   rel='/'.join(parts[1:]);require(rel not in seen,'duplicate path');seen.add(rel);p=dest.joinpath(*parts[1:])
   if i.is_dir():p.mkdir(parents=True,exist_ok=True);continue
   p.parent.mkdir(parents=True,exist_ok=True)
   with z.open(i) as inp,p.open('xb') as out:shutil.copyfileobj(inp,out)
   p.chmod(0o700 if mode&0o111 else 0o600)
 require(regular(dest/'source.properties') and any(l.replace(' ','')=='Pkg.Revision=34.0.0' for l in (dest/'source.properties').read_text().splitlines()),'official revision')
 require(regular(dest/'core-lambda-stubs.jar'),'lambda stubs missing')
 with zipfile.ZipFile(dest/'core-lambda-stubs.jar') as z:require(z.testzip() is None,'lambda stubs CRC')

def adapt(dest,prefix):
 # Use existing Termux-native tools only. All foreign ELF files lose execute permissions.
 report={'native':{},'desktop_disabled':[]}
 for p in sorted(dest.rglob('*')):
  if regular(p) and elf_machine(p) not in (None,183):
   p.chmod(0o600);report['desktop_disabled'].append(str(p.relative_to(dest)))
 for name in ('aapt2','aapt','aidl','zipalign','dexdump','split-select'):
  p=dest/name;native=prefix/'bin'/name
  if not p.is_file() or not native.is_file():continue
  actual=native.resolve()
  require(actual.is_relative_to(prefix.resolve()),'native tool outside Termux prefix: '+name)
  if elf_machine(actual)!=183 or not os.access(actual,os.X_OK):continue
  p.unlink();p.symlink_to(native);report['native'][name]={'path':str(native),'sha256':sha(actual)}
 require('aapt2' in report['native'],'existing native ARM64 aapt2 unavailable')
 # These are genuine SDK files; do not manufacture missing tools or pretend
 # non-executable desktop tools are usable. This Java-only unsigned build
 # uses the native aapt2 override; if another native tool is called it HOLDs.
 require(all((dest/n).is_file() for n in ('aapt','aapt2','aidl','zipalign','dexdump','split-select')),'incomplete official SDK build-tools inventory')
 return report

def main():
 require(sys.argv[1:]==['--supply-and-compile'],'explicit --supply-and-compile required')
 prefix=P(os.environ.get('PREFIX','/invalid'));require(str(prefix).endswith('/com.termux/files/usr') and os.uname().machine=='aarch64','S9 Termux required')
 home=P.home();inbox=home/'GPOS/Hands/Inbox';f2=inbox/FIX02
 require(pinned(f2,FIX02_PIN),'FIX02 source pin');fix=runpy.run_path(str(f2),run_name='validation_only')
 orig=inbox/fix['ORIG'];require(pinned(orig,fix['ORIG_SHA']),'original bake source pin')
 base=home/'GPOS/LilBaker';require(base.is_dir() and not base.is_symlink(),'existing Bakery path')
 oldroots=[p for p in base.glob('DoorbellSDK35_FIX02_*') if p.is_dir() and not p.is_symlink() and pinned(p/fix['ARCHIVE'],PLAT_SHA)]
 require(len(oldroots)==1,'expected one exact verified SDK35 archive from FIX02')
 require(shutil.disk_usage(base).free>=3*1024**3,'less than 3 GiB free')
 os.umask(0o077);root=P(tempfile.mkdtemp(prefix='DoorbellSDK_FIX03_',dir=base));sdk=root/'sdk';sdk.mkdir()
 fix['extract_platform'](oldroots[0]/fix['ARCHIVE'],sdk)
 print('REUSE_SDK35_ARCHIVE_PASS',flush=True)
 archive=root/'build-tools_r34-linux.zip'
 stock=[p for d in (base,oldroots[0],*base.glob('DoorbellSDK_FIX03_*')) for p in [d/archive.name] if p!=archive and pinned(p,BT_SHA)]
 if stock:shutil.copyfile(stock[0],archive);print('BUILD_TOOLS_ARCHIVE_REUSED',flush=True)
 else:subprocess.run(['curl','--noproxy','*','--proto','=https','--proto-redir','=https','-fL','--max-time','900','--max-filesize',str(100*1024**2),'-o',str(archive),URL],check=True)
 dest=sdk/'build-tools/34.0.0';extract_tools(archive,dest);report=adapt(dest,prefix)
 (root/'toolchain.json').write_text(json.dumps({'archive_sha256':sha(archive),**report},indent=2)+'\n')
 print('BUILD_TOOLS_34_SUPPORT_FILES_PASS',flush=True);print('NATIVE_TOOLS='+','.join(report['native']),flush=True)
 print('DESKTOP_EXECUTABLES_DISABLED='+str(len(report['desktop_disabled'])),flush=True)
 print('FIX03_SDK_HOME='+str(sdk),flush=True)
 source=orig.read_text();anchor=fix['ANCHOR'];replacement=fix['REPLACEMENT'];require(source.count(anchor)==1,'original SDK anchor')
 patched=source.replace(anchor,replacement);require(patched.replace(replacement,anchor)==source,'reversible SDK adaptation')
 ns={'__name__':'validation_only','FIX02_SDK':sdk};exec(compile(patched,str(orig),'exec'),ns)
 sys.argv=[str(orig),'--compile'];ns['main']()
if __name__=='__main__':
 try:main()
 except Exception as e:print('GPOS_DOORBELL_FIX03_HOLD: '+str(e),file=sys.stderr);sys.exit(45)
