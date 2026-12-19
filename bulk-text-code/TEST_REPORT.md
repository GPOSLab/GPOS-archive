# GPOS Learning Runtime v0.5 — Test Report

**Result:** 🟢 PASS  
**Release focus:** prospective pattern evaluation / holdout proof  
**Automated regression:** **44 / 44 PASS** with Python warnings treated as errors.

## Critical evaluator proofs
- Pattern must be `ACKNOWLEDGED` before a trial can start — PASS.
- Training-evidence mission cannot be reused as prospective proof — PASS.
- Duplicate pattern/mission trial is rejected — PASS.
- `+1 / 0 / -1` resolution updates separate predictive counters — PASS.
- Neutral trials do not create false predictive confidence — PASS.
- Repeated prospective success can reach `STRONG_EVIDENCE` — PASS.
- Repeated prospective failure produces `WEAKENED` — PASS.
- Evaluator creates no lesson and performs no Owner approval — PASS.
- Mission Brief surfaces evaluation state — PASS.
- v4 -> v5 additive migration — PASS.

## Real v0.4 -> v0.5 migration smoke
A database was created by the actual v0.4 package, containing a mined and Owner-acknowledged MAYYA/search pattern. The same database was then opened by v0.5.

Result:
- prior pattern preserved — PASS;
- schema version migrated to 5 — PASS;
- five new holdout missions resolved `+1` — PASS;
- evaluation state reached `STRONG_EVIDENCE` — PASS;
- predictive Wilson lower bound: ~0.5655 — recorded;
- SQLite `PRAGMA integrity_check`: `ok` — PASS;
- lessons after evaluation: `0` — PASS.

## Packaging / static checks
- `python -m py_compile app.py gpos_learning/*.py` — PASS.
- CLI initialization on clean database — PASS.
- Normal runtime remains Python standard-library only.
- EXE builder still refuses to install PyInstaller automatically.

## Not yet proved
- Grandpa installation — NOT DONE.
- Windows GUI real-device run — NOT DONE.
- `.exe` creation — NOT DONE.
- Grandma 5G -> Grandpa live field loop — NOT DONE.
