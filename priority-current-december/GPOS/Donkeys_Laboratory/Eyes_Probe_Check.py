from pathlib import Path
import zipfile, hashlib, subprocess, sys, json, warnings
p=Path(__file__).parent
src=p/'GPOS_Eyes_LAB06_Unsigned_Recipe_SOURCE_DRAFT_2026-12-07.zip'
with zipfile.ZipFile(src) as z: data={n:z.read(n) for n in z.namelist()}
s=data['__main__.py'].decode(); old=s
s=s.replace("z.testzip() is None and set(z.namelist())==set(PINS)|{'__main__.py'}", "z.testzip() is None and len(z.namelist())==len(set(z.namelist())) and set(z.namelist())==set(PINS)|{'__main__.py'}")
s=s.replace("GPOS_Eyes_LAB02_unsigned.apk", "GPOS_Eyes_LAB06_unsigned.apk")
a=s.index('    for label,expected in '); b=s.index('    mins=',a)
s=s[:a]+'''    package_lines=[l for l in b.splitlines() if l.startswith('package:')]
    check(len(package_lines)==1,'package line count')
    for key,want in [('name','com.gpos.eyeslab.localqa'),('versionCode','1'),('versionName','0.1-localqa')]:
        values=re.findall(r"(?:^|\\s)"+key+r"='([^']*)'(?=\\s|$)",package_lines[0])
        check(values==[want],key+' mismatch')
    activity_lines=[l for l in b.splitlines() if l.startswith('launchable-activity:')]
    check(len(activity_lines)==1 and re.findall(r"(?:^|\\s)name='([^']*)'(?=\\s|$)",activity_lines[0])==['com.gpos.eyeslab.EyesLabActivity'],'activity mismatch')
    check(re.findall(r"^targetSdkVersion:'([^']+)'\\s*$",b,re.M)==['35'],'target SDK mismatch')
    check(not any(l.lstrip().startswith('uses-permission') for l in b.splitlines()),'badging permission')
'''+s[b:]
assert s!=old and s.count('SOURCE_DRAFT: native manufacture not admitted')==1
out=p/'Eyes_LAB06_Probe_R2.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for k,v in data.items():z.writestr(k,s.encode() if k=='__main__.py' else v)
base="package: name='com.gpos.eyeslab.localqa' versionCode='1' versionName='0.1-localqa'\nsdkVersion:'29'\ntargetSdkVersion:'35'\nlaunchable-activity: name='com.gpos.eyeslab.EyesLabActivity' label='' icon=''\n"
tree='E: manifest\n  E: uses-sdk\n    A: android:minSdkVersion(0x0101020c)=(type 0x10)0x1d\n    A: android:targetSdkVersion(0x01010270)=(type 0x10)0x23\n  E: application\n'
cases=[('normal',base,tree,True),('decimal',base,tree.replace('(type 0x10)0x1d','29').replace('(type 0x10)0x23','35'),True),('no-badging-min',base.replace("sdkVersion:'29'\n",''),tree,True),('wrong-min',base,tree.replace('0x1d','0x1c'),False),('wrong-target',base,tree.replace('0x23','0x22'),False),('wrong-resource-id',base,tree.replace('0101020c','0101020d'),False),('duplicate-sdk',base,tree+tree,False),('wrong-package',base.replace('com.gpos.eyeslab.localqa','com.gpos.wrong'),tree,False),('duplicate-package',base+"package: name='other'\n",tree,False),('duplicate-code',base.replace("versionCode='1'","versionCode='1' versionCode='2'"),tree,False),('duplicate-target',base+"targetSdkVersion:'34'\n",tree,False),('duplicate-activity',base+"launchable-activity: name='other'\n",tree,False),('permission-indent',base+'  uses-permission: name=\'android.permission.INTERNET\'\n',tree,False),('permission-tree',base,tree+'  E: uses-permission\n',False),('version-misplaced',base.replace(" versionCode='1'",'')+"other: versionCode='1'\n",tree,False)]
results={}
for name,code,archive in [('baseline',old,src),('repaired',s,out)]:
 env={'__name__':'source_review'};exec(compile(code,'__main__.py','exec'),env)
 rows=[]
 for n,b,x,want in cases:
  try:env['inspect_reports'](b,x); got=True
  except RuntimeError:got=False
  rows.append({'case':n,'expected':want,'actual':got,'pass':want==got})
 for kind,want in [('probe',True),('manufacture',False),('duplicate',False),('changed-pin',False)]:
  target=archive;args=['--probe'] if kind!='manufacture' else ['--manufacture-unsigned']
  if kind in ('duplicate','changed-pin'):
   target=p/f'{name}_{kind}.zip'
   with zipfile.ZipFile(archive) as zz,zipfile.ZipFile(target,'w') as dest:
    for k in zz.namelist():dest.writestr(k,zz.read(k)+(b'\n' if kind=='changed-pin' and k=='AndroidManifest.xml' else b''))
    if kind=='duplicate':
     with warnings.catch_warnings():warnings.simplefilter('ignore');dest.writestr('AndroidManifest.xml',zz.read('AndroidManifest.xml'))
  r=subprocess.run([sys.executable,'-I','-B',str(target),*args],capture_output=True,text=True,timeout=10)
  got=r.returncode==0;rows.append({'case':kind,'expected':want,'actual':got,'pass':want==got,'exit':r.returncode,'stdout':r.stdout.strip()})
 results[name]=rows
 print(name,sum(x['pass'] for x in rows),'/',len(rows),[x['case'] for x in rows if not x['pass']])
assert all(x['pass'] for x in results['repaired'])
with zipfile.ZipFile(out) as z:assert z.testzip() is None and all(z.read(n)==v for n,v in data.items() if n!='__main__.py')
report={'scope':'LOCAL_SOURCE_PROBE_AND_SYNTHETIC_REPORT_PARSER_ONLY','original_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'candidate_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'results':results,'unchanged_app_files':5,'manufacture':'HOLD','native':'NOT_RUN'}
(p/'Eyes_Probe_Receipt.json').write_text(json.dumps(report,indent=2)+'\n');print(report['candidate_sha256'])
