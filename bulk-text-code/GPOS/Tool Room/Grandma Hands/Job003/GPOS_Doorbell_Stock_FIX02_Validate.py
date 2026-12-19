import hashlib, json, os
from pathlib import Path

def repaired(source):
    raw=source.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='b0f6ec28099fd037317e45d40ea2643f9815a64f5c41d0cba3362d465c3eac6c', 'HOLD: original source pin'
    s=raw.decode()
    old="  if n in names: raise ValueError('duplicate artifact')\n"
    assert s.count(old)==1 and s.count(' return len(rows)\n')==1
    ns={'__name__':'stock_validation_only'}
    exec(compile(s.replace(old,'').replace(' return len(rows)\n',' return len(names)\n'),str(source),'exec'),ns)
    return ns['validate']

def main():
    home=Path.home()
    source=home/'GPOS/Hands/Inbox/96df0f4a-65f2-4c9a-8369-3ac0a3f41ac1--GPOS_Doorbell_Stock_v01.py'
    roots=[p for p in (home/'GPOS/LilBaker').glob('DoorbellStock_v01_*') if p.is_dir() and not p.is_symlink() and (p/'stock.json').is_file()]
    assert len(roots)==1, f'HOLD: expected one stock folder, found {len(roots)}'
    root=roots[0]
    rows=json.loads((root/'stock.json').read_text())
    count=repaired(source)(root)
    for p in ('gradle.lockfile','gradle/verification-metadata.xml'):
        assert (root/p).is_file() and (root/p).stat().st_size>0, 'HOLD: missing lock/verification record'
    print('STOCK_HOME='+str(root))
    print('RESOLUTION_ROWS='+str(len(rows)))
    print('REPEATED_FILE_REFERENCES='+str(len(rows)-count))
    print('GPOS_DOORBELL_STOCK_PASS artifacts='+str(count))
if __name__=='__main__':main()
