# Lil Baker — 06A commercial packaging equipment recovery — CURRENT 2026-11-30
Owner said Grandpa at home, then GO to proposed 06 equipment inventory. 05E temporarily parked, not qualified: 13:19 screenshot stock check found no AndroidX runner or ADB in inspected paths, adbd stopped, legacy runner present. Parent GPOS_LilBaker_Upgrade05E_Stock_Route_HOLD_CURRENT_2026-11-30.md. Preserve 01–05D scoped field qualifications; NDK optional parked; production signing, install, permission changes, supply, publication/release remain separate Owner gates.
Recovered Calculator S9 unsigned field PASS Nov20 includes ZIPALIGN; Reminder TEST01 SIGNFIX02 Nov26 records API29 v3 verification and one matching signer certificate but no final shelf receipt at that stage. Micrathene SIGNFIX03 Nov27 records parser recovery for V3.0 vs Signer #1. Do not repeat existing qualifications or import S8 signer custody to S9. No access to existing keys or secrets.
Next read-only inventory below: PATH presence for zipalign/apksigner/keytool/jarsigner, count known stock roots, recover exact main R8/bundletool/apksig JARs from known Maven cache, compare bytes against parsed existing verification-metadata.xml SHA256 entries. Register readability is not independent register integrity or admission; full dependency closure and runnable compatibility not established. Scope limited to exact known cache groups; no global absence claim. No network, APK build, signing, key read, install or release. Local Python syntax checked; no S9 run. GPOS/DM agree proceed with bounded inventory. Next after field receipt select smallest offline bundle manufacturing/validation qualification, with positive and deliberately defective specimens. Candidate learning: prior signature report format and cryptographic verdict are separate; dedupe, no new Bone/XP.

```python
from pathlib import Path
import shutil, hashlib, xml.etree.ElementTree as ET
b=Path.home()/'GPOS/LilBaker'
reg=b/'ComposeAndroidStock03_yKnFHA/gradle/verification-metadata.xml'
pins={}
try:
    for c in ET.parse(reg).getroot().iter():
        if c.tag.split('}')[-1]!='component': continue
        for a in c:
            if a.tag.split('}')[-1]!='artifact': continue
            pins[(c.get('group'),c.get('name'),c.get('version'),a.get('name'))]={z.get('value','').lower() for z in a if z.tag.split('}')[-1]=='sha256'}
    print('REGISTER: readable')
except (OSError, ET.ParseError): print('REGISTER: unavailable')
print('=== PACKAGING 06A ===')
for n in ('zipalign','apksigner','keytool','jarsigner'):
    print(n, 'PATH OK' if shutil.which(n) else 'NOT ON PATH')
stocks=sorted(b.glob('DoorbellStock_v01_*'))
print('STOCK ROOTS:',len(stocks))
for g,n in [('com.android.tools','r8'),('com.android.tools.build','bundletool'),('com.android.tools.build','apksig')]:
    fs=[f for s in stocks for f in (s/'gradle-home/caches/modules-2/files-2.1'/g/n).glob('*/*/*.jar') if f.is_file() and f.name==f'{n}-{f.parts[-3]}.jar']
    good=0
    for f in fs:
        h=hashlib.sha256()
        with f.open('rb') as stream:
            for chunk in iter(lambda:stream.read(1024*1024),b''): h.update(chunk)
        good+=h.hexdigest() in pins.get((g,n,f.parts[-3],f.name),set())
    print(n, ','.join(sorted({f.parts[-3] for f in fs})) or 'NOT FOUND',f'SHA match {good}/{len(fs)}')
print('GPOS_06A_STOCK_DONE')

```
