"""TOOL006 ONE DESK JOIN01 guarded apply/rollback. No model calls, no launcher or source rewrite beyond two pinned targets. Close the desk first. Run only from original Repair folder."""
import hashlib, os, stat, sys, tempfile
from pathlib import Path
PINS = {'GPOS_TOOL006_LOCAL_OWNER_DESK_V2/gpos_tool006_local_owner_desk_v2_comm.py': 'bf6fa02439702d24256af984a4c4431a47503417167ea4e780b83b14dc97177f', 'GPOS_TOOL006_LOCAL_OWNER_DESK_V2/gpos_tool006_local_owner_desk_v2.py': '1fbdaa569bb62453001a1cd6a5cb32e8dee1dd6aee968ea05f54bfb94db57487', 'GPOS_TOOL006_LOCAL_OWNER_DESK_V2/OPEN_GPOS_LOCAL_COMMAND_DESK_V2_ANTFARM.cmd': 'b334c284f3c4266cabcd3de86d4bc053578bc87e1eec4226a0caddec0f71c51c', 'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01/TOOL006_LOCAL_DISPOSABLE/gpos_tool006_owner_antfarm_mission_v3.py': '87ee59dda8a94ef2491c4ba3f43b205c3af3c5ba4c6d108e4ccea17fdd38907c', 'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01/TOOL006_LOCAL_DISPOSABLE/gpos_tool006_ndt_evidence_review_v4.py': '2a313c8bd6f119018a0b26d65537ca9cbd909e375863df13a9fab4e1ced44302', 'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01/TOOL006_LOCAL_DISPOSABLE/gpos_tool006_frontdoor_owner_v2.py': '620e6c47073e6887ad73fc05e3b8d131d547d4fc22f57f63020bdb5a5310315a', 'GPOS_TOOL006_SHARED_DISPATCH_BRIDGE01/TOOL006_LOCAL_DISPOSABLE/gpos_tool006_shared_method_entry_v2.py': '25d3fa0fb3cc270c341a21b996a68951379b9f810d62186dcdbc4a07211afbc1', 'GPOS_ONE_TEAM_MARIO_JOIN05/PACKAGE_MANIFEST.json': 'f359b16afc5e3be416d59e987ea625fd7f7f8ee3504098fc8142d7cb6d43b4d5', 'GPOS_TOOL006_OWNER_QUESTION_DISPOSABLE_FIX03_2026-11-27.py': 'fdde1948da1c4db42c61e29e958b3dd3b58adcbe8161aef501a78bbfa8ea3121', 'GPOS_TOOL006_Qwen_Profile_Comparison_LAB01.py': 'ff1c512410b4af11a0921d18cd9e2c14c81ed25a56b679ba27f46255a3201112', 'GPOS_ONE_TEAM_MARIO_JOIN05/JOIN04_ORIGINAL_PACKAGE_MANIFEST.json': 'bc11a2c4897a1de4b6ca808a07eb252cff9025ca218250cfea44710d74fe0dea', 'GPOS_ONE_TEAM_MARIO_JOIN05/README_SCOPE.md': 'fcad309cee9de2b027f64a15a6cc6382017a5368d1ebacb13d4261d349cef797', 'GPOS_ONE_TEAM_MARIO_JOIN05/RUN_GPOS_ONE_TEAM_MARIO_READONLY.cmd': '00388383d97a2fe95176eb0cbb70ff076966574a212887f57637438921083416', 'GPOS_ONE_TEAM_MARIO_JOIN05/START_HERE.txt': 'c1e56f5c9b1581963137f5648ee8220f33edd3ef9547d89de52d21b2a6ba5f5d', 'GPOS_ONE_TEAM_MARIO_JOIN05/current/fairy.json': 'ef9010d6727dd966e083d98cdf105517b54dc34322e29c5e022833a1e08b2507', 'GPOS_ONE_TEAM_MARIO_JOIN05/current/ndt.json': '22889e729d74aab0eb1b32242ff449a031d1127c26427b16c8078c5c53486f48', 'GPOS_ONE_TEAM_MARIO_JOIN05/current/pitstop.json': '7eed2048dcd9df64b0c52ee60d7dfbf6ff74e8d038f56d5bbe9a5d0488df7969', 'GPOS_ONE_TEAM_MARIO_JOIN05/current/universe.json': 'df8143d67f8f853d67f50226ef05333d7d7a9b2dea1d44d23a328fa6a86f0523', 'GPOS_ONE_TEAM_MARIO_JOIN05/gpos_tool006_antfarm_universal_bridge01.py': 'ad408d9e721661023655cbb23a482fe7c908efb1b33302b978dd379c82762adc', 'GPOS_ONE_TEAM_MARIO_JOIN05/gpos_tool006_librarian_join03.py': 'a18eafe0c77006e9da4b0bcfc2b4838d2d8333077166d56032f7fff412346892', 'GPOS_ONE_TEAM_MARIO_JOIN05/gpos_tool006_mario_method_join05.py': '6339b27f616053c9000629f9687b74b5706ad755b21b29931e5b1cb86402724e', 'GPOS_ONE_TEAM_MARIO_JOIN05/gpos_tool006_qwen_universe_join02.py': '89a312372b8de4070b1a5d2d471241b2f60d8a05b10aea1c9fd005b5ed98fec5', 'GPOS_ONE_TEAM_MARIO_JOIN05/gpos_tool006_specialist_join04.py': 'cf2beca0de911dff12c202ad09bae200342d9197e8d00e56f2cb69489489ebad', 'GPOS_ONE_TEAM_MARIO_JOIN05/knowledge_catalog.json': 'b8a9c5a8ab00e8decebeb13c3c1580ff4d60947bf90cd22262330a5c4656863d', 'GPOS_ONE_TEAM_MARIO_JOIN05/knowledge_sources/GPOS_00_CURRENT_FRONT_DOOR_POINTER.md': 'de7e340b088b60f72d60d682263e7333e8f0a129cdefd1613b9e767ca1dc67ea', 'GPOS_ONE_TEAM_MARIO_JOIN05/knowledge_sources/GPOS_CURRENT_TRUTH.md': 'f9b7a6de6dec1d560e0e14825a211eb5df9ca2a767f5cd0b5a27d7d4dfee126b', 'GPOS_ONE_TEAM_MARIO_JOIN05/knowledge_sources/GPOS_Chessboard_Sanity_Part_1_Current_Source_2026-10-31.md': '32b84e99e87517de495655af832f01bd61e6feb5795b3e33d9926c040254f2fc', 'GPOS_ONE_TEAM_MARIO_JOIN05/original/antfarm_cartridge.py': '6fa7736205b2c8a83ea5529093bad021dec9d0ae2e3f42b83b49892a7a52f51d', 'GPOS_ONE_TEAM_MARIO_JOIN05/original/modules/peer_review_bridge.py': '2659f37b4f55b5f6af7b83490ec8157705226fa01138e4c5df065121cd5d5d50', 'GPOS_ONE_TEAM_MARIO_JOIN05/original/modules/tool006_acceptance_cartridge.py': '35c223c17dbfb9c861b750812a10bb3fb2f51b3428072c577192b62dd5f4a5e5', 'GPOS_ONE_TEAM_MARIO_JOIN05/original/registry.json': 'd349dfacbf63deb9277acb33978769b14afff2ae953853e3bbb9ca1d1d649cbf', 'GPOS_ONE_TEAM_MARIO_JOIN05/receipts/_KEEP_RECEIPTS_FOLDER.txt': '4ff21619841b652f6b5ba066248d4f3f269e84e571451d1ecfaaafbb765e4887', 'GPOS_ONE_TEAM_MARIO_JOIN05/source/GPOS_CHARACTER_FIELD_QUALIFICATION_CURRENT_2026-09-11.md': 'e8563a6f9428867e180239f5776369263ca8f8a3e8252d37882d4c42ec1203c2', 'GPOS_ONE_TEAM_MARIO_JOIN05/source/GPOS_CREW_RUNTIME_LOCK_CURRENT.md': 'b30dbd995b5863c7815d6a79ad37321d52932468dd192c7d77c428204e2ce5c5', 'GPOS_ONE_TEAM_MARIO_JOIN05/source/GPOS_FAIRIES_DWELLING_FAMILY_CURRENT_2026-10-16.md': '8f030a722ea57dfc2edb4025a9a3b9aa47599d2eb9b8c30f6b9c8423c24ddcae', 'GPOS_ONE_TEAM_MARIO_JOIN05/source/GPOS_NDT_FULL_COURSE_FIELD_MAP_CURRENT_2026-11-01.md': '3e2017adf5551a11b796a312505d37e1921e34453cb9124d3cd4271b8a6ca3e1', 'GPOS_ONE_TEAM_MARIO_JOIN05/source/GPOS_ONE_TEAM_LIVING_ORGANISM_OWNER_DIRECTION_2026-11-10.md': '418666fc16425f81c8d85605d03b7ee31f65be9ba77d02eec9cb02049b416b1d', 'GPOS_ONE_TEAM_MARIO_JOIN05/source/GPOS_OWNER_COMMAND_HANDBOOK_CGW95_2026-10-08.md': '61a95396cecabaf2aa5fd0aa14239468ddd79e3eaa32b954bcb03fe409e6002c', 'GPOS_ONE_TEAM_MARIO_JOIN05/source/GPOS_TOOL006_HERMES_JERRY_NATIVE_APP_ROUTE_RECURRENCE_2026-11-08.md': 'dc450570e997d0bf661afdb0c5d4ad84ea9b5ee7210b5392b0d56cd1b6115c08', 'GPOS_ONE_TEAM_MARIO_JOIN05/source/GPOS_UNIVERSE_WHOLE_POOL_INTAKE_2026-11-10.md': '525037997046a97b56f149ac65cbe5e7699eda3798e6456e1e63592204ab536e', 'GPOS_ONE_TEAM_MARIO_JOIN05/specialist_method_catalog.json': 'dd3ddccb8b49b7bb5126181d8e93c89c8cebf93107aaafe770502d33e2264551', 'GPOS_ONE_TEAM_MARIO_JOIN05/test_join03.py': '1c7120b409b1bb04585392db1abfe53fc21593ecc40f108a07556553d7d9397f', 'GPOS_ONE_TEAM_MARIO_JOIN05/test_join04.py': 'bafb99b69a3d84122015536d4e67c91ba8fb9ba436914a3b5cf7219cc21febf6', 'GPOS_ONE_TEAM_MARIO_JOIN05/test_join05.py': 'a3fda6fc56df04a7551d0ca5e740d3800fe88c6a674433e4b9093161387a0783'}
CANDIDATE = {'gpos_tool006_local_owner_desk_v2_comm.py': '930200ba4bb692ce91d82c19d910f720f119376af244086aaff283c70194ebf7', 'gpos_tool006_qwen_advisory_join01.py': '05b3efbd1eed6c5acc28fc23c589f9a120af3fd64ffe868cf2adf9f79f1b48a7'}

ROOT = Path(r"D:\GPOS\Temp\AI_Core_Lab01")
DESK = 'GPOS_TOOL006_LOCAL_OWNER_DESK_V2'
ENTRY = 'gpos_tool006_local_owner_desk_v2_comm.py'
ADVISORY = 'gpos_tool006_qwen_advisory_join01.py'
BACKUP = '_GPOS_JOIN01_ROLLBACK'
OLD = PINS[DESK+'/'+ENTRY]
NEW = CANDIDATE[ENTRY]
ADD = CANDIDATE[ADVISORY]
class Hold(Exception): pass

def need(ok, message):
    if not ok: raise Hold(message)

def safe(p):
    # Reject symlinks and Windows junctions/reparse points, including ancestors.
    for a in (p, *p.parents):
        try: s=a.lstat()
        except FileNotFoundError: continue
        need(not stat.S_ISLNK(s.st_mode) and not (getattr(s,'st_file_attributes',0)&0x400), 'UNSAFE_PATH:'+str(a))

def absent(p):
    safe(p)
    return not p.exists()

def read(p):
    safe(p); need(p.is_file(),'MISSING_FILE:'+str(p))
    need(p.stat().st_nlink==1,'HARDLINK_REFUSED:'+str(p))
    return p.read_bytes()

def sha(b): return hashlib.sha256(b).hexdigest()
def pin(p,h):
    b=read(p);need(sha(b)==h,'PIN_MISMATCH:'+str(p));return b

def state(p): return None if absent(p) else sha(read(p))

def verify_other(root):
    for name,h in PINS.items():
        if name!=DESK+'/'+ENTRY: pin(root/name,h)

def stage(p,b):
    safe(p.parent)
    fd,name=tempfile.mkstemp(prefix='.JOIN01_',suffix='.tmp',dir=p.parent)
    q=Path(name)
    try:
        with os.fdopen(fd,'wb') as f: f.write(b);f.flush();os.fsync(f.fileno())
        need(sha(read(q))==sha(b),'STAGE_HASH')
        return q
    except BaseException:
        q.unlink(missing_ok=True);raise

def publish_new(p,b):
    need(absent(p),'TARGET_EXISTS:'+str(p));q=stage(p,b)
    try:
        # Windows rename refuses existing destination. POSIX link is atomic no-clobber.
        if os.name=='nt': os.rename(q,p)
        else: os.link(q,p);q.unlink()
    finally: q.unlink(missing_ok=True)
    pin(p,sha(b))

def replace_exact(p,expected,b):
    q=stage(p,b)
    try:
        pin(p,expected);os.replace(q,p)
    finally:q.unlink(missing_ok=True)
    pin(p,sha(b))

def apply(root,repair):
    safe(root);safe(repair);need(root.is_dir() and repair.is_dir(),'ROOT_OR_REPAIR_MISSING')
    desk=root/DESK;safe(desk);need(desk.is_dir(),'DESK_MISSING')
    target=desk/ENTRY;addon=desk/ADVISORY;backup=desk/BACKUP
    original=pin(target,OLD);verify_other(root)
    new=pin(repair/ENTRY,NEW);add=pin(repair/ADVISORY,ADD)
    compile(new,str(target),'exec');compile(add,str(addon),'exec')
    need(absent(addon),'ADVISORY_ALREADY_EXISTS');need(absent(backup),'BACKUP_ALREADY_EXISTS_USE_ROLLBACK_OR_INSPECT')
    safe(desk/'mission_receipts');need((desk/'mission_receipts').is_dir(),'RECEIPTS_MISSING')
    # Exclusive backup directory; keep it even after rollback for custody.
    backup.mkdir();publish_new(backup/'original_comm.py',original)
    pin(backup/'original_comm.py',OLD)
    print('BACKUP_VERIFIED',flush=True)
    # Publish dependency first, then replace entry atomically. Any interruption
    # after backup can be recovered using explicit rollback and exact pins.
    verify_other(root);pin(target,OLD)
    publish_new(addon,add);replace_exact(target,OLD,new)
    pin(target,NEW);pin(addon,ADD);pin(backup/'original_comm.py',OLD);verify_other(root)
    print('JOIN01_APPLY_PASS; 44 BASELINE_PINS_CHECKED; TWO_TARGETS_VERIFIED; NO_QWEN_CALL')

def rollback(root,repair):
    safe(root);safe(repair);desk=root/DESK;safe(desk)
    target=desk/ENTRY;addon=desk/ADVISORY;backup=desk/BACKUP
    safe(backup);need(backup.is_dir(),'BACKUP_MISSING')
    original=pin(backup/'original_comm.py',OLD)
    t,a=state(target),state(addon)
    need(t in (OLD,NEW),'UNKNOWN_DESK_BYTES_NO_OVERWRITE')
    need(a in (None,ADD),'UNKNOWN_ADVISORY_BYTES_NO_DELETE')
    # Restore entry before removing its dependency. Never remove unknown bytes.
    if t==NEW:replace_exact(target,NEW,original)
    if a==ADD:pin(addon,ADD);addon.unlink()
    pin(target,OLD);need(absent(addon),'ADVISORY_STILL_PRESENT');pin(backup/'original_comm.py',OLD)
    print('JOIN01_ROLLBACK_PASS; ORIGINAL_DESK_RESTORED; BACKUP_RETAINED; NO_QWEN_CALL')
    # Other pins may have changed later; rollback did not touch them.
    try:verify_other(root)
    except (Hold,OSError) as e:print('OTHER_BASELINE_PINS_HOLD:'+str(e));return 2
    print('OTHER_43_BASELINE_PINS_MATCH');return 0

def main():
    if sys.argv[1:] not in (['OWNER_GO_APPLY_JOIN01'],['OWNER_GO_ROLLBACK_JOIN01']):
        print('HOLD: explicit apply or rollback flag required');return 2
    repair=Path(__file__).absolute().parent
    try:
        need(os.name=='nt','WINDOWS_FIELD_ONLY');safe(ROOT);safe(repair)
        need(repair==ROOT/'Repair','SCRIPT_MUST_BE_IN_EXISTING_REPAIR_FOLDER')
        # One operation at a time from this repair folder. Lock releases on process exit.
        import msvcrt
        lock=repair/'JOIN01_operation.lock';safe(lock)
        try:
            with lock.open('xb') as f:f.write(b'1')
        except FileExistsError:pass
        safe(lock);need(lock.is_file() and lock.stat().st_nlink==1,'UNSAFE_LOCK')
        with lock.open('r+b') as f:
            f.seek(0);msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
            if sys.argv[1]=='OWNER_GO_APPLY_JOIN01':apply(ROOT,repair);return 0
            return rollback(ROOT,repair)
    except (Hold,OSError,SyntaxError,KeyboardInterrupt) as e:
        print('JOIN01_HOLD:'+str(e));print('STOP. Share this output; do not delete backup or retry blindly.');return 2
if __name__=='__main__':sys.exit(main())
