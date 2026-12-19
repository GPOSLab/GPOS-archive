#!/data/data/com.termux/files/usr/bin/bash
# GPOS Calculator v1 -- native S9 unsigned Lil Baker test bake, Nov 19, 2026.
# Existing S9 AAPT2 -> Java21 --release8 -> D8 -> jar -> native zipalign.
# Owner GO: source + unsigned bake only. No signing, installation or release.
set -euo pipefail
umask 077
hold(){ printf 'GPOS_CALC_HOLD=%s\n' "$1" >&2; exit 69; }
[ "$(getprop ro.product.model)" = "SM-G960W" ] || hold 'WRONG_PHONE'
[ "$(getprop ro.build.version.sdk)" = "29" ] || hold 'WRONG_ANDROID_API'
API="$HOME/GPOS/LilBaker_KeyGen/sdk/platforms/android-35/android.jar"
[ -s "$API" ] && [ ! -L "$API" ] || hold 'SDK35_JAR_NOT_AVAILABLE'
printf '%s  %s\n' '4566663c3876e022b4fa4ced8c8697c4ab1688267f090114fd92d027b32e619b' "$API" | sha256sum -c - >/dev/null || hold 'SDK35_JAR_CHANGED'
for t in aapt2 javac d8 jar zipalign unzip sha256sum python3; do command -v "$t" >/dev/null || hold "MISSING_$t"; done
ROOT="$HOME/GPOS/LilBaker"
[ -d "$ROOT" ] && [ ! -L "$ROOT" ] || hold 'LILBAKER_ROOT_UNSAFE_OR_MISSING'
W="$(mktemp -d "$ROOT/Calculator_v1_TEST_XXXXXXXX")" || hold 'SCRATCH_CREATE_FAILED'
printf 'GPOS_CALC_SCRATCH=%s\n' "$W"
mkdir -p "$W/res/values" "$W/src/com/gpos/calculator" "$W/classes" "$W/dex"
cat > "$W/AndroidManifest.xml" <<'XML'
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.gpos.calculator" android:versionCode="1" android:versionName="1.0">
  <uses-sdk android:minSdkVersion="29" android:targetSdkVersion="29"/>
  <application android:label="@string/app_name" android:theme="@android:style/Theme.Material.Light.NoActionBar"
    android:usesCleartextTraffic="false">
    <activity android:name=".MainActivity" android:exported="true">
      <intent-filter>
        <action android:name="android.intent.action.MAIN"/>
        <category android:name="android.intent.category.LAUNCHER"/>
      </intent-filter>
    </activity>
  </application>
</manifest>
XML
cat > "$W/res/values/strings.xml" <<'XML'
<resources><string name="app_name">GPOS Calculator</string></resources>
XML
cat > "$W/src/com/gpos/calculator/MainActivity.java" <<'JAVA'
package com.gpos.calculator;

import android.app.Activity;
import android.app.AlertDialog;
import android.os.Bundle;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.util.TypedValue;
import java.math.BigDecimal;

public final class MainActivity extends Activity {
  private TextView screen, history;
  private String entry = "0", op = "";
  private BigDecimal left = null;
  private boolean next = false, error = false;
  private String memo = "READY";

  private int dp(float n) { return (int) (n * getResources().getDisplayMetrics().density + .5f); }
  private int ink(String hex) { return Color.parseColor(hex); }
  private GradientDrawable surface(String color, int radius) {
    GradientDrawable g = new GradientDrawable();
    g.setColor(ink(color)); g.setCornerRadius(dp(radius)); return g;
  }
  private TextView text(String s, int sp, String color, boolean bold) {
    TextView t = new TextView(this);
    t.setText(s); t.setTextSize(TypedValue.COMPLEX_UNIT_SP, sp);
    t.setTextColor(ink(color));
    if (bold) t.setTypeface(Typeface.DEFAULT, Typeface.BOLD);
    return t;
  }
  private String fmt(BigDecimal x) { return CalculatorMath.format(x); }
  private BigDecimal read() { return new BigDecimal(entry); }
  private void update() {
    screen.setText(error ? "ERROR" : entry);
    history.setText(memo);
  }
  private void clear() {
    entry="0"; op=""; left=null; next=false; error=false; memo="READY"; update();
  }
  private void fail(String message) {
    error=true; left=null; op=""; next=true; memo=message; update();
  }
  private int digits() {
    int n=0;
    for (int i=0;i<entry.length();i++) if (Character.isDigit(entry.charAt(i))) n++;
    return n;
  }
  private BigDecimal evaluate(BigDecimal a, BigDecimal b, String symbol) {
    return CalculatorMath.evaluate(a,b,symbol);
  }
  private void operator(String symbol) {
    if (error) return;
    try {
      if (left == null) left=read();
      else if (!next && !op.isEmpty()) {
        left=evaluate(left,read(),op);
        entry=fmt(left);
      }
      op=symbol; next=true; memo=fmt(left)+" "+symbol;
      update();
    } catch (Exception ex) { fail("Cannot calculate"); }
  }
  private void equalsKey() {
    if (error || left==null || op.isEmpty() || next) return;
    try {
      BigDecimal rhs=read();
      BigDecimal answer=evaluate(left,rhs,op);
      memo=fmt(left)+" "+op+" "+fmt(rhs)+" =";
      entry=fmt(answer); left=null; op=""; next=true; update();
    } catch (ArithmeticException ex) { fail("Cannot divide by zero"); }
    catch (Exception ex) { fail("Cannot calculate"); }
  }
  private void press(String key) {
    if (key.equals("C")) { clear(); return; }
    if (error) { if (key.matches("[0-9]")) clear(); else return; }
    if (key.matches("[0-9]")) {
      if (next) { entry="0"; next=false; if (left==null) memo="READY"; }
      if (digits()<16) entry=entry.equals("0") ? key : (entry.equals("-0") ? "-"+key : entry+key);
    } else if (key.equals(".")) {
      if (next) { entry="0"; next=false; if (left==null) memo="READY"; }
      if (!entry.contains(".")) entry+=".";
    } else if (key.equals("±")) {
      if (!entry.equals("0") && !entry.equals("0.")) entry=entry.startsWith("-") ? entry.substring(1) : "-"+entry;
      next=false;
    } else if (key.equals("⌫")) {
      if (next && left==null) { clear(); return; }
      if (!next) {
        entry=entry.length()>1 ? entry.substring(0,entry.length()-1) : "0";
        if (entry.equals("-") || entry.isEmpty()) entry="0";
      }
    } else if (key.equals("=")) { equalsKey(); return;
    } else { operator(key); return; }
    update();
  }
  private void button(LinearLayout row, String label, int weight) {
    TextView t=text(label,26,label.equals("=")?"#171B20":"#F3F4F1",true);
    t.setGravity(Gravity.CENTER);
    String bg=label.equals("=")?"#D7A34B": "+−×÷".contains(label)&&label.length()==1?"#48535D": "#29343D";
    if(label.equals("C") || label.equals("⌫") || label.equals("±")) bg="#3A434B";
    t.setBackground(surface(bg,14));
    t.setClickable(true); t.setFocusable(true); t.setContentDescription(label);
    t.setOnClickListener(v->press(label));
    LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(0,ViewGroup.LayoutParams.MATCH_PARENT,weight);
    p.setMargins(dp(4),dp(4),dp(4),dp(4)); row.addView(t,p);
  }
  private void keys(LinearLayout root,String... labels) {
    LinearLayout row=new LinearLayout(this); row.setOrientation(LinearLayout.HORIZONTAL);
    root.addView(row,new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,0,1));
    for(String s:labels) button(row,s,s.equals("=")?2:1);
  }
  @Override public void onCreate(Bundle saved) {
    super.onCreate(saved);
    getWindow().setStatusBarColor(ink("#151D23"));
    getWindow().setNavigationBarColor(ink("#151D23"));
    LinearLayout root=new LinearLayout(this); root.setOrientation(LinearLayout.VERTICAL);
    root.setBackgroundColor(ink("#151D23")); root.setPadding(dp(10),dp(12),dp(10),dp(12));
    LinearLayout head=new LinearLayout(this);head.setOrientation(LinearLayout.HORIZONTAL);head.setGravity(Gravity.CENTER_VERTICAL);
    root.addView(head,new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,dp(42)));
    TextView name=text("GPOS CALCULATOR",18,"#E6B861",true);
    head.addView(name,new LinearLayout.LayoutParams(0,ViewGroup.LayoutParams.WRAP_CONTENT,1));
    TextView upgrades=text("UPDATES",12,"#B9C5CD",true);
    upgrades.setPadding(dp(10),dp(10),dp(10),dp(10));upgrades.setClickable(true);upgrades.setFocusable(true);
    upgrades.setOnClickListener(v->new AlertDialog.Builder(this)
      .setTitle("Updates unavailable")
      .setMessage("This offline TEST app has no approved update source yet. A future update requires a stable signer and Owner approval.")
      .setPositiveButton("OK",null).show());
    head.addView(upgrades);
    TextView version=text("v1.0  •  OFFLINE TEST",12,"#84939D",false);
    root.addView(version,new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,dp(24)));
    history=text("READY",15,"#A3AFB6",false);history.setGravity(Gravity.RIGHT|Gravity.CENTER_VERTICAL);
    history.setPadding(dp(10),0,dp(10),0);
    root.addView(history,new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,dp(35)));
    screen=text("0",42,"#F6F0E6",true);screen.setTypeface(Typeface.MONOSPACE,Typeface.BOLD);
    screen.setGravity(Gravity.RIGHT|Gravity.CENTER_VERTICAL);screen.setSingleLine(true);
    screen.setAutoSizeTextTypeUniformWithConfiguration(18,42,1,TypedValue.COMPLEX_UNIT_SP);
    screen.setPadding(dp(12),0,dp(12),0);screen.setBackground(surface("#202A33",14));
    LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,dp(94));
    p.setMargins(dp(2),dp(5),dp(2),dp(9));root.addView(screen,p);
    keys(root,"C","⌫","±","÷");
    keys(root,"7","8","9","×");
    keys(root,"4","5","6","−");
    keys(root,"1","2","3","+");
    keys(root,"0",".","=");
    setContentView(root);update();
  }
}
JAVA
cat > "$W/src/com/gpos/calculator/CalculatorMath.java" <<'JAVA'
package com.gpos.calculator;

import java.math.BigDecimal;
import java.math.RoundingMode;

/** PRODUCT_ONLY pure arithmetic; no Android APIs, network or shared GPOS services. */
public final class CalculatorMath {
  private CalculatorMath() {}
  public static BigDecimal evaluate(BigDecimal a, BigDecimal b, String symbol) {
    switch (symbol) {
      case "+": return a.add(b);
      case "−": return a.subtract(b);
      case "×": return a.multiply(b);
      case "÷":
        if (b.compareTo(BigDecimal.ZERO)==0) throw new ArithmeticException("DIV_ZERO");
        return a.divide(b, 10, RoundingMode.HALF_UP).stripTrailingZeros();
      default: throw new IllegalArgumentException("UNKNOWN_OPERATION");
    }
  }
  public static String format(BigDecimal value) {
    String plain = value.stripTrailingZeros().toPlainString();
    return plain.equals("-0") ? "0" : plain;
  }
}
JAVA
# Donkey narrow arithmetic checks run on Grandma JDK, not on an alternative build host.
mkdir -p "$W/qa/classes"
cat > "$W/qa/CalculatorMathTest.java" <<'JAVA'
import com.gpos.calculator.CalculatorMath;
import java.math.BigDecimal;
public final class CalculatorMathTest {
  private static int passed=0;
  private static void verify(String a,String b,String op,String result) {
    String got=CalculatorMath.format(CalculatorMath.evaluate(new BigDecimal(a),new BigDecimal(b),op));
    if(!got.equals(result)) throw new AssertionError(a+op+b+" expected "+result+" got "+got);
    passed++;
  }
  public static void main(String[] args) {
    verify("2","3","+","5");
    verify("5","8","−","-3");
    verify("0.1","0.2","+","0.3");
    verify("1.2","3","×","3.6");
    verify("1","3","÷","0.3333333333");
    verify("1.00","4","÷","0.25");
    verify("999999999","1","+","1000000000");
    try { CalculatorMath.evaluate(BigDecimal.ONE,BigDecimal.ZERO,"÷"); throw new AssertionError("DIV_ZERO_UNDETECTED"); }
    catch(ArithmeticException expected) { passed++; }
    System.out.println("GPOS_CALC_ARITHMETIC_FIELD_PASS="+passed+"/8");
  }
}
JAVA
printf 'STAGE=ARITHMETIC_JAVA_TESTS\n'
javac --release 8 -d "$W/qa/classes" "$W/src/com/gpos/calculator/CalculatorMath.java" "$W/qa/CalculatorMathTest.java"
java -cp "$W/qa/classes" CalculatorMathTest || hold 'ARITHMETIC_TESTS_FAILED'
# Static fail-closed precompile: no network permissions, no bundled script/service.
python3 - "$W/AndroidManifest.xml" "$W/src/com/gpos/calculator/MainActivity.java" <<'PY'
import pathlib,sys,xml.etree.ElementTree as ET
manifest=pathlib.Path(sys.argv[1]);java=pathlib.Path(sys.argv[2]);root=ET.parse(manifest).getroot()
a='{http://schemas.android.com/apk/res/android}'
assert root.attrib['package']=='com.gpos.calculator'
assert root.get(a+'versionCode')=='1'
assert root.find('uses-permission') is None
assert root.find('uses-sdk').get(a+'minSdkVersion')=='29'
assert java.is_file() and 'BigDecimal' in java.read_text() and 'CalculatorMath.evaluate' in java.read_text()
print('GPOS_CALC_SOURCE_GUARD_PASS')
PY
printf 'STAGE=AAPT2\n'
aapt2 compile --dir "$W/res" -o "$W/compiled-res.zip"
aapt2 link -o "$W/base.apk" -I "$API" --manifest "$W/AndroidManifest.xml" --min-sdk-version 29 --target-sdk-version 29 "$W/compiled-res.zip"
printf 'STAGE=JAVAC\n'
javac -encoding UTF-8 --release 8 -cp "$API" -d "$W/classes" "$W/src/com/gpos/calculator/MainActivity.java" "$W/src/com/gpos/calculator/CalculatorMath.java"
printf 'STAGE=D8\n'
mapfile -d '' CLASSES < <(find "$W/classes" -type f -name '*.class' -print0)
[ "${#CLASSES[@]}" -gt 0 ] || hold 'NO_JAVA_CLASSES'
d8 --lib "$API" --min-api 29 --output "$W/dex" "${CLASSES[@]}"
[ -s "$W/dex/classes.dex" ] || hold 'NO_DEX'
printf 'STAGE=PACKAGE\n'
cp "$W/base.apk" "$W/with-dex.apk"
(cd "$W/dex" && jar uf "$W/with-dex.apk" classes.dex)
printf 'STAGE=ZIPALIGN\n'
zipalign -f -p 4 "$W/with-dex.apk" "$W/GPOS_Calculator_v1_UNSIGNED.apk"
zipalign -c -p 4 "$W/GPOS_Calculator_v1_UNSIGNED.apk" || hold 'ALIGNMENT_BAD'
unzip -tqq "$W/GPOS_Calculator_v1_UNSIGNED.apk" || hold 'APK_ZIP_BAD'
unzip -Z1 "$W/GPOS_Calculator_v1_UNSIGNED.apk" | grep -Fxq classes.dex || hold 'DEX_ABSENT_IN_APK'
BADGING="$(aapt2 dump badging "$W/GPOS_Calculator_v1_UNSIGNED.apk")"
printf '%s\n' "$BADGING" | grep -F "package: name='com.gpos.calculator' versionCode='1'" >/dev/null || hold 'WRONG_PACKAGE'
printf '%s\n' "$BADGING" | grep -F "launchable-activity: name='com.gpos.calculator.MainActivity'" >/dev/null || hold 'WRONG_LAUNCHER'
printf 'GPOS_CALCULATOR_UNSIGNED_BAKE_PASS\n'
printf 'APK_SHA256=';sha256sum "$W/GPOS_Calculator_v1_UNSIGNED.apk" | cut -d' ' -f1
printf 'SOURCE_SHA256=';sha256sum "$W/src/com/gpos/calculator/MainActivity.java" | cut -d' ' -f1
printf 'APK=%s\n' "$W/GPOS_Calculator_v1_UNSIGNED.apk"
printf 'SIGNING=NOT_RUN INSTALL=NOT_RUN RELEASE=HOLD\n'
