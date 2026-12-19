#!/data/data/com.termux/files/usr/bin/bash
(
set -euo pipefail
shopt -s nullglob
L="$HOME/GPOS/LilBaker"
P="$L/NativeAndroid03_UpRczx"
Q="$L/ComposeAndroidStock03_yKnFHA"
S=("$L"/DoorbellStock_v01_*)
[ "${#S[@]}" -eq 1 ]
(cd "$Q"; sha256sum -c admitted.sha256)
grep -q '^GPOS_COMPOSE_ANDROID_GRAPH_PASS$' "$Q/android-offline.log"
grep -q '^BUILD SUCCESSFUL' "$Q/android-offline.log"
(cd "$P"; sha256sum -c <<'PINS'
f65ba474c3d8b851457f43ea3aaf17d95744e018d00e152a4b31515c98e50644  libgposnative03.so
05bef9d3901910c3ff8ab450b03bc8b28383d363a2290f2f7b9aed7331ea6ff7  libc++_shared.so
dff62565c0f9a77592e56fdbb5e1021b6ae4bdae22d0f0f1ee57789a7c6cf2f9  specimen-unsigned.apk
95d08c946877a5b15a02d222746fe058a5ab33c9a2541c0c15e7dd4de4f1800d  NativeBridge.java
e6d2222c75d1e028ae244b429fb796c3295acfa1efc1aeda8b6f6d6fcc2726c3  MainActivity.java
eb16965888784ccde408e75d24bc7150d5a0e86e3a094ead9872e6cbf7509ef8  AndroidManifest.xml
PINS
)
G="${S[0]}/gradle-8.10.2/bin/gradle"
export GRADLE_USER_HOME="${S[0]}/gradle-home"
export ANDROID_HOME="$L/DoorbellSDK_FIX03_r65g5u84/sdk"
export ANDROID_SDK_ROOT="$ANDROID_HOME"
AAPT=$(command -v aapt2)
D=$(mktemp -d "$L/NativeGradle04_XXXXXX")
cd "$D"
echo "LAB=$D"
mkdir -p gradle src/main/java/com/gpos/native03 src/main/jniLibs/arm64-v8a
cp "$Q/gradle/verification-metadata.xml" gradle/
cp "$P/NativeBridge.java" "$P/MainActivity.java" src/main/java/com/gpos/native03/
cp "$P/libgposnative03.so" "$P/libc++_shared.so" src/main/jniLibs/arm64-v8a/
cat > settings.gradle <<'EOF'
rootProject.name = 'GPOSNativeGradle04'
EOF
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
        applicationId 'com.gpos.native03.gradle04'
        minSdk 29
        targetSdk 35
        versionCode 1
        versionName '0.1'
        ndk { abiFilters 'arm64-v8a' }
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_1_8
        targetCompatibility JavaVersion.VERSION_1_8
    }
    packagingOptions {
        jniLibs {
            useLegacyPackaging = true
            keepDebugSymbols += '**/*.so'
        }
    }
    buildTypes { release { minifyEnabled false; signingConfig null } }
}
EOF
cat > src/main/AndroidManifest.xml <<'EOF'
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
 <application android:label="GPOS Native Gradle Lab">
  <activity android:name="com.gpos.native03.MainActivity" android:exported="true">
   <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
  </activity>
 </application>
</manifest>
EOF
sh "$G" --offline --dependency-verification=strict --no-daemon --max-workers=1 -Dorg.gradle.native=false assembleRelease 2>&1 | tee bake.log
A=(build/outputs/apk/release/*-unsigned.apk)
[ "${#A[@]}" -eq 1 ]
python3 - "${A[0]}" <<'PY'
import hashlib,sys,zipfile
pins={'libgposnative03.so':'f65ba474c3d8b851457f43ea3aaf17d95744e018d00e152a4b31515c98e50644','libc++_shared.so':'05bef9d3901910c3ff8ab450b03bc8b28383d363a2290f2f7b9aed7331ea6ff7'}
with zipfile.ZipFile(sys.argv[1]) as z:
    assert z.testzip() is None
    assert {'classes.dex','AndroidManifest.xml'} <= set(z.namelist())
    libs=[n for n in z.namelist() if n.startswith('lib/') and n.endswith('.so')]
    assert sorted(libs)==sorted('lib/arm64-v8a/'+f for f in pins),libs
    for f,h in pins.items():
        assert hashlib.sha256(z.read('lib/arm64-v8a/'+f)).hexdigest()==h,f
print('GPOS_GRADLE_NATIVE_LIBRARIES_MATCH')
PY
"$AAPT" dump badging "${A[0]}" > badging.txt
grep -F "package: name='com.gpos.native03.gradle04'" badging.txt
grep -F "launchable-activity: name='com.gpos.native03.MainActivity'" badging.txt
grep -F "native-code: 'arm64-v8a'" badging.txt
cmp gradle/verification-metadata.xml "$Q/gradle/verification-metadata.xml"
sha256sum "${A[0]}"
echo GPOS_NATIVE_GRADLE_PACKAGING_PASS
echo "LAB=$D"
)
