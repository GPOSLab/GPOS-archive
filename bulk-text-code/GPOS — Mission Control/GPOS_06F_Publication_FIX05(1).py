from pathlib import Path
import hashlib,json,os,shutil,subprocess,tempfile
A='eb7ce3dbd535c194f9ad70b4a94929bc03cab0dd65ec6a42744351938e7c9c47'
C=r'''#define _GNU_SOURCE
#include <unistd.h>
#include <sys/syscall.h>
#include <fcntl.h>
#include <errno.h>
#include <stdio.h>
#ifndef SYS_renameat2
#error renameat2 syscall not available in headers
#endif
int main(int argc,char **argv){
 if(argc!=3)return 2;
 if(syscall(SYS_renameat2,AT_FDCWD,argv[1],AT_FDCWD,argv[2],1U)==0)return 0;
 int e=errno; fprintf(stderr,"renameat2 errno=%d\n",e); return e==EEXIST?17:3;
}'''
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def prepare(a,d):
    need(sha(a)==A,'original adapter pin')
    c=d/'rename_noreplace.c';c.write_text(C);helper=d/'rename_noreplace'
    q=subprocess.run(['clang','-Wall','-Wextra','-Werror','-O2',str(c),'-o',str(helper)],capture_output=True,text=True,timeout=60)
    (d/'compile.log').write_text(q.stdout+q.stderr);need(q.returncode==0,'native helper compile failed')
    s=a.read_text();old='        os.link(name, output, follow_symlinks=False)'
    new='''        helper = Path(__file__).with_name('rename_noreplace')
        check(sha(helper) == _F05_HELPER_SHA, 'HELPER_PIN_MISMATCH')
        q = subprocess.run([str(helper), str(name), str(output)], capture_output=True, text=True, timeout=30)
        check(q.returncode != 17, 'OUTPUT_EXISTS')
        check(q.returncode == 0, 'ATOMIC_NOREPLACE_HOLD '+q.stderr.strip()[:100])'''
    need(s.count(old)==1 and s.count('    finally: os.unlink(name)')==1,'patch anchors')
    s=s.replace(old,new).replace('    finally: os.unlink(name)','    finally: Path(name).unlink(missing_ok=True)')
    s=s.replace('def _f04_publish(source, output, expected):', '_F05_HELPER_SHA = '+repr(sha(helper))+'\n\ndef _f04_publish(source, output, expected):',1)
    f=d/'gpos_keydrainer_FIX05_SOURCE_ONLY.py';f.write_text(s)
    m={'__name__':'publication_fixture_only','__file__':str(f)};exec(compile(s,str(f),'exec'),m)
    return m,helper,f,c
def fixtures(m,h,d):
    w=d/'fixtures';w.mkdir(mode=0o700);src=w/'source';dst=w/'published';src.write_bytes(b'PUBLIC FIXTURE A\n');pin=sha(src)
    pub=m['_f04_publish'];Hold=m['Hold'];checks=[]
    def reject(fn):
        try:fn()
        except Hold:return
        raise RuntimeError('negative accepted')
    def done(t):checks.append(t);print(t,flush=True)
    pub(src,dst,pin);need(sha(dst)==pin and sha(src)==pin,'publish pin');done('PUBLISH / SOURCE UNCHANGED PASS')
    reject(lambda:pub(src,dst,pin));need(sha(dst)==pin,'collision changed output');done('EXISTING OUTPUT REFUSED PASS')
    wrong=w/'wrong';reject(lambda:pub(src,wrong,'0'*64));need(not wrong.exists(),'bad pin published');done('WRONG HASH REFUSED PASS')
    a=w/'race-a';b=w/'race-b';dest=w/'race-out';a.write_bytes(b'A');b.write_bytes(b'B')
    x=subprocess.Popen([str(h),str(a),str(dest)],stdout=subprocess.PIPE,stderr=subprocess.PIPE);y=subprocess.Popen([str(h),str(b),str(dest)],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    x.communicate(timeout=30);y.communicate(timeout=30)
    need(sorted([x.returncode,y.returncode])==[0,17],'native collision return codes');winner=a if x.returncode==0 else b;loser=b if x.returncode==0 else a
    need(not winner.exists() and loser.is_file() and dest.read_bytes()==(b'A' if winner==a else b'B') and loser.read_bytes()==(b'B' if winner==a else b'A'),'race bytes');done('CONCURRENT NOREPLACE PASS')
    need(not list(w.glob('.gpos-publish-*')),'partial retained');done('NO PARTIAL OUTPUT PASS')
    return checks
def main():
    os.umask(0o077);H=Path.home().resolve()/'GPOS/LilBaker';rows=[]
    for p in H.glob('KeyGen06FStock_*/Native06F_*/receipt.json'):
        r=json.loads(p.read_text())
        if r.get('failed_stage')=='atomic publication' and r.get('adapter_sha256')==A and r.get('result')=='HOLD':rows.append((p,r))
    need(len(rows)==1,'unique prior receipt');p,r=rows[0];d=p.parent;s=d.parent
    need(r.get('synthetic_workspace_removed') is True and not list(d.glob('.synthetic-*')),'prior cleanup')
    need('VALID ZIP TAMPER REJECTED API28/29' in r['checks'],'prior signature evidence')
    need(not list(d.glob('PublicationFIX05_*')),'prior FIX05 exists; diagnose')
    a=s/'gpos_keydrainer_FIX04_SOURCE_ONLY.py';stock=json.loads((s/'receipt.json').read_text())
    need(stock.get('s9') is True and stock.get('result')=='PASS' and stock['stock'][a.name]==A and len(stock['stock'])==7 and len(stock['classes'])==6,'stock receipt')
    protected={p:sha(p),s/'receipt.json':sha(s/'receipt.json'),**{s/n:h for n,h in stock['stock'].items()},**{s/'compile/classes'/n:h for n,h in stock['classes'].items()}}
    sdk=H/'DoorbellSDK_FIX03_r65g5u84/sdk/platforms/android-35/android.jar';protected[sdk]=r['sdk_sha256']
    for n in ('verify-api28.log','verify-api29.log','mutant-api28.log','mutant-api29.log'):protected[d/n]=sha(d/n)
    need(all(sha(k)==v for k,v in protected.items()),'protected pins');need(shutil.which('clang'),'clang missing')
    out=Path(tempfile.mkdtemp(prefix='PublicationFIX05_',dir=d));print('LAB='+str(out),flush=True)
    rec={'result':'HOLD','parent_receipt_sha256':protected[p],'prior_cleanup':True,'scope':'nonsecret fixture only; no APK signing','checks':[]}
    try:
        m,h,f,c=prepare(a,out);rec.update(helper_sha256=sha(h),candidate_sha256=sha(f),c_sha256=sha(c))
        rec['checks']=fixtures(m,h,out)
        need(all(sha(k)==v for k,v in protected.items()),'protected pins changed')
        rec['result']='PASS';print('PROTECTED STOCK / CLASS / SDK PINS UNCHANGED')
    except Exception as e:
        rec['reason']=str(e)[:200];print('HOLD:',type(e).__name__,rec['reason']);raise
    finally:(out/'receipt.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('GPOS_06F_PUBLICATION_FIX05_FIXTURE_PASS',flush=True)
if __name__=='__main__':main()
