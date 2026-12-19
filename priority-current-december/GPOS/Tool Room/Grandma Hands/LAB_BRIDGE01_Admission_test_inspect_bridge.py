import tempfile, zipfile, stat, json, warnings
from pathlib import Path
from inspect_bridge import inspect,read_manifest,file_hash,digest
root=Path('/mnt/data'); manifest=root/'LAB-BRIDGE-01 specimen manifest.md'; expected=read_manifest(manifest)
checks={}
with tempfile.TemporaryDirectory() as d:
    z=Path(d)/'fixture.zip'; name='reproduction_package/receipts/L11.json'; payload=(root/'L11 end-to-end receipt.json').read_bytes(); ex={name:expected[name]}
    def make(rows):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            with zipfile.ZipFile(z,'w') as f:
                for n,b in rows: f.writestr(n,b)
    def rejected(rows):
        make(rows)
        try: inspect(z,ex); return False
        except ValueError: return True
    make([(name,payload)]); h=file_hash(z); checks['actual_receipt_in_synthetic_zip_matches']=inspect(z,ex)['status']=='MANIFEST_MATCH'; checks['source_unchanged']=file_hash(z)==h
    make([(name,payload+b' ')]); checks['alteration_detected']=inspect(z,ex)['mismatches']==[name]
    make([('unexpected.txt',b'x')]); r=inspect(z,ex); checks['missing_and_extra_detected']=r['missing']==[name] and r['extra']==['unexpected.txt']
    checks['traversal_rejected']=rejected([('../escape',b'x')]); checks['duplicate_rejected']=rejected([(name,payload),(name,payload)]); checks['case_collision_rejected']=rejected([(name,payload),(name.lower(),payload)])
    link=zipfile.ZipInfo('link'); link.create_system=3; link.external_attr=(stat.S_IFLNK|0o777)<<16; checks['symlink_rejected']=rejected([(link,b'outside')]); checks['file_ancestor_rejected']=rejected([('a',b'x'),('a/b',b'y')])
    # Real wrong archive; no execution or extraction. It must never be accepted as target.
    r=inspect(root/'gpos-universe.zip',expected); checks['actual_wrong_archive_not_accepted']=r['status']=='REVIEW_REQUIRED' and len(r['matched'])==0
    try: read_manifest(manifest,'0'*64); checks['wrong_manifest_pin_rejected']=False
    except ValueError: checks['wrong_manifest_pin_rejected']=True
result={'checks':checks,'passed':sum(checks.values()),'total':len(checks),'manifest_entries':len(expected),'proof':'Local helper tests only, synthetic containers plus actual receipt bytes and wrong Universe ZIP. No target archive, native device or bridge execution.'}; print(json.dumps(result,indent=2)); assert all(checks.values())
