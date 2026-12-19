from pathlib import Path
import hashlib,base64,zlib,sys
H="a5d097e6b2cafcfede232c319e38d0618b41ff1220896b8794a28024316ca16e"
B="""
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
xpRu638LuOeE
"""
def recover(d):
    matches=[]
    if d.is_dir():
        for p in sorted(d.iterdir()):
            try:
                if p.is_file() and p.stat().st_size==6220:
                    data=p.read_bytes()
                    if hashlib.sha256(data).hexdigest()==H: matches.append((p,data))
            except OSError: continue
    return (len(matches),matches[0][1] if matches else zlib.decompress(base64.b64decode(B)))
if __name__=='__main__':
    if sys.flags.optimize: raise SystemExit('HOLD: Python optimization enabled')
    n,data=recover(Path.home()/'storage/downloads')
    if len(data)!=6220 or hashlib.sha256(data).hexdigest()!=H: raise SystemExit('HOLD: wrong recipe bytes')
    print('MATCHES:',n,'SOURCE:', 'DOWNLOAD' if n else 'EMBEDDED EXACT COPY',flush=True)
    exec(compile(data,'MayyaR8_06D.py','exec'),{'__name__':'__main__'})
