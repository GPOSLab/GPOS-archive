import hashlib, json, os, shutil, tempfile, sys, zipfile
from pathlib import Path
D=Path('/mnt/data'); out=D/'GPOS_06F_FIX05_IntegratedTrial.py'; prior=D/'GPOS_06F_Publication_FIX05.py'
def load(p):
 m={'__file__':str(p),'__name__':'local_test_only'};exec(compile(p.read_bytes(),str(p),'exec'),m);return m
n=load(out);f=load(prior);sha=n['sha'];checks=[]
def ok(t):checks.append(t);print(t,flush=True)
def reject(fn):
 try:fn()
 except RuntimeError:return
 raise AssertionError('negative accepted')
os.umask(0o077)
with tempfile.TemporaryDirectory(prefix='gpos-integrated-local-') as tmp:
 t=Path(tmp);d=t/'stock';shutil.copytree(D/'GPOS06F_FIX04',d);a=d/'gpos_keydrainer_FIX04_SOURCE_ONLY.py';fx=t/'fix';fx.mkdir();_,h,c,j=f['prepare'](a,fx);r={'checks':n['FIX05_CHECKS'],'prior_cleanup':True,'helper_sha256':sha(h),'candidate_sha256':sha(c),'c_sha256':sha(j)}
 m,extra=n['load_fix05'](d,fx,r);assert m['_GPOSKEY1_SOURCE_ROOT']==d and m['__file__']==str(c);ok('Exact FIX05 reconstruction and split source/helper binding')
 bad=dict(r,helper_sha256='0'*64);reject(lambda:n['load_fix05'](d,fx,bad));ok('Wrong helper pin rejected')
 bad=dict(r,checks=[]);reject(lambda:n['load_fix05'](d,fx,bad));ok('Missing fixture receipt evidence rejected')
 original=c.read_bytes();c.write_bytes(original+b'\n# mutant\n');bad=dict(r,candidate_sha256=sha(c));reject(lambda:n['load_fix05'](d,fx,bad));c.write_bytes(original);ok('Unauthorized candidate delta rejected even with matching candidate hash')
 w=t/'work';w.mkdir(mode=0o700);cls,bc=m['_gposkey1_compile'](w);alias,pin,k,ks=n['crypto'](m,w,cls,bc);assert len(pin)==64;ok('Recovered FIX05 source root compiles; real synthetic crypto harness passes')
 s=t/'shelf';s.mkdir(mode=0o700);src=w/'fixture';src.write_bytes(b'NONSECRET fixture');dst=s/'published';m['_f04_publish'](src,dst,sha(src));assert sha(dst)==sha(src);ok('Exact loaded FIX05 publishes nonsecret fixture')
 try:m['_f04_publish'](src,dst,sha(src))
 except m['Hold']:pass
 else:raise AssertionError('collision accepted')
 assert sha(dst)==sha(src);ok('Existing published output unchanged on collision')
 d2=s/'fsync-uncertain';real=os.fsync;count=0
 def injected(fd):
  global count
  count+=1
  if count==2:raise OSError('injected directory fsync error')
  return real(fd)
 try:
  os.fsync=injected
  try:m['_f04_publish'](src,d2,sha(src))
  except OSError:pass
  else:raise AssertionError('injected fsync not rejected')
 finally:os.fsync=real
 assert sha(d2)==sha(src) and not list(s.glob('.gpos-publish-*'));ok('Injected post-commit fsync error leaves complete output intact')
 assert all(sha(d/nm)==v for nm,v in n['P'].items()) and all(sha(p)==v for p,v in extra.items());ok('All original stock and FIX05 inputs unchanged')
assert not Path(tmp).exists();ok('Disposable workspace removed')
r={'scope':'local Linux component tests; not Android signing or full main execution','recipe_sha256':sha(out),'checks':checks,'count':len(checks),'not_run':['Android API28/29 integrated APK signing','production enrollment','real custody','hard power loss','hostile same-UID manipulation']};(D/'GPOS_06F_FIX05_Integrated_LocalReceipt.json').write_text(json.dumps(r,indent=2)+'\n')
