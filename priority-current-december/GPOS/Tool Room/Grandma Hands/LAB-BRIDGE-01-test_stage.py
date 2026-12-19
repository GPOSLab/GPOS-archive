import tempfile, pathlib, zipfile, hashlib
from stage_lab_zip import stage

def create(p,data=b'abc'):
    with zipfile.ZipFile(p,'w') as z: z.writestr('receipt.txt',data)
def check(name,fn):
    with tempfile.TemporaryDirectory() as td:
        root=pathlib.Path(td); (root/'Download').mkdir(); (root/'GPOS/Downloads').mkdir(parents=True)
        fn(root,root/'Download',root/'GPOS/Downloads')
    print('PASS',name)
def hold(r,msg):
    try: stage(r)
    except ValueError as e: assert str(e)==msg,(e,msg)
    else: raise AssertionError('expected HOLD')
def normal(r,s,d):
    p=s/'LAB-BRIDGE-01.zip';create(p);before=p.read_bytes(); (s/'unrelated.zip').write_bytes(b'private')
    status,t,v=stage(r); assert status=='COPIED' and t.read_bytes()==before and p.read_bytes()==before and v[0]==hashlib.sha256(before).hexdigest() and (s/'unrelated.zip').read_bytes()==b'private'
    assert stage(r)[0]=='ALREADY_STAGED'
def ambiguous(r,s,d):
    create(s/'LAB-BRIDGE-01.zip');create(s/'LAB-BRIDGE-01 (1).zip',b'other');hold(r,'AMBIGUOUS_CONTENT');assert not list(d.iterdir())
def duplicate(r,s,d):
    p=s/'LAB-BRIDGE-01.zip';create(p);(s/'LAB-BRIDGE-01 (1).zip').write_bytes(p.read_bytes());assert stage(r)[0]=='COPIED' and len(list(d.iterdir()))==1 and len(list(s.iterdir()))==2
def link(r,s,d):
    p=s/'unrelated.zip';create(p);(s/'LAB-BRIDGE-01.zip').symlink_to(p);hold(r,'PROTECTED_OR_LINK_MATCH')
def protected(r,s,d):
    create(s/'LAB-BRIDGE-01-secret.zip');hold(r,'PROTECTED_OR_LINK_MATCH')
def collision(r,s,d):
    create(s/'LAB-BRIDGE-01.zip'); (d/'LAB-BRIDGE-01.zip').mkdir();hold(r,'PROTECTED_OR_LINK_MATCH')
def missing(r,s,d):
    d.rmdir();hold(r,'SHELF_UNAVAILABLE')
def invalid(r,s,d):
    (s/'LAB-BRIDGE-01.zip').write_bytes(b'not zip');hold(r,'NOT_ZIP')
def empty(r,s,d):hold(r,'NOT_FOUND')
for fn in (normal,ambiguous,duplicate,link,protected,collision,missing,invalid,empty):check(fn.__name__,fn)
