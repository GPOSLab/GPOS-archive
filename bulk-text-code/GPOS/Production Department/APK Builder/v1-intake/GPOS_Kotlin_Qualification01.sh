#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
L="$HOME/GPOS/LilBaker"
[ -d "$L" ]
for x in java javac jar curl unzip sha256sum; do command -v "$x" >/dev/null; done
V=2.1.21
N="kotlin-compiler-$V.zip"
PIN=1ba08a8b45da99339a0601134cc037b54cf85e9bc0edbe76dcbd27c2d684a977
S="$L/KotlinStock_$V"
mkdir -p "$S"
# Reuse a matching archive from the existing Bakery, if present.
if [ ! -f "$S/$N" ]; then
  while IFS= read -r -d '' p; do
    if printf '%s  %s\n' "$PIN" "$p" | sha256sum -c --status; then
      cp -n "$p" "$S/$N"
      break
    fi
  done < <(find "$L" -type f -name "$N" -print0)
fi
if [ ! -f "$S/$N" ]; then
  df -Pk "$S" | awk 'NR==2 && $4 < 600000 {exit 1}'
  T=$(mktemp "$S/.download.XXXXXX")
  trap 'rm -f -- "$T"' EXIT
  curl -fL --proto '=https' --proto-redir '=https' --max-time 600 --max-filesize 150000000 "https://github.com/JetBrains/kotlin/releases/download/v$V/$N" -o "$T"
  printf '%s  %s\n' "$PIN" "$T" | sha256sum -c -
  mv -n "$T" "$S/$N"
fi
printf '%s  %s\n' "$PIN" "$S/$N" | sha256sum -c -
D=$(mktemp -d "$L/KotlinLab01_XXXXXX")
unzip -q "$S/$N" -d "$D"
K="$D/kotlinc"
mkdir "$D/classes"
cd "$D"
cat > JavaBase.java <<'JAVA'
public class JavaBase {
    public static int doubleIt(int n) { return n * 2; }
}
JAVA
cat > KotlinSpecimen.kt <<'KOTLIN'
object KotlinSpecimen {
    @JvmStatic fun calculate(n: Int): Int = JavaBase.doubleIt(n) + 1
}
KOTLIN
cat > JavaCheck.java <<'JAVA'
public class JavaCheck {
    public static void main(String[] args) {
        int[] inputs = {0, 20, -3};
        int[] expected = {1, 41, -5};
        for (int i=0; i<inputs.length; i++) {
            if (KotlinSpecimen.calculate(inputs[i]) != expected[i])
                throw new AssertionError("interop case " + i);
        }
        System.out.println("GPOS_KOTLIN_JAVA_INTEROP_PASS 3/3");
    }
}
JAVA
javac --release 8 -d classes JavaBase.java
java -Xmx512m -cp "$K/lib/*" org.jetbrains.kotlin.cli.jvm.K2JVMCompiler -version
java -Xmx512m -cp "$K/lib/*" org.jetbrains.kotlin.cli.jvm.K2JVMCompiler -kotlin-home "$K" -jvm-target 1.8 -classpath classes -d classes KotlinSpecimen.kt
javac --release 8 -cp "classes:$K/lib/kotlin-stdlib.jar" -d classes JavaCheck.java
java -cp "classes:$K/lib/kotlin-stdlib.jar" JavaCheck
printf 'KOTLIN_LAB=%s\nKOTLIN_STOCK=%s\n' "$D" "$S"
