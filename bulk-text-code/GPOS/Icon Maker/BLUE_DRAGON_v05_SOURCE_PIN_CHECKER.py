#!/usr/bin/env python3
"""GPOS TOOL006/Reanimator: guarded source intake for ORIGINAL Blue Dragon 0.5.
Supports directory or zip input, Android Termux and desktop Python. No third-party deps.
This is NOT a replacement icon maker and cannot recreate missing source.
"""
import argparse, hashlib, json, os, pathlib, shutil, sys, tempfile, zipfile

# Source SHA-256 from existing Icon Maker CURRENT 95%-qualified receipt, 2026-10-03.
PINS = {
 'renderer.js': '4e120a95c9ae37e90ec7de2ca04d8c9c90427880f4555948a2bb8c0802cd1753',
 'composition.js': '3eea0b29b34e492f4dc17179b63caef2e4c60e674640631c3bd088e824bd4de6',
 'production-export.js': '16244a3f5f2771b8f5e1f9fab8f2b7e14160471933a96c4dc2bf4002b843e0b1',
 'family-system.js': 'ae1fb37d84776bdc686ad302ce441f41a312382cd82dd083639e5890bb88e46b',
 'cha-handoff.js': '49ddaf77b799f48ccfe7186085803bb79ddb262a975c284fad0edda1759f05b2',
 'concept-icons.js': '24434bec192917a55071a697ca4af9dc424bf07beddf364e5294555669f8638c',
 'main.js': '42250b34deacb64867ef5f866300283d7372e88f3b363ef0ec1b46da442432b2',
 'preload.js': '0cf870e7de1578573a309a9472212cd83198e2f3e9511e9993b252149c2743e3',
 'index.html': 'c375b58985f4b285ce38b3ab1a877fcfd93fbee642408c31500be0ce0f7623df'
}
# The exact 95% source hashes are fixed values; never accept a downgraded original.
assert len(PINS)==9 and all(len(v)==64 for v in PINS.values())

MAX_FILE=8*1024*1024
MAX_ARCHIVE=100*1024*1024

def digest(b): return hashlib.sha256(b).hexdigest()

def members(path):
 path=pathlib.Path(path)
 if path.is_dir():
  for p in path.rglob('*'):
   if p.is_symlink(): raise ValueError('Symlink in source tree: '+str(p))
   if p.is_file():
    rel=p.relative_to(path).as_posix()
    if len(rel.split('/'))>16: continue
    if p.stat().st_size>MAX_FILE: continue
    yield rel,p.read_bytes()
 elif path.is_file() and zipfile.is_zipfile(path):
  if path.stat().st_size>MAX_ARCHIVE:raise ValueError('Archive exceeds size limit')
  with zipfile.ZipFile(path) as z:
   for entry in z.infolist():
    if entry.is_dir(): continue
    rel=entry.filename.replace('\\','/')
    if rel.startswith('/') or '..' in rel.split('/') or len(rel.split('/'))>16:
     raise ValueError('Unsafe archive path: '+rel)
    if entry.file_size>MAX_FILE: continue
    with z.open(entry) as f: b=f.read(MAX_FILE+1)
    if len(b)>MAX_FILE: raise ValueError('Archive member too large')
    yield rel,b
 else: raise ValueError('Expected a directory or zip of original Blue Dragon sources')

def inspect(path, pins=None):
 pins=pins or PINS
 found={}
 for rel,b in members(path):
  name=rel.split('/')[-1]
  if name not in pins:continue
  found.setdefault(name,[]).append({'path':rel,'digest':digest(b),'bytes':len(b),'data':b})
 status={}
 for name,expected in pins.items():
  entries=found.get(name,[])
  exact=[x for x in entries if x['digest']==expected]
  status[name]={
   'status':'PINNED' if len(exact)==1 else 'MISSING' if not entries else 'AMBIGUOUS' if len(exact)>1 else 'WRONG_HASH',
   'seen': [{'path':x['path'],'sha256':x['digest']} for x in entries],
   'expected_sha256':expected,
  }
 is_complete=all(x['status']=='PINNED' for x in status.values())
 return status,{name:next(x['data'] for x in found[name] if x['digest']==pins[name]) for name in pins} if is_complete else {}

def run(path,dest,do_intake=False, pins=None):
 s,verified=inspect(path,pins)
 ok=bool(verified)
 report={'schema':'gpos.blue-dragon.v05-source-intake/1','project':'GPOS Blue Dragon original v0.5',
   'action':'source-intake' if do_intake else 'source-probe', 'original_95pct_verified':ok,
   'files':s,'status':'READY_TO_STAGE' if ok else 'HOLD_SOURCE_MISSING_OR_MISMATCH'}
 if do_intake:
  if not ok: report['stage']='REFUSED';return report
  dest=pathlib.Path(dest).expanduser().resolve()
  if dest.exists(): report['stage']='REFUSED_EXISTING_DESTINATION';return report
  dest.parent.mkdir(parents=True,exist_ok=True)
  temp=pathlib.Path(tempfile.mkdtemp(prefix='.blue_dragon_incoming_',dir=dest.parent))
  try:
   for name,b in verified.items():
    (temp/name).write_bytes(b)
    if digest((temp/name).read_bytes())!=(pins or PINS)[name]:raise ValueError('Unexpected write hash')
   (temp/'SOURCE_VALIDATED_RECEIPT.json').write_text(json.dumps({
     'original':'Blue Dragon v0.5 95pct source subset',
     'recorded_sha256':(pins or PINS),
     'boundary':'source intake only; editor runtime, complete source and Android port unproven'},indent=2)+'\n')
   temp.rename(dest)
   report['stage']='STAGED_READ_ONLY_CANDIDATE'
   report['destination']=str(dest)
  finally:
   if temp.exists():shutil.rmtree(temp)
 return report

def selftest():
 with tempfile.TemporaryDirectory() as t:
  p=pathlib.Path(t)
  fixtures={'renderer.js':b'original-demo-a','production-export.js':b'original-demo-b'}
  pins={name:digest(b) for name,b in fixtures.items()}
  src=p/'src';src.mkdir()
  for name,b in fixtures.items(): (src/name).write_bytes(b)
  a=run(src,p/'staged',True,pins)
  assert a['original_95pct_verified'] and a['stage']=='STAGED_READ_ONLY_CANDIDATE'
  assert all((p/'staged'/n).read_bytes()==b for n,b in fixtures.items())
  b=run(src,p/'staged',True,pins)
  assert b['stage']=='REFUSED_EXISTING_DESTINATION'
  (src/'renderer.js').write_bytes(b'tampered')
  c=run(src,p/'other',True,pins)
  assert not c['original_95pct_verified'] and c['stage']=='REFUSED' and not (p/'other').exists()
  with zipfile.ZipFile(p/'bad.zip','w') as z:z.writestr('../escape.js','no')
  try:inspect(p/'bad.zip',pins)
  except ValueError:pass
  else:raise AssertionError('Unsafe zip admitted')
  with zipfile.ZipFile(p/'good.zip','w') as z:
   for name,b in fixtures.items():z.writestr('v0.5/src/'+name,b)
  d=run(p/'good.zip',p/'fromzip',True,pins)
  assert d['stage']=='STAGED_READ_ONLY_CANDIDATE'
  return {'synthetic_selftest':'PASS','checks':['good directory -> staged','existing destination rejected','tamper rejected with no stage','unsafe zip rejected','good zip staged'], 'real_blue_dragon_source_tested':False}

if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--source',help='Existing v0.5/src directory or offline export .zip')
 ap.add_argument('--dest',default='~/GPOS/ToolRoom/BlueDragon_v0.5_original')
 ap.add_argument('--intake',action='store_true')
 ap.add_argument('--selftest',action='store_true')
 ap.add_argument('--receipt',help='Optional JSON output path')
 args=ap.parse_args()
 if not args.source and not args.selftest:ap.error('--source or --selftest required')
 try:r=selftest() if args.selftest else run(args.source,args.dest,args.intake)
 except Exception as e:r={'status':'FAIL','error':str(e)}
 payload=json.dumps(r,indent=2)+'\n'
 print(payload)
 if args.receipt:pathlib.Path(args.receipt).write_text(payload)
 sys.exit(0 if r.get('status')!='FAIL' else 2)
