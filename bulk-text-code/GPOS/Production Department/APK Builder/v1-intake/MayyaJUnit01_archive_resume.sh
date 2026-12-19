(
set -euo pipefail
python3 - <<'PY'
from pathlib import Path
import hashlib, tempfile, subprocess
p=Path.home()/'storage/downloads/MayyaJUnit01.sh'
b=p.read_bytes()
assert hashlib.sha256(b).hexdigest()=='b315276ec18e731cb8c3c6082be7d19c040f9516aa1fb3064c156b5880868229', 'HOLD original recipe fingerprint'
s=b.decode()
def change(old,new):
    global s
    assert s.count(old)==1, 'HOLD recipe anchor'
    s=s.replace(old,new)
change('chosen={}; missing=[]', '''import zipfile
archive=stock/'gradle-bin.zip'
with archive.open('rb') as f:
    dist_sha=hashlib.file_digest(f,'sha256').hexdigest()
assert dist_sha=='31c55713e40233a8303827ceb42ca48a47267a0ad4bab9177123121e71524c26', 'HOLD Gradle archive fingerprint'
archive_pins={}
with zipfile.ZipFile(archive) as z:
    for name in ('junit-4.13.2.jar','hamcrest-core-1.3.jar'):
        entries=[x for x in z.namelist() if x.startswith('gradle-8.10.2/lib/') and x.rsplit('/',1)[-1]==name]
        assert len(entries)==1, 'HOLD archive member: '+name
        archive_pins[name]=hashlib.sha256(z.read(entries[0])).hexdigest()
print('GPOS_GRADLE_ARCHIVE_JAR_PINS_READY',flush=True)
chosen={}; missing=[]''')
change('    matches=[f for f in files if', '''    assert not pins or pins=={archive_pins[name]}, 'HOLD conflicting existing pin: '+name
    pins={archive_pins[name]}
    matches=[f for f in files if''')
change("(D/'receipt.json').write_text", "receipt['stock_provenance']={'gradle_archive_sha256':dist_sha,'archive_jar_pins':archive_pins}\n(D/'receipt.json').write_text")
d=Path(tempfile.mkdtemp(prefix='MayyaRecipeFix01_',dir=Path.home()/'GPOS/LilBaker'))
f=d/'MayyaJUnit01_archive.sh'
f.write_text(s)
subprocess.run(['bash','-n',str(f)],check=True)
subprocess.run(['bash',str(f)],check=True)
PY
)
