(
set -euo pipefail
L="$HOME/GPOS/LilBaker"
P="$L/NativeAndroid03_UpRczx"
Q="$L/ComposeAndroidStock03_yKnFHA"
S=("$L"/DoorbellStock_v01_*)
[ "${#S[@]}" -eq 1 ] && [ -d "${S[0]}" ]
(cd "$Q"; sha256sum -c admitted.sha256 >/dev/null)
echo REGISTER_OK
(cd "$P"; sha256sum -c <<'PINS'
f65ba474c3d8b851457f43ea3aaf17d95744e018d00e152a4b31515c98e50644  libgposnative03.so
05bef9d3901910c3ff8ab450b03bc8b28383d363a2290f2f7b9aed7331ea6ff7  libc++_shared.so
95d08c946877a5b15a02d222746fe058a5ab33c9a2541c0c15e7dd4de4f1800d  NativeBridge.java
e6d2222c75d1e028ae244b429fb796c3295acfa1efc1aeda8b6f6d6fcc2726c3  MainActivity.java
PINS
)
G="${S[0]}/gradle-8.10.2/bin/gradle"
export GRADLE_USER_HOME="${S[0]}/gradle-home"
export ANDROID_HOME="$L/DoorbellSDK_FIX03_r65g5u84/sdk"
export ANDROID_SDK_ROOT="$ANDROID_HOME"
AAPT=$(command -v aapt2)
D=$(mktemp -d "$L/Bundle06B_XXXXXX")
cd "$D"
echo "LAB=$D"
mkdir -p gradle src/main/java/com/gpos/native03 src/main/jniLibs/arm64-v8a
cp "$Q/gradle/verification-metadata.xml" gradle/
cp "$P/NativeBridge.java" "$P/MainActivity.java" src/main/java/com/gpos/native03/
cp "$P/libgposnative03.so" "$P/libc++_shared.so" src/main/jniLibs/arm64-v8a/
echo "rootProject.name = 'GPOSBundle06B'" > settings.gradle
cat > gradle.properties <<EOF
org.gradle.jvmargs=-Xmx768m -Dfile.encoding=UTF-8
org.gradle.daemon=false
org.gradle.workers.max=1
android.useAndroidX=true
android.aapt2FromMavenOverride=$AAPT
EOF
cat > build.gradle <<'EOF'
buildscript {
 repositories { google(); mavenCentral() }
 dependencies { classpath 'com.android.tools.build:gradle:8.7.3' }
}
apply plugin: 'com.android.application'
repositories {
 google { content { includeGroupByRegex('androidx[.].*'); includeGroupByRegex('com[.]android[.].*'); includeGroup('com.android'); includeGroup('com.google.android.material') } }
 mavenCentral { content { excludeGroupByRegex('androidx[.].*'); excludeGroupByRegex('com[.]android[.].*'); excludeGroup('com.android'); excludeGroup('com.google.android.material') } }
}
android {
 namespace 'com.gpos.native03'
 compileSdk 35
 defaultConfig {
  applicationId 'com.gpos.bakery.bundle06b'
  minSdk 29
  targetSdk 35
  versionCode 1
  versionName '0.1'
  ndk { abiFilters 'arm64-v8a' }
 }
 compileOptions { sourceCompatibility JavaVersion.VERSION_1_8; targetCompatibility JavaVersion.VERSION_1_8 }
 packagingOptions { jniLibs { useLegacyPackaging = true; keepDebugSymbols += '**/*.so' } }
 buildTypes { release { minifyEnabled false; signingConfig null } }
}
EOF
cat > src/main/AndroidManifest.xml <<'EOF'
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
 <application android:label="GPOS Bundle Lab">
  <activity android:name="com.gpos.native03.MainActivity" android:exported="true"/>
 </application>
</manifest>
EOF
if ! sh "$G" --offline --dependency-verification=strict --no-daemon --max-workers=1 -Dorg.gradle.native=false --console=plain bundleRelease > bake.log 2>&1; then
 tail -n 20 bake.log
 echo GPOS_06B_BUILD_HOLD
 exit 1
fi
A=(build/outputs/bundle/release/*.aab)
[ "${#A[@]}" -eq 1 ] && [ -f "${A[0]}" ]
cmp gradle/verification-metadata.xml "$Q/gradle/verification-metadata.xml"
(cd "$Q"; sha256sum -c admitted.sha256 >/dev/null)
python -E - "${A[0]}" <<'PY'
import sys,zipfile,hashlib,json,re
from pathlib import Path
p=Path(sys.argv[1]); h=lambda b:hashlib.sha256(b).hexdigest()
libs={'libgposnative03.so':'f65ba474c3d8b851457f43ea3aaf17d95744e018d00e152a4b31515c98e50644','libc++_shared.so':'05bef9d3901910c3ff8ab450b03bc8b28383d363a2290f2f7b9aed7331ea6ff7'}
with zipfile.ZipFile(p) as z:
 n=z.namelist(); assert len(n)==len(set(n)) and z.testzip() is None
 assert {'BundleConfig.pb','base/manifest/AndroidManifest.xml','base/dex/classes.dex'}<=set(n)
 assert not any(re.match(r'META-INF/([^/]+\.(SF|RSA|DSA|EC)|SIG-[^/]+)$',x,re.I) for x in n)
 assert {x for x in n if x.startswith('base/lib/') and x.endswith('.so')}=={'base/lib/arm64-v8a/'+k for k in libs}
 for k,v in libs.items(): assert h(z.read('base/lib/arm64-v8a/'+k))==v,k
r={'result':'PASS','scope':'unsigned AAB structural manufacturing only','aab':str(p),'sha256':h(p.read_bytes()),'log_sha256':h(Path('bake.log').read_bytes()),'register_sha256':h(Path('gradle/verification-metadata.xml').read_bytes()),'bundletool_validation':'NOT_RUN','signing':'NOT_RUN','installation':'NOT_RUN'}
Path('receipt.json').write_text(json.dumps(r,indent=2)+'\n')
print('AAB ZIP / DEX / NATIVE PINS OK')
print('SHA256='+r['sha256'])
print('GPOS_06B_AAB_MANUFACTURING_PASS')
PY
echo "LAB=$D"
)
