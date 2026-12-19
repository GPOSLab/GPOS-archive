from pathlib import Path
import hashlib,json,os,shutil

def stage(home):
    def need(ok,msg):
        if not ok: raise ValueError(msg)
    def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
    labs=list((home/'GPOS/LilBaker').glob('EyesLab02_*'))
    need(len(labs)==1,'LAB_COUNT')
    d=labs[0]/'Eyes_TEST_Signing/Resume_FIX05'
    p=d/'GPOS_Eyes_LAB03_TEST_SIGNED.apk'
    r=json.loads((d/'receipt.json').read_text())
    need(r['scope']=='EYES_TEST_SIGNING_ONLY' and r['apk']==str(p) and r['installation']=='HOLD' and r['runtime']=='NOT_RUN','RECEIPT')
    need(p.is_file() and not p.is_symlink() and p.stat().st_size==r['size'] and sha(p)==r['sha256'],'APK_HASH')
    dest=home/'storage/shared/GPOS/APKs'/p.name
    need(dest.parent.is_dir(),'SHELF_MISSING')
    need(not os.path.lexists(dest),'DEST_EXISTS')
    with p.open('rb') as a,dest.open('xb') as b:
        shutil.copyfileobj(a,b); b.flush();os.fsync(b.fileno())
    need(sha(dest)==r['sha256'] and sha(p)==r['sha256'],'COPY_HASH')
    return dest
if __name__=='__main__':
    try: stage(Path.home());print('EYES_LAB04_READY_TO_INSTALL')
    except Exception as e: print('EYES_LAB04_HOLD',type(e).__name__,str(e));raise SystemExit(1)
