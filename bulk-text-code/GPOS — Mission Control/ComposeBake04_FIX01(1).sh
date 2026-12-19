#!/data/data/com.termux/files/usr/bin/bash
(
set -euo pipefail
shopt -s nullglob
L="$HOME/GPOS/LilBaker"
S=("$L"/DoorbellStock_v01_*)
B=("$L"/ComposeGradle02_*)
[ "${#S[@]}" -eq 1 ] && [ "${#B[@]}" -eq 1 ]
C=()
for q in "$L/ComposeAndroidStock03_yKnFHA"; do
  if [ -s "$q/admitted.sha256" ] && [ -s "$q/android-offline.log" ] && grep -q '^GPOS_COMPOSE_ANDROID_GRAPH_PASS$' "$q/android-offline.log" && grep -q '^BUILD SUCCESSFUL' "$q/android-offline.log"; then C+=("$q"); fi
done
[ "${#C[@]}" -eq 1 ] || { echo 'HOLD: need unique admitted Android stock'; exit 1; }
Q="${C[0]}"
(cd "$Q"; sha256sum -c admitted.sha256)
cmp "$Q/baseline.xml" "${B[0]}/gradle/verification-metadata.xml"
R=
for f in "$HOME/storage/downloads/Compose02.sh" "$HOME/storage/downloads/GPOS_Compose_Qualification02_Gradle.sh"; do
  if [ -f "$f" ] && printf '%s  %s\n' 2e19c0d3a2bd76b176adb3300615d3cbcca9d297ef285b8cad6071599bb0f0d3 "$f" | sha256sum -c --status; then R="$f"; break; fi
done
[ -n "$R" ] || { echo 'HOLD: original Compose02 recipe not found or hash differs'; exit 1; }
G="${S[0]}/gradle-8.10.2/bin/gradle"
SDK="$L/DoorbellSDK_FIX03_r65g5u84/sdk"
AAPT=$(command -v aapt2)
[ -f "$G" ] && [ -f "$SDK/platforms/android-35/android.jar" ]
export GRADLE_USER_HOME="${S[0]}/gradle-home"
export ANDROID_HOME="$SDK" ANDROID_SDK_ROOT="$SDK"
D=$(mktemp -d "$L/ComposeBake04_XXXXXX")
cd "$D"
mkdir -p gradle src/main/java/com/gpos/composelab
cp "$Q/gradle/verification-metadata.xml" gradle/
for f in settings.gradle build.gradle gradle.properties src/main/AndroidManifest.xml src/main/java/com/gpos/composelab/MainActivity.kt; do
  cmp "$Q/$f" "${B[0]}/$f"
  cp "$Q/$f" "$f"
done
sha256sum -c <<'PINS'
85375e8705c2572d6372abd72c22fdcf32fdb355a981b40d26555eda99f8e5be  settings.gradle
d4e5a638b15607a5cd1bd5e62036bd26e7fbf7297083e4d5b5c72952b37a71c5  build.gradle
7001fc3dab3dbebb33df17daea16b1af17ff5c5aeaa5a88346ac7e066a7e2c3d  src/main/AndroidManifest.xml
d009031e61135e64849d3ce973c524321b5125b71a5aa91b0d1e64ce2706d172  src/main/java/com/gpos/composelab/MainActivity.kt
PINS
cmp gradle.properties <(printf 'org.gradle.jvmargs=-Xmx768m -Dfile.encoding=UTF-8\norg.gradle.daemon=false\norg.gradle.workers.max=1\nkotlin.compiler.execution.strategy=in-process\nandroid.useAndroidX=true\nandroid.aapt2FromMavenOverride=%s\n' "$AAPT")
sed -n '/^# Strict offline build:/,$p' "$R" > finish.sh
[ -s finish.sh ]
bash -n finish.sh
printf 'LAB=%s\n' "$D"
source ./finish.sh
)
