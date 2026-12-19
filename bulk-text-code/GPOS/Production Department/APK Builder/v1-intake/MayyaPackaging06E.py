from pathlib import Path
import hashlib, json, struct, tempfile, zipfile
L=Path.home()/'GPOS/LilBaker'
PIN='9ac957da1c2b5062b0247c4afdaf732365b40290a8d84d9f07c7d5ff81de2244'
def sha(b): return hashlib.sha256(b).hexdigest()
def need(ok,msg):
    if not ok: raise SystemExit('HOLD '+msg)
def inspect(b):
    need(len(b)>=64 and b[:6]==b'\x7fELF\x02\x01','ELF64 LE')
    need(struct.unpack_from('<HH',b,16)==(3,183),'ARM64 shared ELF')
    off=struct.unpack_from('<Q',b,32)[0]
    size,count=struct.unpack_from('<HH',b,54)
    need(size==56 and count>0 and off>=64 and off+size*count<=len(b),'program headers')
    loads=[]
    for i in range(count):
        t,flags,o,v,pa,fs,ms,a=struct.unpack_from('<II6Q',b,off+i*size)
        if t==1:
            need(o+fs<=len(b) and fs<=ms,'LOAD bounds')
            loads.append((a,(o-v)%16384==0))
    need(bool(loads),'no LOAD segments')
    return {'alignments':[a for a,c in loads],'pass':all(a>=16384 and a&(a-1)==0 and c for a,c in loads)}
def fixtures():
    b=bytearray(120); b[:6]=b'\x7fELF\x02\x01'
    struct.pack_into('<HH',b,16,3,183)
    struct.pack_into('<Q',b,32,64); struct.pack_into('<HH',b,54,56,1)
    struct.pack_into('<II6Q',b,64,1,5,0,0,0,120,120,16384)
    need(inspect(b)['pass'],'good fixture')
    struct.pack_into('<Q',b,112,4096)
    need(not inspect(b)['pass'],'4K mutant')
    struct.pack_into('<Q',b,112,16384); struct.pack_into('<Q',b,80,4096)
    need(not inspect(b)['pass'],'offset mutant')
    print('ELF CHECKER FIXTURES 3/3',flush=True)
def main():
    fixtures()
    p=L/'Bundle06B_1cC25Q'; r=json.loads((p/'receipt.json').read_text())
    a=(p/r['aab']).resolve()
    need(a.is_relative_to(p.resolve()) and r['result']=='PASS','bundle receipt')
    data=a.read_bytes(); need(sha(data)==r['sha256']==PIN,'bundle pin')
    pins={'libgposnative03.so':'f65ba474c3d8b851457f43ea3aaf17d95744e018d00e152a4b31515c98e50644','libc++_shared.so':'05bef9d3901910c3ff8ab450b03bc8b28383d363a2290f2f7b9aed7331ea6ff7'}
    results={}
    with zipfile.ZipFile(a) as z:
        for n,h in pins.items():
            b=z.read('base/lib/arm64-v8a/'+n); need(sha(b)==h,n+' pin')
            v=inspect(b); results[n]=v
            print(n, 'LOAD',','.join(hex(x) for x in v['alignments']), 'PASS' if v['pass'] else 'HOLD')
    need(sha(a.read_bytes())==PIN,'bundle changed')
    ok=all(v['pass'] for v in results.values())
    d=Path(tempfile.mkdtemp(prefix='Packaging06E_',dir=L))
    (d/'receipt.json').write_text(json.dumps({'project':'Lil Baker / Donkey Test #1','version':'06E-ELF','aab_sha256':PIN,'fixture_checks':3,'results':results,'static_load_alignment':'PASS' if ok else 'HOLD','release':'OWNER_HOLD','not_run':['RELRO','generated APK ZIP alignment','16KB device runtime','signing','installation']},indent=2)+'\n')
    print('GPOS_06E_ELF_LOAD_AUDIT_DONE', 'PASS' if ok else 'HOLD'); print('LAB='+str(d))
if __name__=='__main__': main()
