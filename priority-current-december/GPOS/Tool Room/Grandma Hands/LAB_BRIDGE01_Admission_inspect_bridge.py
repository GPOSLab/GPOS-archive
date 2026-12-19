"""Hands local read-only specimen admission helper. No device, network, extraction or execution."""
import hashlib, re, stat, json, zipfile, sys
from pathlib import Path, PurePosixPath
LIMIT=100*1024*1024
MEMBERS=2000
PIN='476c45f9ae146046b13120d9955a5d8605aa98a25a2cc232226f33d451291e56'
def digest(b): return hashlib.sha256(b).hexdigest()
def file_hash(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        while b:=f.read(65536): h.update(b)
    return h.hexdigest()
def safe_name(name):
    return (bool(name) and '\\' not in name and not name.startswith('/') and not re.search(r'[\x00-\x1f\x7f:]',name) and all(s not in ('','.','..') for s in name.rstrip('/').split('/')))
def read_manifest(p, pin=PIN):
    b=p.read_bytes()
    if digest(b)!=pin: raise ValueError('manifest pin mismatch')
    entries=re.findall(r'^- (reproduction_package/[^\n:]+): ([a-f0-9]{64})$',b.decode('utf-8'),re.M)
    if not entries or len(dict(entries))!=len(entries) or any(not safe_name(n) for n,h in entries): raise ValueError('manifest paths invalid')
    return dict(entries)
def inspect(p,expected):
    p=Path(p)
    if p.is_symlink() or not p.is_file() or p.stat().st_size>LIMIT: raise ValueError('input absent, nonregular or oversized')
    before=file_hash(p); actual={}; seen=set(); total=0
    with zipfile.ZipFile(p) as z:
        infos=z.infolist()
        if len(infos)>MEMBERS: raise ValueError('too many members')
        for i in infos:
            n=i.filename; k=n.rstrip('/').casefold(); mode=stat.S_IFMT(i.external_attr>>16)
            if not safe_name(i.orig_filename) or n!=i.orig_filename or k in seen or mode not in (0,stat.S_IFREG,stat.S_IFDIR) or (i.flag_bits&1): raise ValueError('unsafe, duplicate, encrypted or special member: '+repr(n))
            if i.compress_type not in (zipfile.ZIP_STORED,zipfile.ZIP_DEFLATED): raise ValueError('unsupported compression')
            if i.is_dir() and i.file_size: raise ValueError('nonempty directory')
            seen.add(k); total+=i.file_size
            if total>LIMIT: raise ValueError('declared size limit')
        # No directory/file ancestor conflicts (case-insensitive, for portable custody).
        files={i.filename.casefold() for i in infos if not i.is_dir()}
        for i in infos:
            if any(str(a).casefold() in files for a in PurePosixPath(i.filename.rstrip('/')).parents if str(a)!='.'): raise ValueError('file ancestor conflict')
        streamed=0
        for i in infos:
            if i.is_dir(): continue
            h=hashlib.sha256(); count=0
            with z.open(i) as f:
                while b:=f.read(65536):
                    count+=len(b); streamed+=len(b)
                    if streamed>LIMIT or count>i.file_size: raise ValueError('stream size limit')
                    h.update(b)
            if count!=i.file_size: raise ValueError('member size mismatch')
            actual[i.filename]=h.hexdigest()
    after=file_hash(p)
    if before!=after: raise ValueError('input changed during inspection')
    missing=sorted(expected.keys()-actual.keys()); extra=sorted(actual.keys()-expected.keys())
    mismatches=sorted(n for n in expected.keys()&actual.keys() if expected[n]!=actual[n]); matched=sorted(n for n in expected.keys()&actual.keys() if expected[n]==actual[n])
    return dict(archive=p.name,bytes=p.stat().st_size,sha256=before,expected=len(expected),matched=matched,missing=missing,extra=extra,mismatches=mismatches,member_hashes=actual,status='MANIFEST_MATCH' if not (missing or extra or mismatches) else 'REVIEW_REQUIRED',proof='Read-only byte integrity, not authenticity, lab execution or production qualification.')
if __name__=='__main__':
    try: print(json.dumps(inspect(Path(sys.argv[1]),read_manifest(Path(sys.argv[2]))),indent=2))
    except Exception as e: print(json.dumps({'status':'HOLD','error':str(e)})); sys.exit(1)
