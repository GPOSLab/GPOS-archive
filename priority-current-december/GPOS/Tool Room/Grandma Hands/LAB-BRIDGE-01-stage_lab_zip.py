from pathlib import Path
import hashlib, os, re, stat, shutil, zipfile

PAT = re.compile(r'lab[-_ .]*bridge[-_ .]*01', re.I)
SENSITIVE = re.compile(r'keygen|key.generator|permanent|signer|backup|secret|password|token|keystore|credential|private', re.I)
LIMIT = 100*1024*1024

def digest(p):
    fd = os.open(p, os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as f:
        a = os.fstat(f.fileno())
        if not stat.S_ISREG(a.st_mode) or a.st_size > LIMIT:
            raise ValueError('FILE_LIMIT_OR_TYPE')
        h = hashlib.sha256()
        n = 0
        for b in iter(lambda:f.read(1048576),b''):
            n += len(b)
            if n > LIMIT: raise ValueError('FILE_LIMIT')
            h.update(b)
        z = os.fstat(f.fileno())
        if (a.st_size,a.st_mtime_ns,a.st_ino)!=(z.st_size,z.st_mtime_ns,z.st_ino) or n!=a.st_size:
            raise ValueError('CHANGED')
        return h.hexdigest(), n

def stage(shared):
    src=shared/'Download'; dst=shared/'GPOS'/'Downloads'
    for d in (src, dst.parent, dst):
        if d.is_symlink() or not d.is_dir(): raise ValueError('SHELF_UNAVAILABLE')
    matches=[]
    for d in (dst,src):
        with os.scandir(d) as es:
            for i,e in enumerate(es):
                if i>=2000: raise ValueError('SCAN_LIMIT')
                if PAT.search(e.name) and e.name.lower().endswith('.zip'):
                    if SENSITIVE.search(e.name) or not e.is_file(follow_symlinks=False):
                        raise ValueError('PROTECTED_OR_LINK_MATCH')
                    p=Path(e.path); matches.append((p,digest(p)))
    if not matches: raise ValueError('NOT_FOUND')
    if len({v for p,v in matches})!=1: raise ValueError('AMBIGUOUS_CONTENT')
    source, expected=matches[0]
    if not zipfile.is_zipfile(source): raise ValueError('NOT_ZIP')
    if source.parent==dst: return 'ALREADY_STAGED',source,expected
    target=dst/source.name
    if target.exists() or target.is_symlink(): raise ValueError('COLLISION')
    fd=os.open(target,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
    try:
        with os.fdopen(fd,'wb') as out, os.fdopen(os.open(source,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as inp:
            n=0
            for b in iter(lambda:inp.read(1048576),b''):
                n+=len(b)
                if n>expected[1]: raise ValueError('SOURCE_GREW')
                out.write(b)
            out.flush(); os.fsync(out.fileno())
        if digest(target)!=expected or digest(source)!=expected:
            raise ValueError('VERIFY_MISMATCH')
    except Exception:
        # Retain original; do not delete any existing or partial file automatically.
        raise ValueError('COPY_INCOMPLETE_OR_UNVERIFIED')
    return 'COPIED',target,expected

if __name__=='__main__':
    try:
        status,p,(sha,size)=stage(Path.home()/'storage/shared')
        print(status, p.name, size, sha)
        print('HANDS_STAGE_PASS')
    except (OSError,ValueError) as e:
        print('HANDS_STAGE_HOLD',str(e))
