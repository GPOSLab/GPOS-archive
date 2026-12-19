(
set -euo pipefail; umask 077
G="$HOME/GPOS"; H="$G/Hands"; K="$H/s9-core.key"
if [ ! -d "$G" ] || [ -L "$G" ] || [ ! -d "$H" ] || [ -L "$H" ] || [ ! -r "$K" ] || [ -L "$K" ]; then echo HOLD_PRIVATE_PATH; exit 1; fi
T="$(date +%s%3N)"; N="$(openssl rand -hex 16)"
S="$(printf 'GET\n/hands-s9/v03/bundle\n%s\n%s\n%s' "$T" "$N" e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | openssl dgst -sha256 -sign "$K" | openssl base64 -A)"
F="$(mktemp "$H/.hands-v03.XXXXXXXX")"; trap 'rm -f "$F"' EXIT
curl -fsS --max-time 25 -H 'x-core-device: core-d881358430718cbea4afcb19' -H "x-core-ts: $T" -H "x-core-nonce: $N" -H "x-core-signature: $S" -o "$F" 'https://jovkiokgorpwfblcmyce.supabase.co/functions/v1/gpos-core/hands-s9/v03/bundle'
python - "$F" "$G" <<'PY'
import sys,os,io,json,hashlib,zipfile
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes(); root=Path(sys.argv[2]); base=root/'LocalTools'; dest=base/'Hands_v0_3'
def sha(b): return hashlib.sha256(b).hexdigest()
def hold(reason): raise SystemExit('HOLD_'+reason)
if sha(raw)!='62f80820db0f96522d48ce05467c07a9051332d512b21c8a94814380dfd11caf': hold('BUNDLE_HASH')
expected={'hands_panel_v0_3.py':('41501f85a4343151ab8109f198a583899a71bf13cea20620c6608d1fb71ddcd2',21544),'gpos_files_v1_1.py':('f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e',11509),'voice_controls_v0_2.js':('af0ac21b2dbbd019b1a91b1d085025cf1c9a8253318a88189dd8fcf64c65c931',4307)}
with zipfile.ZipFile(io.BytesIO(raw)) as z:
 if z.testzip() or set(z.namelist())!=set(expected)|{'manifest.json'}: hold('ZIP_ENTRIES')
 m=json.loads(z.read('manifest.json'))
 if m.get('schema')!='gpos/grandma-hands-v03/source-bundle/1' or m.get('device_id')!='core-d881358430718cbea4afcb19': hold('MANIFEST')
 data={}
 for name,(fingerprint,size) in expected.items():
  info=z.getinfo(name); content=z.read(name)
  if info.file_size!=size or (info.external_attr>>16)&0o170000!=0o100000 or sha(content)!=fingerprint or m.get('files',{}).get(name)!={'sha256':fingerprint,'size':size}: hold('SOURCE_'+name)
  data[name]=content
if base.is_symlink() or (base.exists() and not base.is_dir()) or dest.exists() or dest.is_symlink(): hold('TARGET_EXISTS_OR_LINK')
base.mkdir(mode=0o700,exist_ok=True)
if base.is_symlink() or not base.is_dir(): hold('PARENT')
dest.mkdir(mode=0o700)
for name,content in data.items():
 fd=os.open(dest/name,os.O_CREAT|os.O_EXCL|os.O_WRONLY|getattr(os,'O_NOFOLLOW',0),0o600)
 with os.fdopen(fd,'wb') as out: out.write(content)
 if sha((dest/name).read_bytes())!=expected[name][0]: hold('WRITTEN_HASH')
print('S9_HANDS_V03_STAGED_ONLY_NO_SERVER')
PY
)
