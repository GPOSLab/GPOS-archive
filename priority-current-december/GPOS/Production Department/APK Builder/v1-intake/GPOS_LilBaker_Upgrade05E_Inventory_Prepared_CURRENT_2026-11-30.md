# GPOS — Lil Baker Upgrade 05E — equipment preflight prepared — 2026-11-30
Parent CURRENT GPOS_LilBaker_Upgrade05_Lint_Field_NewChat_CURRENT_2026-11-30.md (file_0000000099d081f58d5b3e0e0a437365) recovered in full. Last 13:02 field receipt GPOS_LINT_NEWAPI_INSTRUMENT_PASS retained as scoped screenshot/recipe evidence. S9 Android10/API29 ARM64 Termux; earlier 01–05D qualifications retained; 05E YELLOW; 06 and signing/install/device permissions/release PURPLE; standard NDK parked. No device access by assistant.
Recovered original Donkey governing tester-first delta file_000000007d5881f5b9526bad32d810ed and read existing branch GPOSLab/GPOS-Reminder-Dispatch:gpos-key-maker-document-reopen-donkey-v01 files key-maker-android/donkey-android-preflight.py (git blob 5865feb69e02e2e40e7629b350bdd03457baf791) and donkey-qa-verdict.py (git blob 8368d99e5e0dd65bd1e7ff35c07ef3290f42669b). Original preflight is Android9 emulator DocumentsUI-specific and performs UI interactions; do not execute on Grandma. Reuse environment-first and evidence-verdict separation. TOOL002 P02 is source-only for two pinned products, not an S9 instrumentation host. Android 10 ordinary wireless adb requires initial USB setup, not Android11+ pairing (https://developer.android.com/tools/adb). No pairing, daemon startup or connection commanded.
Next: owner runs the following single read-only Termux paste, returns output. Inventory only; cache artifact name matches are not hash verification/admission, missing results only scoped; PM denied is not missing Android system. Bash/Python syntax checked locally, no field run or simulated functional PASS. ADB binary not executed, no app install or network. After evidence choose smallest authorized route; prefer modern AndroidX runner if stock is admitted, or bounded platform Instrumentation specimen if appropriate; actual positive/negative runs need separate approval. Stop after two same meaningful failures, diagnose per original delta. GPOS/DM agree. No awarded Bone/XP. Prior checkpoint unchanged.

```sh
python -B - <<'PY'
from pathlib import Path
import shutil, subprocess, xml.etree.ElementTree as ET
b=Path.home()/'GPOS/LilBaker'
sdk=b/'DoorbellSDK_FIX03_r65g5u84/sdk'
def query(*args):
    try:
        p=subprocess.run(args,capture_output=True,text=True,timeout=8)
        return p.returncode,p.stdout.strip(),p.stderr.strip()
    except (OSError,subprocess.TimeoutExpired):
        return -1,'','unavailable'
print('=== GPOS MAYYA 05E CELLAR ===')
for k in ('ro.product.model','ro.build.version.sdk','ro.product.cpu.abi','sys.boot_completed','init.svc.adbd','service.adb.tcp.port'):
    rc,out,err=query('/system/bin/getprop',k)
    print(k, out or ('UNKNOWN' if rc==0 else 'UNAVAILABLE'))
for n in ('adb','am','pm','cmd'):
    p=shutil.which(n)
    print(n,p or 'NOT_ON_PATH')
print('SDK adb:', 'PRESENT' if (sdk/'platform-tools/adb').is_file() else 'NOT_FOUND')
for a in ('libraries','instrumentation'):
    rc,out,err=query('/system/bin/pm','list',a)
    ok=rc==0 and not err and (not out or all(x.startswith(('library:' if a=='libraries' else 'instrumentation:')) for x in out.splitlines()))
    if not ok: print('PM',a,'UNAVAILABLE_OR_DENIED',rc)
    elif a=='libraries': print('PM legacy test runner:', any(x.strip()=='library:android.test.runner' for x in out.splitlines()))
    else: print('PM instrumentation count:',len(out.splitlines()))
stocks=sorted(b.glob('DoorbellStock_v01_*'))
print('Stock candidates:',len(stocks))
reg=b/'ComposeAndroidStock03_yKnFHA/gradle/verification-metadata.xml'
try:
    pins={(x.get('group'),x.get('name'),x.get('version'),a.get('name')) for x in ET.parse(reg).getroot().iter() if x.tag.split('}')[-1]=='component' for a in x if a.tag.split('}')[-1]=='artifact' and any(z.tag.split('}')[-1]=='sha256' for z in a)}
    print('Register SHA256 entries:',len(pins))
except (OSError,ET.ParseError):
    pins=set(); print('Register UNAVAILABLE')
for s in stocks:
    cache=s/'gradle-home/caches/modules-2/files-2.1'
    print('Cache:',s.name, 'PRESENT' if cache.is_dir() else 'NOT_FOUND')
    for group in ('androidx.test','androidx.test.ext','androidx.test.espresso','androidx.test.services','com.android.tools.utp','com.google.testing.platform'):
        files=sorted(f for f in (cache/group).glob('*/*/*/*') if f.is_file() and f.suffix in ('.aar','.jar'))
        entries=sorted({f'{f.parts[-4]}:{f.parts[-3]}' for f in files})
        admitted=sum((group,f.parts[-4],f.parts[-3],f.name) in pins for f in files)
        print(group, ', '.join(entries) or 'NO_BINARY_FOUND', f'pin-name matches {admitted}/{len(files)}')
print('GPOS_05E_INVENTORY_COMPLETE — STOCK ONLY; ART/ADB ROUTE NOT RUN')
PY
```
