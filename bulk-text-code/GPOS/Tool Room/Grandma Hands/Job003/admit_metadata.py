import hashlib, subprocess, copy, os, tempfile
import xml.etree.ElementTree as E
from pathlib import Path

KEY=('org.jetbrains.kotlin','kotlin-stdlib-common','2.0.21')
NAME='kotlin-stdlib-common-2.0.21.module'
URL='https://repo.maven.apache.org/maven2/org/jetbrains/kotlin/kotlin-stdlib-common/2.0.21/'+NAME

def require(ok,msg):
    if not ok: raise ValueError(msg)

def index(root):
    cs=root.findall('{*}components')
    require(len(cs)==1,'components container')
    out={}
    for c in cs[0]:
        k=tuple(c.get(x) for x in ('group','name','version'))
        require(c.tag.endswith('}component') and all(k) and k not in out,'duplicate or invalid component')
        out[k]=c
    return cs[0],out

def admit(p,q,fetch):
    a,b=E.parse(p),E.parse(q)
    parent,old=index(a.getroot()); _,new=index(b.getroot())
    require(KEY in new,'candidate component absent')
    entries=[x for x in new[KEY] if x.get('name')==NAME]
    require(len(entries)==1,'candidate artifact count')
    e=entries[0]; checks=list(e)
    require(len(checks)==1 and checks[0].tag.endswith('}sha256') and len(checks[0])==0,'candidate checksum structure')
    require(hashlib.sha256(fetch()).hexdigest()==checks[0].get('value'),'Maven metadata mismatch')
    ns=a.getroot().tag.split('}')[0]+'}'
    require(e.tag==ns+'artifact' and checks[0].tag==ns+'sha256','XML namespace mismatch')
    c=old.get(KEY)
    if c is None:
        c=E.SubElement(parent,ns+'component',dict(zip(('group','name','version'),KEY)))
    require(not any(x.get('name')==NAME for x in c),'artifact already present')
    c.append(copy.deepcopy(e))
    E.register_namespace('',ns[1:-1]); E.register_namespace('xsi','http://www.w3.org/2001/XMLSchema-instance')
    with tempfile.NamedTemporaryFile(dir=p.parent,prefix='.metadata-',delete=False) as f:
        temp=Path(f.name)
        a.write(f,encoding='utf-8',xml_declaration=True)
        f.flush(); os.fsync(f.fileno())
    os.replace(temp,p)
    print('SINGLE_METADATA_ADMITTED')

if __name__=='__main__':
    g=Path('gradle')
    admit(g/'verification-metadata.xml',g/'verification-metadata.dryrun.xml',lambda:subprocess.check_output(['curl','--proto','=https','-fsS','--max-time','30','--max-filesize','65536',URL]))
