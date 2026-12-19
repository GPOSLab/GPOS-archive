"""GPOS Job003 H1 specimen: explicit local self-inspection only."""
import hashlib
import json
from pathlib import Path

if __name__ == '__main__':
    data = Path(__file__).read_bytes()
    print(json.dumps({'recipe': 'H1_RECEIPT_V01', 'bytes': len(data),
                      'sha256': hashlib.sha256(data).hexdigest()}, sort_keys=True))
