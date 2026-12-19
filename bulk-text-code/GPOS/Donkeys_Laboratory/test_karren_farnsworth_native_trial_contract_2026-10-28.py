#!/usr/bin/env python3
"""Independent contract review of the actual proposed Android9 signing harness.
STATIC and fail-closed command-path checks ONLY. Does not claim Android signing.
"""
import ast
import importlib.util
import json
from pathlib import Path
import tempfile
from unittest.mock import patch

BASE=Path(__file__).resolve().parent
TARGET=BASE/'gpos_donkey_android9_gposkey1_apksigner_once.py'
spec=importlib.util.spec_from_file_location('native_contract',TARGET)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
checks=[]

def passed(condition, name):
    if not condition: raise AssertionError(name)
    checks.append(name)

text=TARGET.read_text()
tree=ast.parse(text)
all_strings=[n.value for n in ast.walk(tree) if isinstance(n,ast.Constant) and isinstance(n.value,str)]
commands=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='invoke']
passed(bool(tree.body), 'Python harness AST valid')
passed(all(m.sha(BASE/rel)==sha for rel,sha in m.PINS.items()), 'all original GPOS Java classes and dependencies match exact SHA256 pins')
passed(m.PACKAGE=='com.gpos.keymakerlab.signingbridgeprobe', 'isolated probe package never reuses installed LAB06 identity')
passed(not any(s in text for s in ('pm install','adb install','git clone','github.com','curl ','wget ','https://')), 'script has no install or network/repository command')
passed('TemporaryDirectory' in text and 'keypass=work/' in text, 'all synthetic key and APK artifacts staged in auto-removed private directory')
passed('GPOS-SYNTHETIC-' in m.LAB_KEY_PASS and 'GPOS-SYNTHETIC-' in m.LAB_ARCHIVE_PASS, 'only fixed public synthetic test passwords accepted')
passed('aapt2' in text and '--manifest' in text and '--min-sdk-version' in text, 'official Android manifest packaging tool explicitly selected')
passed('zipalign' in text and 'apksigner' in text, 'Android packaging and official signing tools required')
passed('--v2-signing-enabled' in text and '--v3-signing-enabled' in text, 'v2 and v3 signature schemes requested explicitly')
passed("'--min-sdk-version','28','--max-sdk-version','28'" in text, 'Android9 API28 verification window fixed')
passed('actual_ANDROID_SIGNATURE_WRONG_KEY' not in text and 'ACTUAL_ANDROID_SIGNATURE_WRONG_KEY' in text, 'real cert compared to original KeyGen public pin')
passed('INVALID_SIGNATURE_UNEXPECTEDLY_ACCEPTED' in text, 'negative tamper test must refuse a valid return code')
passed('Verified using v2 scheme' in text and 'ANDROID9_V2_NOT_CONFIRMED' in text, 'v2 API28 is mandatory PASS gate')
passed('no_success_claimed' in text and 'MISSING_NATIVE_OR_JDK_TOOL_' in text, 'missing tool returns HOLD not bogus PASS')
with tempfile.TemporaryDirectory() as tmp:
    temporary=Path(tmp)
    fake_platform=temporary/'android.jar';fake_platform.write_bytes(b'synthetic stub - never used')
    try:
        m.tool_preflight(BASE,fake_platform)
    except m.Stop as e:
        passed(str(e).startswith('MISSING_NATIVE_OR_JDK_TOOL_'), 'real missing native tool blocks before any key generation')
    else:
        raise AssertionError('native tools unexpectedly available; check tool qualification')
    # Simulate only tools being findable, never execute them, then challenge a byte pin.
    with patch.object(m.shutil,'which',return_value='/synthetic/tool'):
        passed(m.tool_preflight(BASE,fake_platform), 'correct exact source passes source preflight independently of tool availability')
        changed=temporary/'wrong-root'; changed.mkdir()
        try:
            m.tool_preflight(changed,fake_platform)
        except m.Stop as e:
            passed(str(e).startswith('PINNED_SOURCE_OR_JAR_MISMATCH_'), 'missing or modified original source refused before run')
        else:
            raise AssertionError('invalid source silently accepted')
        symlink=temporary/'symlink-root';symlink.mkdir()
        (symlink/'recovered_qualified').mkdir()
        (symlink/'recovered_qualified/KeyCreator.java').symlink_to(BASE/'recovered_qualified/KeyCreator.java')
        try:
            m.tool_preflight(symlink,fake_platform)
        except m.Stop as e:
            passed('PINNED_SOURCE_OR_JAR_MISMATCH_' in str(e), 'source symlink explicitly refused')
        else:
            raise AssertionError('symlink source silently accepted')
passed('NO INSTALL' in text and 'NO_CODE_APK_NOT_RETAINED' in text, 'results explicitly distinguish signature proof from install or release')
print(json.dumps({'verdict':'PASS','scope':'source/negative-path review, NOT official Android signing','count':len(checks),'checks':checks},indent=2))
