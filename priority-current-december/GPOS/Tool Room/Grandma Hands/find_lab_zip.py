from pathlib import Path
import hashlib, os, re, stat, json

def inspect(roots):
    result=[]; unavailable=[]
    for root in roots:
        try:
            with os.scandir(root) as entries:
                for i,e in enumerate(entries):
                    if i>=2000: raise ValueError('SCAN_LIMIT')
                    if not re.search(r'lab[-_ .]*bridge[-_ .]*01',e.name,re.I) or not e.name.lower().endswith('.zip'): continue
                    if not e.is_file(follow_symlinks=False): continue
                    fd=os.open(e.path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
                    with os.fdopen(fd,'rb') as f:
                        a=os.fstat(f.fileno())
                        if not stat.S_ISREG(a.st_mode) or a.st_size>100*1024*1024: raise ValueError('FILE_LIMIT_OR_TYPE')
                        h=hashlib.sha256()
                        for b in iter(lambda:f.read(1048576),b''): h.update(b)
                        z=os.fstat(f.fileno())
                        if (a.st_size,a.st_mtime_ns,a.st_ino)!=(z.st_size,z.st_mtime_ns,z.st_ino): raise ValueError('CHANGED')
                    result.append({'name':e.name,'shelf':root.name if root.name!='Downloads' else 'GPOS/Downloads','bytes':a.st_size,'sha256':h.hexdigest()})
        except (OSError,ValueError) as e: unavailable.append({'shelf':str(root),'reason':type(e).__name__ if isinstance(e,OSError) else str(e)})
    return {'matches':result,'unavailable':unavailable,'duplicate_count':len(result)-len({x['sha256'] for x in result})}

if __name__=='__main__':
    h=Path.home(); r=inspect([h/'storage/shared/Download',h/'storage/shared/GPOS/Downloads'])
    print(json.dumps(r,ensure_ascii=True))
    print('HANDS_FIND_HOLD' if r['unavailable'] else 'HANDS_FIND_PASS' if r['matches'] else 'HANDS_FIND_NOT_FOUND')
