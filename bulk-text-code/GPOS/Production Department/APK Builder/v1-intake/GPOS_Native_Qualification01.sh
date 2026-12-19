#!/data/data/com.termux/files/usr/bin/bash
(
set -euo pipefail
missing=()
for t in clang clang++ cmake ninja java javac python3; do
  if ! command -v "$t" >/dev/null; then missing+=("$t"); fi
done
if [ "${#missing[@]}" -ne 0 ]; then
  printf 'HOLD MISSING_TOOLS: %s\n' "${missing[*]}"
  exit 1
fi
JDK=$(dirname "$(dirname "$(realpath "$(command -v javac)")")")
H=$(find "$JDK/include" -name jni_md.h -print -quit)
[ -f "$JDK/include/jni.h" ] && [ -n "$H" ] || { echo 'HOLD JNI headers missing'; exit 1; }
D=$(mktemp -d "$HOME/GPOS/LilBaker/NativeLab01_XXXXXX")
cd "$D"
echo "LAB=$D"
clang --version | head -n 2
cmake --version | head -n 1
ninja --version
cat > core.c <<'EOF'
int twice(int n) { return n * 2; }
EOF
cat > engine.cpp <<'EOF'
#include <array>
extern "C" int twice(int);
extern "C" int calculate(int n) {
    const std::array<int,2> values{twice(n),1};
    return values[0]+values[1];
}
EOF
cat > check.cpp <<'EOF'
#include <cstdio>
extern "C" int calculate(int);
int main() {
    if (calculate(0)!=1 || calculate(20)!=41 || calculate(-3)!=-5) return 1;
    std::puts("GPOS_C_CPP_PASS 3/3");
}
EOF
cat > NativeCheck.java <<'EOF'
public class NativeCheck {
    static native int calculate(int n);
    public static void main(String[] args) {
        System.load(args[0]);
        if (calculate(0)!=1 || calculate(20)!=41 || calculate(-3)!=-5)
            throw new AssertionError("JNI mismatch");
        System.out.println("GPOS_JNI_JVM_PASS 3/3");
    }
}
EOF
javac -h . NativeCheck.java
cat > bridge.cpp <<'EOF'
#include "NativeCheck.h"
extern "C" int calculate(int);
JNIEXPORT jint JNICALL Java_NativeCheck_calculate(JNIEnv*, jclass, jint n) {
    return calculate(n);
}
EOF
cat > CMakeLists.txt <<'EOF'
cmake_minimum_required(VERSION 3.16)
project(GPOSNativeLab LANGUAGES C CXX)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
add_library(core STATIC core.c engine.cpp)
set_target_properties(core PROPERTIES POSITION_INDEPENDENT_CODE ON)
add_executable(check check.cpp)
target_link_libraries(check PRIVATE core)
add_library(gposnative SHARED bridge.cpp)
target_include_directories(gposnative PRIVATE "${JDK_INCLUDE}" "${JDK_MD}" "${CMAKE_CURRENT_SOURCE_DIR}")
target_link_libraries(gposnative PRIVATE core)
EOF
cmake -S . -B build -G Ninja -DCMAKE_C_COMPILER="$(command -v clang)" -DCMAKE_CXX_COMPILER="$(command -v clang++)" -DJDK_INCLUDE="$JDK/include" -DJDK_MD="$(dirname "$H")"
cmake --build build --parallel 1
./build/check
java -cp . NativeCheck "$D/build/libgposnative.so"
python3 - <<'PY'
import platform, struct
from pathlib import Path
b=Path('build/libgposnative.so').read_bytes()
assert b[:6]==b'\x7fELF\x02\x01'
kind,machine=struct.unpack_from('<HH',b,16)
assert kind==3
expected={'aarch64':183,'arm64':183,'x86_64':62}.get(platform.machine())
assert expected is not None and machine==expected
print('NATIVE_ELF_MACHINE='+str(machine))
PY
sha256sum build/libgposnative.so
if command -v getprop >/dev/null; then
  echo "ANDROID_ABI=$(getprop ro.product.cpu.abi)"
  echo "ANDROID_API=$(getprop ro.build.version.sdk)"
fi
echo 'GPOS_NATIVE_TOOLCHAIN01_PASS'
)
