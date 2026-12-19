"""Job003 H1 repeat: inert until explicitly run. Offline integrity fixture."""
import hashlib
import json

if __name__ == '__main__':
    fixture = b'abc'
    expected = 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
    actual = hashlib.sha256(fixture).hexdigest()
    changed = hashlib.sha256(fixture + b'!').hexdigest()
    passed = actual == expected and changed != expected
    print(json.dumps({'recipe': 'H1_INTEGRITY_V02', 'fixture_match': actual == expected,
                      'changed_rejected': changed != expected, 'pass': passed}, sort_keys=True))
    raise SystemExit(0 if passed else 1)
