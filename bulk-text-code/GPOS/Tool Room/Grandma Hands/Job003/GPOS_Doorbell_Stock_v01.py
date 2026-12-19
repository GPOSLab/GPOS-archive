#!/usr/bin/env python3
"""GPOS Lil Baker: isolated Doorbell dependency acquisition, not an APK build."""
import hashlib, json, os, pathlib, shutil, subprocess, sys, tempfile, zipfile
P=pathlib.Path
GRADLE='8.10.2'
DIST_SHA='31c55713e40233a8303827ceb42ca48a47267a0ad4bab9177123121e71524c26'
AGP='8.7.3'
FCM='25.0.1'
WORK='2.10.1'
SETTINGS="""pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }
dependencyResolutionManagement { repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS); repositories { google(); mavenCentral() } }
rootProject.name = 'GPOSDoorbellStock'
"""
BUILD="""plugins { id 'com.android.application' version '%s' }
android {
 namespace 'com.gpos.wake.stock'
 compileSdk 35
 defaultConfig { minSdk 29; targetSdk 35 }
}
dependencies {
 implementation 'com.google.firebase:firebase-messaging:%s'
 implementation 'androidx.work:work-runtime:%s'
}
dependencyLocking { lockAllConfigurations() }
tasks.register('stockDoorbell') {
 doLast {
  def c = configurations.getByName('releaseRuntimeClasspath')
  def out = file('stock'); out.mkdirs()
  def rows = []
  c.incoming.artifacts.artifacts.each { a ->
   def f = a.file
   if (!f.isFile() || !(f.name.endsWith('.aar') || f.name.endsWith('.jar'))) throw new GradleException('Unexpected artifact: '+f.name)
   def h = java.security.MessageDigest.getInstance('SHA-256').digest(f.bytes).encodeHex().toString()
   def dest = new File(out,h+'--'+f.name)
   if (!dest.exists()) java.nio.file.Files.copy(f.toPath(),dest.toPath())
   rows.add([component:a.id.componentIdentifier.displayName, file:dest.name, bytes:f.length(), sha256:h])
  }
  rows.sort { it.component+' '+it.file }
  file('stock.json').text=groovy.json.JsonOutput.prettyPrint(groovy.json.JsonOutput.toJson(rows))+'\\n'
 }
}
"""%(AGP,FCM,WORK)
def sha(p):
 with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def run(args,**kw): subprocess.run(args,check=True,**kw)
def validate(root):
 rows=json.loads((root/'stock.json').read_text()); names=set(); deps=set()
 if not isinstance(rows,list) or not rows: raise ValueError('empty stock')
 for x in rows:
  n=x['file']; p=root/'stock'/n
  if P(n).name!=n or p.is_symlink() or not p.is_file() or p.stat().st_size!=x['bytes'] or sha(p)!=x['sha256']: raise ValueError('stock integrity')
  if n in names: raise ValueError('duplicate artifact')
  names.add(n);deps.add(x['component'])
  with zipfile.ZipFile(p) as z:
   if z.testzip(): raise ValueError('archive CRC')
   if p.suffix=='.aar':
    if 'AndroidManifest.xml' not in z.namelist(): raise ValueError('AAR manifest missing')
    metadata='META-INF/com/android/build/gradle/aar-metadata.properties'
    if metadata in z.namelist():
     for line in z.read(metadata).decode().splitlines():
      if line.startswith('minCompileSdk=') and int(line.split('=',1)[1])>35: raise ValueError('SDK35 incompatibility: '+n)
 for wanted in (f'com.google.firebase:firebase-messaging:{FCM}',f'androidx.work:work-runtime:{WORK}'):
  if wanted not in deps: raise ValueError('root not resolved exactly: '+wanted)
 return len(rows)
def main():
 if sys.argv[1:]!=['--supply']: raise SystemExit('HOLD: explicit --supply required')
 home=P.home(); base=home/'GPOS/LilBaker'; sdk=home/'GPOS/LilBaker_KeyGen/sdk'
 if not base.is_dir() or base.is_symlink() or not (sdk/'platforms/android-35/android.jar').is_file(): raise SystemExit('HOLD: existing Bakery path unavailable')
 if not os.environ.get('PREFIX','').endswith('/com.termux/files/usr') or os.uname().machine!='aarch64': raise SystemExit('HOLD: S9 Termux host required')
 if shutil.disk_usage(base).free<2*1024**3: raise SystemExit('HOLD: less than 2 GiB available')
 aapt=shutil.which('aapt2'); java=shutil.which('java'); curl=shutil.which('curl')
 if not all((aapt,java,curl)): raise SystemExit('HOLD: existing executable unavailable')
 os.umask(0o077); root=P(tempfile.mkdtemp(prefix='DoorbellStock_v01_',dir=base)); print('STOCK_HOME='+str(root),flush=True)
 archive=root/'gradle-bin.zip'; run([curl,'--proto','=https','--proto-redir','=https','-fL','--max-time','900','--retry','1','-o',str(archive),f'https://downloads.gradle.org/distributions/gradle-{GRADLE}-bin.zip'])
 if sha(archive)!=DIST_SHA: raise SystemExit('HOLD: Gradle distribution fingerprint mismatch')
 with zipfile.ZipFile(archive) as z:
  if z.testzip(): raise SystemExit('HOLD: distribution CRC')
  z.extractall(root)
 launcher=root/f'gradle-{GRADLE}/bin/gradle';launcher.chmod(0o700)
 (root/'settings.gradle').write_text(SETTINGS);(root/'build.gradle').write_text(BUILD)
 (root/'gradle.properties').write_text(f'android.useAndroidX=true\nandroid.builder.sdkDownload=false\nandroid.aapt2FromMavenOverride={aapt}\norg.gradle.jvmargs=-Xmx768m -Dfile.encoding=UTF-8\norg.gradle.daemon=false\norg.gradle.vfs.watch=false\n')
 (root/'local.properties').write_text('sdk.dir='+str(sdk)+'\n')
 env=dict(os.environ,GRADLE_USER_HOME=str(root/'gradle-home'),ANDROID_HOME=str(sdk),ANDROID_SDK_ROOT=str(sdk))
 run(['sh',str(launcher),'--no-daemon','--max-workers=1','-Dorg.gradle.native=false','--write-locks','--write-verification-metadata','sha256','stockDoorbell'],cwd=root,env=env)
 n=validate(root)
 if not (root/'gradle.lockfile').is_file() or not (root/'gradle/verification-metadata.xml').is_file(): raise SystemExit('HOLD: dependency lock/verification record absent')
 print(f'GPOS_DOORBELL_STOCK_PASS artifacts={n}',flush=True)
 print('No APK built; no app installed; no wake activated.',flush=True)
if __name__=='__main__':main()
