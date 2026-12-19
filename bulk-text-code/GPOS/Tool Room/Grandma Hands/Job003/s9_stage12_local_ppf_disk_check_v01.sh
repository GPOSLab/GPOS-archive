python - <<'PY'
from pathlib import Path
import hashlib, importlib.util, stat, uuid

home = Path.home()
a = home / 'GPOS/Hands/Auto'
p = home / 'GPOS/Hands/PPF_v0_1'
handler = p / 'gpos_s9_ppf_selfinspect_v02.py'
ppf = p / 'ppf.py'
stop = a / 'STOP'

def hold(why):
    print('S9_STAGE12_LOCAL_HOLD=' + why)
    raise SystemExit(45)

def pinned(path, sha, size):
    return (path.is_file() and not path.is_symlink() and
            path.stat().st_size == size and
            hashlib.sha256(path.read_bytes()).hexdigest() == sha)

if any(not d.is_dir() or d.is_symlink() for d in (home/'GPOS', home/'GPOS/Hands', a, p)):
    hold('WORKSHOP_PATH')
if not stop.is_file() or stop.is_symlink() or stop.stat().st_size != 0 or stat.S_IMODE(stop.stat().st_mode) != 0o600:
    hold('STOP_REQUIRED')
if any(f.exists() or f.is_symlink() for f in (a/'LOCK', a/'OWNER_BOOT_ENABLE')):
    hold('RECEIVER_ACTIVE_OR_ENABLED')
if not pinned(handler, '200cd3515576380bc65dc0ffa88e61302e5acf95b275d2ebe3a3b926ea3bd10d', 14091):
    hold('V02_HANDLER_PIN')
if not pinned(ppf, 'e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b', 3780):
    hold('ORIGINAL_PPF_PIN')
spec = importlib.util.spec_from_file_location('gpos_s9_disk_v02_local', handler)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
try:
    result = module.run_disk_status(p, ppf, str(uuid.uuid4()))
except (module.Hold, OSError, ValueError) as e:
    hold('PPF_' + type(e).__name__)
if result.get('status') != 'S9_PPF_DISK_STATUS_OK':
    hold('BAD_RECEIPT_STATUS')
if not stop.is_file() or stop.is_symlink() or (a/'LOCK').exists() or (a/'OWNER_BOOT_ENABLE').exists():
    hold('FINAL_CONTROL_CHANGED')
print('S9_STAGE12_LOCAL_PPF_DISK_STATUS_OK')
print('Storage total: %.2f GiB' % (result['total_kib'] / 1048576))
print('Storage available: %.2f GiB' % (result['available_kib'] / 1048576))
print('Storage used: %s%%' % result['used_percent'])
print('S9_STAGE12_STOP_PRESERVED_NO_CLOUD_JOB')
PY
