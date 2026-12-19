# DONKEY'S LABORATORY — TEST ROADMAP v1
**Created:** 2026-09-10

## Phase A — Finish the basic proving ladder
### #11 Structured data
Create a tiny JSON or CSV file, read it, change one safe value, verify the exact result.

### #12 Mini workflow
One bounded instruction performs several safe steps:
create folder → create file → modify → run script → create receipt → verify.

### #13 Recovery / reconnect
After sleep, restart, or connection interruption, verify remote control returns and work can continue without manual repair.

## Phase B — Failure Laboratory (#14–20)
Deliberately test safe failures:
- wrong filename;
- missing file;
- bad script parameter;
- malformed data;
- script error;
- timeout;
- temporary connection loss;
- temporary internet loss.

**Pass condition:** failure is visible, bounded, recoverable, and does not silently corrupt unrelated work.

## Phase C — File / Workbench Laboratory (#21–27)
Test:
- ZIP and unzip;
- checksum before/after;
- paths with spaces;
- larger harmless files;
- copy vs move;
- version comparison;
- controlled cleanup and recovery.

## Phase D — Git Laboratory (#28–35)
Use a disposable fake repository, not Beerlicity:
- init / clone;
- create branch;
- edit;
- diff;
- commit;
- deliberate conflict;
- resolve conflict;
- rollback / restore;
- verify clean state.

## Phase E — Developer Laboratory (#36–42)
Use disposable local development:
- start tiny local server;
- contact it;
- stop it;
- run harmless Node/Python program;
- test fake environment variables;
- capture logs;
- handle a failed process;
- verify cleanup.

## Phase F — Fake Backend Laboratory (#43+)
Build a disposable **Donkey Pub** backend:
- fake accounts;
- fake data;
- fake API;
- safe database;
- migrations;
- tests;
- logs;
- rollback;
- recovery.

No real money.
No real users.
No Beerlicity production.

## Phase G — Beerlicity Rehearsal
Only after earlier phases are stable:
1. read-only inspection of real Beerlicity repo;
2. disposable clone / isolated branch;
3. compare local ↔ GitHub ↔ Supabase;
4. rehearse bounded changes without production consequences;
5. prove rollback;
6. only then consider a real backend change.

## Stop rule
If any phase exposes a material weakness:
**HOLD → investigate → fix → re-test.**
Do not compensate by skipping forward.

## PBE
Training room first.
Real cellar later.
