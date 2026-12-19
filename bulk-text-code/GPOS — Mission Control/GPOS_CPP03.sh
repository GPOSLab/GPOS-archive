#!/data/data/com.termux/files/usr/bin/bash
(
set -euo pipefail
shopt -s nullglob
L="$HOME/GPOS/LilBaker"
P=()
for f in "$L"/NativeAndroid02_*/specimen-unsigned.apk; do
  if echo "7ee9af740fe769c4341b5c76a6ffbf3a5b0e4b466714901d474b2e6d058782b4  $f" | sha256sum -c --status; then P+=("$(dirname "$f")"); fi
done
[ "${#P[@]}" -eq 1 ] || { echo 'HOLD prior specimen selection'; exit 1; }
SDK="$HOME/GPOS/LilBaker_KeyGen/sdk/platforms/android-35/android.jar"
F=$(realpath "$(clang++ --target=aarch64-linux-android29 -print-file-name=libc++_shared.so)")
echo "05bef9d3901910c3ff8ab450b03bc8b28383d363a2290f2f7b9aed7331ea6ff7  $F" | sha256sum -c -
echo "4566663c3876e022b4fa4ced8c8697c4ab1688267f090114fd92d027b32e619b  $SDK" | sha256sum -c -
(cd "${P[0]}"; sha256sum -c <<'PINS'
ab79373f3bf67a88c278d30122f2c2591ce5a16bfadc0ab07871ec9bc97f9e41  NativeBridge.java
99a75136cb95357b3ab817ac777fff6e75963f816b2de3dddd1ca6c5eaa7bbae  Check.java
aac1a579f2738cbab4cdbeba4fc863b5f7892d09dab30b5de0549d02b022b8d7  MainActivity.java
8bced3226e99c611c65da22dff41ea78524c56bb2d159d04c4bd4c1ea4626059  AndroidManifest.xml
PINS
)
R=$(command -v llvm-readelf || command -v readelf)
J=$(dirname "$(dirname "$(realpath "$(command -v javac)")")")
H=$(find "$J/include" -name jni_md.h -print -quit)
[ -n "$H" ]
D=$(mktemp -d "$L/NativeAndroid03_XXXXXX")
cd "$D"
echo "LAB=$D"
mkdir classes dex
cp "$F" libc++_shared.so
for f in NativeBridge.java Check.java MainActivity.java AndroidManifest.xml; do
  sed 's/native02/native03/g;s/NATIVE02/NATIVE03/g' "${P[0]}/$f" > "$f"
done
sed -i 's/package="com.gpos.native03">/package="com.gpos.native03" android:versionCode="1" android:versionName="0.1">/' AndroidManifest.xml
cat > engine.cpp <<'EOF'
#include <jni.h>
#include <vector>
#include <string>
#include <stdexcept>
#include <climits>
extern "C" JNIEXPORT jint JNICALL Java_com_gpos_native03_NativeBridge_calculate(JNIEnv*, jclass, jint n) {
    if (n < -1000000 || n > 1000000) return INT_MIN;
    try {
        std::vector<int> v(128,n);
        std::string s=std::to_string(v.at(0));
        if (n<0) throw std::runtime_error(s);
        return 2*std::stoi(s)+1;
    } catch (const std::runtime_error& e) {
        try { return 2*std::stoi(e.what())+1; } catch (...) { return INT_MIN; }
    } catch (...) { return INT_MIN; }
}
EOF
clang++ --target=aarch64-linux-android29 -fno-termux-rpath -std=c++17 \
-fexceptions -frtti -fPIC -O0 -shared -I"$J/include" -I"$(dirname "$H")" \
-Wl,--no-undefined,-soname,libgposnative03.so engine.cpp -o libgposnative03.so
for f in libgposnative03.so libc++_shared.so; do
  "$R" -d "$f" > "$f.dynamic"
done
"$R" -Ws libgposnative03.so > symbols.txt
python3 - <<'PY'
from pathlib import Path
import re,struct
for f in ('libgposnative03.so','libc++_shared.so'):
    b=Path(f).read_bytes(); s=Path(f+'.dynamic').read_text()
    assert b[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<HH',b,16)==(3,183)
    needed=set(re.findall(r'\(NEEDED\).*?\[([^\]]+)\]',s))
    allowed={'libc.so','libm.so','libdl.so'}
    if f.startswith('libgpos'):
        assert 'libc++_shared.so' in needed
        allowed.add('libc++_shared.so')
    assert needed<=allowed and not re.search(r'\((?:RPATH|RUNPATH)\)',s), (f,needed)
    assert re.findall(r'\(SONAME\).*?\[([^\]]+)\]',s)==[f]
    print('LINK_OK',f)
s=Path('symbols.txt').read_text()
assert re.search(r'\bUND\s+__cxa_throw\b',s) and 'Java_com_gpos_native03_NativeBridge_calculate' in s
print('GPOS_CPP_RUNTIME_LINK_PASS')
PY
javac --release 8 -d classes NativeBridge.java
javac --release 8 -cp classes -d . Check.java
LD_LIBRARY_PATH="$D${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" java -cp classes:. Check "$D/libgposnative03.so"
javac --release 8 -cp "$SDK:classes" -d classes MainActivity.java
aapt2 link -I "$SDK" --manifest AndroidManifest.xml -o raw.apk
d8 --release --min-api 29 --lib "$SDK" --output dex classes/com/gpos/native03/*.class
python3 - <<'PY'
import zipfile
from pathlib import Path
with zipfile.ZipFile('raw.apk','a',compression=zipfile.ZIP_DEFLATED) as z:
    for p in sorted(Path('dex').glob('classes*.dex')): z.write(p,p.name)
    for f in ('libgposnative03.so','libc++_shared.so'): z.write(f,'lib/arm64-v8a/'+f)
PY
zipalign -f 4 raw.apk specimen-unsigned.apk
zipalign -c 4 specimen-unsigned.apk
python3 - <<'PY'
import zipfile
from pathlib import Path
with zipfile.ZipFile('specimen-unsigned.apk') as z:
    assert z.testzip() is None and {'classes.dex','AndroidManifest.xml'}<=set(z.namelist())
    for f in ('libgposnative03.so','libc++_shared.so'): assert z.read('lib/arm64-v8a/'+f)==Path(f).read_bytes()
print('GPOS_CPP_RUNTIME_APK_LIBRARIES_MATCH')
PY
aapt2 dump badging specimen-unsigned.apk > badging.txt
grep -F "package: name='com.gpos.native03'" badging.txt
grep -F "launchable-activity: name='com.gpos.native03.MainActivity'" badging.txt
grep -F "native-code: 'arm64-v8a'" badging.txt
sha256sum libgposnative03.so libc++_shared.so specimen-unsigned.apk
echo GPOS_CPP_RUNTIME_APK_PASS
echo "LAB=$D"
)
