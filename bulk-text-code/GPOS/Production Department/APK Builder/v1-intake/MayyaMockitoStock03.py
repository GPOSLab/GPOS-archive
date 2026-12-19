from pathlib import Path
import hashlib, subprocess, tempfile, zipfile, json
L=Path.home()/'GPOS/LilBaker'
D=Path(tempfile.mkdtemp(prefix='MayyaMockitoStock03_',dir=L))
print('LAB='+str(D),flush=True)
coords=[('org.mockito','mockito-core','5.14.1'),('net.bytebuddy','byte-buddy','1.15.3'),('net.bytebuddy','byte-buddy-agent','1.15.3'),('org.objenesis','objenesis','3.3')]
roots=['https://repo.maven.apache.org/maven2/','https://repo1.maven.org/maven2/']
rows=[]; errors=[]
for g,a,v in coords:
    name=f'{a}-{v}.jar'
    rel=f'{g.replace(".","/")}/{a}/{v}/{name}'
    try:
        paths=[D/name,D/(name+'.reference')]
        for root,p in zip(roots,paths):
            subprocess.run(['curl','-fsS','--proto','=https','--connect-timeout','15','--max-time','120','--max-filesize','20000000',root+rel,'-o',str(p)],check=True)
        b=paths[0].read_bytes()
        assert b==paths[1].read_bytes(),'repository copies differ'
        with zipfile.ZipFile(paths[0]) as z:
            assert z.testzip() is None,'JAR CRC'
            assert any(n.endswith('.class') for n in z.namelist()),'no classes'
        h=hashlib.sha256(b).hexdigest()
        rows.append({'coordinate':f'{g}:{a}:{v}','name':name,'bytes':len(b),'sha256':h,'sources':[r+rel for r in roots]})
        paths[1].unlink()
        print('MATCH',name,flush=True)
    except Exception as e:
        errors.append(f'{name}: {e}')
        print('HOLD',name,str(e),flush=True)
(D/'stock.json').write_text(json.dumps({'result':'HOLD' if errors else 'CANDIDATE','artifacts':rows,'errors':errors},indent=2)+'\n')
if errors: raise SystemExit('HOLD MOCKITO STOCK; see '+str(D))
print('GPOS_MOCKITO_STOCK_CANDIDATE_PASS 4/4')
print('LAB='+str(D))
