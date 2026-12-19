from pathlib import Path
import hashlib, importlib.util, os, secrets, stat, sys, time, urllib.request, subprocess

H = Path.home() / 'GPOS' / 'Hands'
A = H / 'Auto'
C = H / 's9_job003_core_client_v01.py'
D = A / 's9_stage13c_supervised_start_v01.sh'
P = '/hands-s9/ppf/v03/s9_stage13c_supervised_start_v01.sh'
DEVICE = 'core-d881358430718cbea4afcb19'
CLIENT_SHA = '003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799'
PIN = '9921d659e87d4b869e87e3a04560c0e0cd940a2f72880cf4789c28e3a1a91d51'

def hold(reason):
    print('S9_STAGE13C_HOLD=' + reason, flush=True)
    sys.exit(45)

def good(f, digest, size, mode):
    return (not f.is_symlink() and f.is_file() and
            f.stat().st_size == size and stat.S_IMODE(f.stat().st_mode) == mode and
            hashlib.sha256(f.read_bytes()).hexdigest() == digest)

if not A.is_dir() or A.is_symlink() or stat.S_IMODE(A.stat().st_mode) != 0o700:
    hold('AUTO_DIRECTORY')
s = A / 'STOP'
if (not s.is_file() or s.is_symlink() or s.stat().st_size or
        stat.S_IMODE(s.stat().st_mode) != 0o600):
    hold('STOP_REQUIRED')
if any((A/x).exists() or (A/x).is_symlink() for x in ('LOCK', 'OWNER_BOOT_ENABLE')):
    hold('WORKER_ACTIVE_OR_BOOT_ENABLED')
if not good(C, CLIENT_SHA, 7464, 0o600):
    hold('ORIGINAL_CLIENT_PIN')
if D.exists() or D.is_symlink():
    if not good(D, PIN, 4942, 0o600):
        hold('EXISTING_LAUNCHER_COLLISION')
else:
    spec = importlib.util.spec_from_file_location('gpos_original_s9', C)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    if m.DEVICE != DEVICE:
        hold('DEVICE_IDENTITY')
    try:
        key = m.private_key_location(Path.home())
        ts = str(int(time.time() * 1000))
        nonce = secrets.token_hex(16)
        sig = m.signature('GET', P, b'', ts, nonce, key)
        req = urllib.request.Request(m.CORE + P, headers={
            'x-core-device': DEVICE, 'x-core-ts': ts,
            'x-core-nonce': nonce, 'x-core-signature': sig})
        with urllib.request.build_opener(m.NoRedirect()).open(req, timeout=20) as reply:
            if reply.status != 200 or reply.headers.get('x-gpos-source-sha256') != PIN:
                hold('SIGNED_SOURCE_RESPONSE')
            data = reply.read(4943)
    except (OSError, ValueError, TimeoutError, urllib.error.URLError, m.Hold):
        hold('SIGNED_GET')
    if len(data) != 4942 or hashlib.sha256(data).hexdigest() != PIN:
        hold('DOWNLOAD_PIN')
    try:
        fd = os.open(D, os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, 'O_NOFOLLOW', 0), 0o600)
        with os.fdopen(fd, 'wb') as out:
            out.write(data)
    except OSError:
        hold('NO_CLOBBER')
    if not good(D, PIN, 4942, 0o600):
        hold('POST_STAGE_PIN')
print('S9_STAGE13C_SHORT_STARTER_STAGED', flush=True)
print('FUTURE_COMMAND=bash ~/GPOS/Hands/Auto/s9_stage13c_supervised_start_v01.sh', flush=True)
sys.exit(subprocess.run(['bash', str(D)], check=False).returncode)
