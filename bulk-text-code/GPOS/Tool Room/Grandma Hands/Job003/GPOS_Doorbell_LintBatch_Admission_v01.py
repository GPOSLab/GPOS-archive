import hashlib, os, re, subprocess, tempfile, copy
import xml.etree.ElementTree as E
from pathlib import Path

REPOS={'Google':'https://dl.google.com/dl/android/maven2/', 'MavenRepo':'https://repo.maven.apache.org/maven2/'}
TOKEN=r'[A-Za-z0-9_][A-Za-z0-9_.+-]*'
ROW=re.compile(r'^\s*(?:[-*]\s+|One artifact failed verification:\s+)(\S+) \(([^()]+)\) from repository (.+?)\s*$',re.M)

def need(ok,msg):
    if not ok: raise SystemExit('HOLD: '+msg)

def rows(log):
    found={}
    for name,coord,repo in ROW.findall(log):
        key=tuple(coord.split(':'))
        need(len(key)==3 and all(re.fullmatch(TOKEN,k) and '..' not in k for k in key),'unsafe coordinate '+coord)
        need(re.fullmatch(TOKEN,name) and '..' not in name and name.endswith(('.jar','.pom','.module','.aar','.zip')),'unsafe filename '+name)
        need(repo in REPOS,'unapproved repository '+repo)
        k=key+(name,)
        need(k not in found or found[k]==repo,'ambiguous repository '+coord)
        found[k]=repo
    need('Dependency verification failed' in log and 0<len(found)<=200,'no complete supported batch found')
    return found

def read(p):
    t=E.parse(p); root=t.getroot(); parent=root.find('{*}components')
    need(parent is not None,'metadata structure')
    ns=root.tag.split('}')[0]+'}'; comps={}; arts={}
    for c in parent:
        k=tuple(c.get(x) for x in ('group','name','version'))
        need(c.tag==ns+'component' and all(k) and k not in comps,'duplicate component')
        comps[k]=c
        for a in c:
            need(a.tag==ns+'artifact' and a.get('name') and k+(a.get('name'),) not in arts,'duplicate artifact')
            arts[k+(a.get('name'),)]=a
    return t,parent,ns,comps,arts

def canon(e): return E.canonicalize(E.tostring(e,encoding='unicode'),strip_text=True)
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def fetch(k,repo,cache,tmp):
    group,artifact,version,name=k
    url=REPOS[repo]+group.replace('.','/')+'/'+artifact+'/'+version+'/'+name
    f=tmp/'artifact'
    subprocess.run(['curl','--noproxy','*','--proto','=https','-fsS','--max-time','180','--max-filesize','104857600','-o',str(f),url],check=True)
    need(f.stat().st_size>0,'empty repository file')
    pin=sha(f)
    copies=list((cache/group/artifact/version).glob('*/'+name))
    need(all(p.is_file() and not p.is_symlink() and sha(p)==pin for p in copies),'cached bytes differ '+name)
    print('REPOSITORY_MATCH',':'.join(k[:3]),name,pin,'cache_copies='+str(len(copies)),flush=True)
    return pin

def admit(p,base,log,cache,fetcher=fetch):
    original=p.read_bytes(); t,parent,ns,comps,arts=read(p)
    t0,p0,n0,c0,a0=read(base)
    # The only previously approved delta is the Kotlin metadata from the last step.
    kotlin=('org.jetbrains.kotlin','kotlin-stdlib-common','2.0.21','kotlin-stdlib-common-2.0.21.module')
    need(set(arts)-set(a0)=={kotlin} and set(a0)<=set(arts),'unexpected prior register delta')
    need(all(canon(arts[k])==canon(a) for k,a in a0.items()),'prior fingerprint changed')
    # Compare full tree after removing only the admitted Kotlin artifact.
    check=copy.deepcopy(t.getroot()); cp=check.find('{*}components')
    for c in cp:
        if tuple(c.get(x) for x in ('group','name','version'))==kotlin[:3]:
            c.remove(next(a for a in c if a.get('name')==kotlin[3]))
            if kotlin[:3] not in c0: cp.remove(c)
            break
    need(canon(check)==canon(t0.getroot()),'prior verification policy changed')
    batch=rows(log)
    need(not(set(batch)&set(arts)),'reported artifact already has verification entry; investigate mismatch')
    print('BATCH_COUNT='+str(len(batch)),flush=True)
    with tempfile.TemporaryDirectory(prefix='lint-admission-') as d:
        pins={k:fetcher(k,repo,cache,Path(d)) for k,repo in sorted(batch.items())}
    for k,pin in pins.items():
        need(re.fullmatch('[0-9a-f]{64}',pin),'invalid digest')
        if k[:3] not in comps: comps[k[:3]]=E.SubElement(parent,ns+'component',dict(zip(('group','name','version'),k[:3])))
        a=E.SubElement(comps[k[:3]],ns+'artifact',{'name':k[3]})
        E.SubElement(a,ns+'sha256',{'value':pin,'origin':'GPOS official repository comparison'})
    need(p.read_bytes()==original,'register changed during admission')
    E.register_namespace('',ns[1:-1]); E.register_namespace('xsi','http://www.w3.org/2001/XMLSchema-instance')
    backup=p.with_name('verification-metadata.pre-lint-batch.xml')
    with backup.open('xb') as f:f.write(original)
    with tempfile.NamedTemporaryFile(dir=p.parent,prefix='.lint-',delete=False) as f:
        tmp=Path(f.name);t.write(f,encoding='utf-8',xml_declaration=True);f.flush();os.fsync(f.fileno())
    os.replace(tmp,p)
    print('GPOS_LINT_BATCH_ADMITTED='+str(len(pins)),flush=True)

if __name__=='__main__':
    import sys
    stock=Path(sys.argv[1]);g=Path('gradle')
    admit(g/'verification-metadata.xml',stock/'gradle/verification-metadata.xml',Path('bake-admitted-retry.log').read_text(),stock/'gradle-home/caches/modules-2/files-2.1')
