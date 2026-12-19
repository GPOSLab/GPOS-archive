from pathlib import Path
import tempfile, os, json, hashlib, xml.etree.ElementTree as E, subprocess, contextlib, io
p=Path('/mnt/data/bakery_data/GPOS_Compose_Qualification01_Stock_FIX03.sh')
code=p.read_text().split("python3 - <<'PY'\n",1)[1].split('\nPY\n',1)[0]
compile(code,'embedded','exec')
ns='urn:gradle:test'; tag=lambda s:'{'+ns+'}'+s
G='androidx.compose.material3'; M='material3'; C=M+'-android'; V='1.3.2'; fn=M+'-release.aar'; physical=C+'-'+V+'.aar'; artifact=b'fixture AAR'; h=lambda b:hashlib.sha256(b).hexdigest()
base='https://dl.google.com/dl/android/maven2/'+G.replace('.','/')+'/'
parent_url=base+M+'/'+V+'/'+M+'-'+V+'.module'; child_url=base+C+'/'+V+'/'+C+'-'+V+'.module'; file_url=base+C+'/'+V+'/'+physical
original_out=subprocess.check_output; original_run=subprocess.run
for case in ['supplemental','pinned_parent','wrong_backlink','wrong_leaf_hash','wrong_artifact_hash','wrong_parent_hash','wrong_file_digest','preserve_baseline']:
    with tempfile.TemporaryDirectory() as d:
        prev=os.getcwd();os.chdir(d)
        try:
            Path('gradle').mkdir()
            parent=dict(component=dict(group=G,module=M,version=V),variants=[{'available-at':dict(group=G,module=C,version=V,url='../../'+C+'/'+V+'/'+C+'-'+V+'.module')}])
            child=dict(component=dict(group=G,module=M,version=V,url='../../'+M+'/'+V+'/'+M+'-'+V+'.module'),variants=[{'files':[dict(name=fn,url=physical,sha256=h(artifact))]}])
            if case=='wrong_backlink':parent['variants']=[]
            if case=='wrong_file_digest':child['variants'][0]['files'][0]['sha256']='0'*64
            pb=json.dumps(parent).encode(); cb=json.dumps(child).encode()
            repo={parent_url:pb,child_url:cb,file_url:artifact if case!='wrong_artifact_hash' else b'wrong'}
            def xml(path,entries):
                root=E.Element(tag('verification-metadata')); E.SubElement(root,tag('configuration')); cs=E.SubElement(root,tag('components')); groups={}
                for g,m,v,n,dig in entries:
                    k=(g,m,v)
                    if k not in groups: groups[k]=E.SubElement(cs,tag('component'),dict(group=g,name=m,version=v))
                    a=E.SubElement(groups[k],tag('artifact'),dict(name=n));E.SubElement(a,tag('sha256'),dict(value=dig))
                E.ElementTree(root).write(path)
            old=[('x','old','1','old.jar','1'*64)]
            xml('baseline.xml',old)
            entries=old+[(G,C,V,C+'-'+V+'.module',h(cb) if case!='wrong_leaf_hash' else '0'*64),(G,C,V,fn,h(artifact))]
            if case in ('pinned_parent','wrong_parent_hash'):entries.append((G,M,V,M+'-'+V+'.module',h(pb) if case!='wrong_parent_hash' else '0'*64))
            if case=='preserve_baseline':entries[0]=(*entries[0][:-1],'2'*64)
            xml('gradle/verification-metadata.xml',entries)
            orig=Path('gradle/verification-metadata.xml').read_bytes()
            subprocess.check_output=lambda args: repo[args[-1]]
            def run(args,stdout,check):stdout.write(repo[args[-1]])
            subprocess.run=run
            success=False
            try:
                with contextlib.redirect_stdout(io.StringIO()): exec(compile(code,'embedded','exec'),{})
                success=True
            except (AssertionError,SystemExit):pass
            expected=case in ('supplemental','pinned_parent')
            assert success==expected,(case,success)
            assert Path('verified-candidate.sha256').exists()==expected
            assert not Path('admitted.sha256').exists()
            assert Path('gradle/verification-metadata.xml').read_bytes()==orig
            print('PASS',case)
        finally:
            os.chdir(prev);subprocess.check_output=original_out;subprocess.run=original_run
