"""Stage13E S9 one-boot launcher stager. NOT an unattended/remote-wake installer.
Requires separate Owner approval; does not remove STOP, start a worker or reboot.
The final one-shot ARM is created only after every source and integrity check passes.
"""
from pathlib import Path
import base64, hashlib, os, re, secrets, stat, sys, time, zlib

BLOB = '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'
GATE_PIN = '4865f04c7229bade5f019444448c2d8077d7db75ce8d456b9ed70a4a6a2fb967'
GATE_SIZE = 4999
HOME = Path.home()
A = HOME / 'GPOS' / 'Hands' / 'Auto'
B = HOME / '.termux' / 'boot'
D = B / '96-gpos-stage13e-oneboot-v01'
STOP = A / 'STOP'
ARM = A / 'OWNER_STAGE13E_ONE_BOOT'
SAFE = A / 'stage13d-safe-boot-probe-v01.receipt'
PINNED = {
  '97-gpos-stage13d-safe-probe-v01':('1baffd15e251b6768ae930daf93f176fdfc361d8019179c1f1dcf53181a9fd03',3112),
  '98-gpos-hands-job003-stage13d-v02':('45bf85e06f9c8aa5433b141812562e3f2b8c91eceba2ea96a810064a0bbec369',3335),
  '99-gpos-hands-job003':('a3dc233387d2d77b0e00baf4097490c5a6152786c307d46b44bbb27630ec1375',1942),
}
EMPTY = 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'

def hold(message):
    print('S9_STAGE13E_SETUP_HOLD=' + message, flush=True)
    raise SystemExit(45)

def good(p, sha, mode, size=None):
    return (p.is_file() and not p.is_symlink() and p.stat().st_uid == os.getuid()
            and stat.S_IMODE(p.stat().st_mode) == mode
            and (size is None or p.stat().st_size == size)
            and hashlib.sha256(p.read_bytes()).hexdigest() == sha)

def boot_stamp():
    try:
        v=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
        if re.fullmatch(r'[0-9a-fA-F-]{36}',v): return 'uuid:'+v
    except OSError:
        pass
    try:
        for line in Path('/proc/stat').read_text().splitlines():
            if line.startswith('btime '):
                v=line.split()[1]
                if re.fullmatch(r'[0-9]{9,}',v):return 'btime:'+v
    except (OSError,IndexError):
        pass
    hold('BOOT_STAMP_UNAVAILABLE')

for d in (HOME/'GPOS', HOME/'GPOS'/'Hands', A, HOME/'.termux', B):
    if not d.is_dir() or d.is_symlink() or d.stat().st_uid != os.getuid():hold('DIRECTORY')
if any(stat.S_IMODE(d.stat().st_mode) != 0o700 for d in (A,B)):hold('MODE')
if not good(STOP,EMPTY,0o600,0):hold('STOP_REQUIRED')
if (A/'LOCK').exists() or (A/'LOCK').is_symlink():hold('WORKER_ACTIVE')
for name in ('OWNER_BOOT_ENABLE','OWNER_BOOT_V02_ONE_SHOT','OWNER_STAGE13D_PROBE_ONCE','OWNER_STAGE13E_ONE_BOOT'):
    if (A/name).exists() or (A/name).is_symlink():hold('UNEXPECTED_ARM')
if D.exists() or D.is_symlink():hold('GATE_ALREADY_STAGED')
if set(p.name for p in B.iterdir()) != set(PINNED):hold('UNKNOWN_BOOT_ENTRY')
for name,(sha,size) in PINNED.items():
    if not good(B/name,sha,0o700,size):hold('EXISTING_HOOK_PIN')
if not SAFE.is_file() or SAFE.is_symlink() or SAFE.stat().st_uid != os.getuid() or stat.S_IMODE(SAFE.stat().st_mode) != 0o600:hold('SAFE_PROOF_FILE')
try:
    lines=SAFE.read_text().splitlines()
    if not lines or lines[0]!='S9_STAGE13D_SAFE_BOOT_PROBE=EXECUTED_STOP_PRESERVED':hold('SAFE_PROOF_STATUS')
    seen=[x[9:] for x in lines if x.startswith('POSTBOOT=')]
    if len(seen)!=1 or not re.fullmatch(r'(uuid:[0-9a-fA-F-]{36}|btime:[0-9]{9,})',seen[0]):hold('SAFE_PROOF_FORMAT')
except (UnicodeError,OSError):hold('SAFE_PROOF_READ')
current=boot_stamp()
if current != seen[0]:hold('NOT_PREVIOUS_VERIFIED_BOOT')
try: source=zlib.decompress(base64.b64decode(BLOB,validate=True))
except (ValueError,zlib.error):hold('ENCODING')
if len(source)!=GATE_SIZE or hashlib.sha256(source).hexdigest()!=GATE_PIN:hold('SOURCE_PIN')
# Stage in a new file, do not touch existing files.
try:
    fd=os.open(D,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o600)
    with os.fdopen(fd,'wb') as out:
        out.write(source);out.flush();os.fsync(out.fileno())
except OSError:hold('NO_CLOBBER_STAGE')
if not good(D,GATE_PIN,0o600,GATE_SIZE):hold('POST_STAGE_PIN')
D.chmod(0o700)
if not good(D,GATE_PIN,0o700,GATE_SIZE):hold('EXECUTABLE_PIN')
# One-shot approval is short-lived (30m), created LAST.
nonce=secrets.token_hex(16)
expires=int(time.time())+1800
line=f'OWNER_APPROVED_S9_STAGE13E_ONE_BOOT_V01 {current} {nonce} {expires}\n'.encode()
try:
    fd=os.open(ARM,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_NOFOLLOW',0),0o600)
    with os.fdopen(fd,'wb') as out:
        out.write(line);out.flush();os.fsync(out.fileno())
except OSError:hold('ONE_SHOT_ARM')
if ARM.read_bytes()!=line or not good(STOP,EMPTY,0o600,0):
    ARM.unlink(missing_ok=True)
    hold('FINAL_STOP_OR_ARM')
print('S9_STAGE13E_ONE_BOOT_GATE_STAGED_STOP_PRESERVED')
print('S9_STAGE13E_ONE_BOOT_ARMED_EXPIRES_30_MINUTES')
print('NEXT=REBOOT_S9_ONCE_FROM_SAMSUNG_POWER_MENU')
