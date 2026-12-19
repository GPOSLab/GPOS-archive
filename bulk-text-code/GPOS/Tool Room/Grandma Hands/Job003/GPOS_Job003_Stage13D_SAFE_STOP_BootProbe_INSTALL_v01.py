BLOB='eNq9Vm1v2kgQ/u5fMXWhJLpz/MqLw1HJgFuiEIzASa/X5tDaXhc3YCPbkJyS3G+/2TUQIEl70kknJIud3Xlmdl6enbdv5IDkpPj4yfwkp+l8eSeH0Yxm8jJLZS+KZY9kU+EtjHPyjap6F5KYSnk0pxCTPFpR8JIkl6J4lfi4TmJYpIlHT2DgQEp9iidSyHKS5pCkMHadIYrnyYrMToSM5iDRZQKLaEFDEs2E5ZxkN6DU6wK9WySoM7TcXkv8F26eytlfWU7ne//v2KLEMETBaomlnnNhyx+HzljukTjIZGuZJ6LQ3uxsgNmNUGF0gRuW7Hwa2KPJ2LU+2nj9yXDktO2JM+jYosCuw8+wP6Iwsjv22dDlkqwIVyBlJKQSjxEPjLRS1BMemAXacPpdPN2WTVP6tkgyacrckr4nnqLootB1RhfWwC1ONJ6fkLZGVoomCtNkFhwd32MCojgPoTI2D73uMXvl7GtcAbGkivD+ndYEehflYOhNeBQWURxThiEAfAEpLE5dw7t3uHwDUv9JwE+IpSN0AZPoQ6W8PC2TAvdYhBbbiwKQlsenJf1AZUq0ai1bzgu0B/CXCBFABX9SqK61NVQSHgUWuQkamS8Kt2ZYZjNYtUQRPPygJAqZrynIGF+fZV6+oWlMZ3KKoUrmPJsTdOW6CfmUxqgBTL90hPX6UyXtvRzQlRwvZzN4eIA8XdJjkUMws+w6K3T3b/jziyKZRAot6YN0fa/XHktwvTa4zcdyGQWn5azClZrYBvkyjUFpQhghIv94zC9yewOVktpqiR7rMxHuOQKUtCbL1WNl4zUL/WsObtzznty7vjd/fckvbmXtmPfcsfVSxWS8hW6UkXROA5gmyU0GJKUQxTTNT8CdRhmwlgSfxHGS494cojyjs/BE2FYPNhUrBvSUVSvgctI/G5zjAYnubfOqVIQQSSNAE7DTvCI862QmsrbydR+zdRvvEyRFOQe4Dg7LOdh1p3uGLew6o88CKsVUeKXCrcMKryvK3q0uXWdy4XTt1wDaPwFoO45bABQdiSc5w0CF6p7iG4ZmNkJf9VXDJKEXGn7DNGuhZ2qGVifUUKlRM0zP1A2fGGbVNFWv3qhqXqNarUBNUbZ2GOhkgLbG1ge7SBLPgtx3OueHkXqSbtQ/OaNzpEYm3lUuCJPfwR5Y7b79HOnFIxtYJKm19BXUK0VDArYn457j/hD78ODGApNjqT1FF01icIke+Jqu6416oAX1uqdQRfFIaChm3TAVv0pqalWrN2q+rtQDo+YZhud5Wr2mK9RX9ToGt74TXHaNnuOcT4ZngydLa05Ha0bVCxtVqtRC028QUjV03VMNtaEiOWpUDzFfvqniS+ERjRKzRhqqotQMonge9fWauW9tjcuNbaO2fpAOY7Qj3qivRZOO0++fjc8cBsL5f92ReyHeEb3cH3jgoMBrBx2Cfc/rO6UkYOQ9Ix6dgUex33GwSGKfwm8bU7tKH9g1Xd5XXIVZqRQZt4b4yF3Z3Ql797CeixIoHr4rRa0cmO84A9ceIBRnSW64oMojztOHfP5QsOSWR48Zke4B4lt7MSzg+AX23gXE0B6fqQzYGCHEyS2j/aeX7ljcZwKOPLkcWFfWWX/dF8zIrQhvWjveP4EPnMnI5rpd20VKs7vI3U5MIZsm+Sn4SYzPL93E+zaN8ij+xia3JGxCTNnMxqc0WkxsyWaEI3CbpPhSnghI7pL0UoYwruPLC1s4Aj7edZovziMHCWrZv9udS5clj1HScGSP7RHm8ms8LO7Bpxake3e74LHj/y7dznao2YRiHZ5tKjC+OD5SrEWo/FL+LJXnUjlwy73T8sVpefxHBUP+frczjp93xsi23P+FkDs9a/ARM/ZKd218/HGHbdwuXpH/koGK8A9vSnKn'
SHA='1baffd15e251b6768ae930daf93f176fdfc361d8019179c1f1dcf53181a9fd03'
from pathlib import Path
import os, stat, hashlib, base64, zlib, secrets, re, sys
H=Path.home(); A=H/'GPOS/Hands/Auto'; B=H/'.termux/boot'
D=B/'97-gpos-stage13d-safe-probe-v01'
ARM=A/'OWNER_STAGE13D_PROBE_ONCE'
RECEIPT=A/'stage13d-safe-boot-probe-v01.receipt'
EMPTY='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
SOURCES={
 '98-gpos-hands-job003-stage13d-v02':('45bf85e06f9c8aa5433b141812562e3f2b8c91eceba2ea96a810064a0bbec369',3335),
 '99-gpos-hands-job003':('a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375',1942),
}
def hold(x):
 print('S9_STAGE13D_SAFE_PROBE_HOLD='+x,flush=True);sys.exit(45)
def good(p,sha,size,mode):
 return p.is_file() and not p.is_symlink() and p.stat().st_uid==os.getuid() and p.stat().st_size==size and stat.S_IMODE(p.stat().st_mode)==mode and hashlib.sha256(p.read_bytes()).hexdigest()==sha
def boot_stamp():
 try:
  v=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
  if re.fullmatch('[0-9a-fA-F-]{36}',v):return 'uuid:'+v
 except OSError:pass
 try:
  for line in Path('/proc/stat').read_text().splitlines():
   if line.startswith('btime '):
    value=line.split()[1]
    if re.fullmatch('[0-9]{9,}',value):return 'btime:'+value
 except (OSError,IndexError):pass
 hold('BOOT_STAMP_UNAVAILABLE')
for p in (H/'GPOS',H/'GPOS/Hands',A,H/'.termux',B):
 if not p.is_dir() or p.is_symlink() or p.stat().st_uid!=os.getuid():hold('DIRECTORY')
for p in (A,B):
 if stat.S_IMODE(p.stat().st_mode)!=0o700:hold('DIR_MODE')
if not good(A/'STOP',EMPTY,0,0o600):hold('STOP_REQUIRED')
if any((A/x).exists() or (A/x).is_symlink() for x in ('LOCK','OWNER_BOOT_ENABLE','OWNER_BOOT_V02_ONE_SHOT','OWNER_STAGE13D_PROBE_ONCE')):hold('ACTIVATION_PRESENT')
if D.exists() or D.is_symlink() or RECEIPT.exists() or RECEIPT.is_symlink():hold('PROBE_ALREADY_STAGED')
if set(p.name for p in B.iterdir()) != set(SOURCES):hold('UNKNOWN_BOOT_HOOKS')
for name,(sha,size) in SOURCES.items():
 if not good(B/name,sha,size,0o700):hold('ORIGINAL_HOOK_PIN')
preboot=boot_stamp()
try: src=zlib.decompress(base64.b64decode(BLOB,validate=True))
except Exception:hold('ENCODING')
if len(src)!=3112 or hashlib.sha256(src).hexdigest()!=SHA:hold('SOURCE_PIN')
try:
 fd=os.open(D,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o600)
 with os.fdopen(fd,'wb') as f:
  f.write(src);f.flush();os.fsync(f.fileno())
except OSError:hold('PROBE_STAGE')
if not good(D,SHA,3112,0o600):hold('POST_STAGE_PIN')
D.chmod(0o700)
if not good(D,SHA,3112,0o700):hold('EXEC_MODE')
nonce=secrets.token_hex(16)
line=f'OWNER_APPROVED_S9_SAFE_BOOT_PROBE_V01 {preboot} {nonce}\n'.encode()
try:
 fd=os.open(ARM,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o600)
 with os.fdopen(fd,'wb') as f:
  f.write(line);f.flush();os.fsync(f.fileno())
except OSError:hold('ONE_SHOT_MARKER')
if ARM.read_bytes()!=line or not good(A/'STOP',EMPTY,0,0o600):
 ARM.unlink(missing_ok=True)
 hold('FINAL_STOP_OR_MARKER')
print('S9_STAGE13D_SAFE_BOOT_PROBE_STAGED_STOP_PRESERVED')
print('S9_STAGE13D_ONE_REBOOT_PROBE_ARMED_NO_RECEIVER')
print('NEXT=REBOOT_S9_ONCE_FROM_SAMSUNG_POWER_MENU')
