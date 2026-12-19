#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
L="$HOME/GPOS/LilBaker"
shopt -s nullglob
S=("$L"/DoorbellStock_v01_*)
B=("$L"/DoorbellCompile_v01_eq8*)
P=("$L"/KotlinAndroid02_*)
[ "${#S[@]}" -eq 1 ] && [ "${#B[@]}" -eq 1 ] && [ "${#P[@]}" -eq 1 ]
# Select only a completed, hash-checked stock lab; ambiguity must HOLD.
Q=()
for q in "$L"/KotlinGradle03_*; do
  if [ -s "$q/admitted.sha256" ] && [ -s "$q/stock-offline.log" ] && grep -q '^BUILD SUCCESSFUL' "$q/stock-offline.log" && grep -q '^KOTLIN_STOCK_RESOLVED=' "$q/stock-offline.log"; then
    Q+=("$q")
  fi
done
if [ "${#Q[@]}" -ne 1 ]; then echo 'HOLD: need exactly one successful Kotlin03 stock lab'; exit 1; fi
(cd "${Q[0]}"; sha256sum -c admitted.sha256)
cmp "${Q[0]}/baseline.xml" "${B[0]}/gradle/verification-metadata.xml"
# Keep original specimen and verification records untouched.
printf '%s  %s\n' 9435cded864d57234fd0787b1f53c7be6570a82e643a7233b215ae692120fd63 "${P[0]}/JavaBase.java" | sha256sum -c -
printf '%s  %s\n' e7cb894be220b3560333215111cc9ec8c65adddfebb8bb0b5ee72d6b39b78a2d "${P[0]}/MainActivity.kt" | sha256sum -c -
printf '%s  %s\n' 068bf731639261ff963dd9ca330718d3316bafd8e51df893312fbb2539a285a4 "${P[0]}/specimen-unsigned.apk" | sha256sum -c -
G="${S[0]}/gradle-8.10.2/bin/gradle"
SDK="$L/DoorbellSDK_FIX03_r65g5u84/sdk"
[ -f "$G" ] && [ -f "$SDK/platforms/android-35/android.jar" ]
AAPT=$(command -v aapt2)
export GRADLE_USER_HOME="${S[0]}/gradle-home"
export ANDROID_HOME="$SDK" ANDROID_SDK_ROOT="$SDK"
D=$(mktemp -d "$L/KotlinGradle04_XXXXXX")
cd "$D"
printf 'LAB=%s\n' "$D"
mkdir -p gradle src/main/java/com/gpos/kotlinlab
cp "${Q[0]}/gradle/verification-metadata.xml" gradle/
cp "${P[0]}/JavaBase.java" "${P[0]}/MainActivity.kt" src/main/java/com/gpos/kotlinlab/
# New isolated package; original Java/Kotlin namespace unchanged.
cat > src/main/AndroidManifest.xml <<'EOF'
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
 <application android:label="GPOS Kotlin Gradle Lab">
  <activity android:name="com.gpos.kotlinlab.MainActivity" android:exported="true">
   <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
  </activity>
 </application>
</manifest>
EOF
cat > settings.gradle <<'EOF'
rootProject.name = 'GPOSKotlinGradle04'
EOF
cat > gradle.properties <<EOF
org.gradle.jvmargs=-Xmx768m -Dfile.encoding=UTF-8
org.gradle.daemon=false
org.gradle.workers.max=1
kotlin.compiler.execution.strategy=in-process
android.useAndroidX=true
android.aapt2FromMavenOverride=$AAPT
EOF
cat > build.gradle <<'EOF'
buildscript {
    repositories { google(); mavenCentral() }
    dependencies {
        classpath 'com.android.tools.build:gradle:8.7.3'
        classpath 'org.jetbrains.kotlin:kotlin-gradle-plugin:2.1.21'
    }
}
apply plugin: 'com.android.application'
apply plugin: 'org.jetbrains.kotlin.android'
repositories { google(); mavenCentral() }
android {
    namespace 'com.gpos.kotlinlab'
    compileSdk 35
    defaultConfig {
        applicationId 'com.gpos.kotlinlab.gradle04'
        minSdk 29
        targetSdk 35
        versionCode 1
        versionName '0.1'
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_1_8
        targetCompatibility JavaVersion.VERSION_1_8
    }
    kotlinOptions { jvmTarget = '1.8' }
    buildTypes { release { minifyEnabled false; signingConfig null } }
}
dependencies { implementation 'org.jetbrains.kotlin:kotlin-stdlib:2.1.21' }
EOF
# No downloads, no verification relaxation, no signing or install.
sh "$G" --offline --dependency-verification=strict --no-daemon --max-workers=1 -Dorg.gradle.native=false assembleRelease 2>&1 | tee bake.log
A=(build/outputs/apk/release/*-unsigned.apk)
[ "${#A[@]}" -eq 1 ]
python3 - "${A[0]}" <<'PY'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
    assert z.testzip() is None
    assert 'AndroidManifest.xml' in z.namelist() and 'classes.dex' in z.namelist()
    assert any(b'Lcom/gpos/kotlinlab/MainActivity;' in z.read(n) for n in z.namelist() if n.startswith('classes') and n.endswith('.dex'))
PY
"$AAPT" dump badging "${A[0]}" > badging.txt
grep -F "package: name='com.gpos.kotlinlab.gradle04'" badging.txt
grep -F "launchable-activity: name='com.gpos.kotlinlab.MainActivity'" badging.txt
grep -E 'Task :compileReleaseKotlin( |$)' bake.log
cmp gradle/verification-metadata.xml "${Q[0]}/gradle/verification-metadata.xml"
ls -lh "${A[0]}"
sha256sum "${A[0]}"
printf 'GPOS_KOTLIN_GRADLE_APK_PASS\nLAB=%s\n' "$D"
