# BEERLICITY — REMOTE BUILD GATE
**Created:** 2026-09-10  
**State:** 🟣 CLOSED / PARKED

## Why this gate exists
Remote control working automatically is a major capability improvement, but it is not by itself proof that remote development is ready for Beerlicity.

The remote workbench must first prove:
- reliable file operations;
- reliable script execution;
- failure handling;
- reconnect / restart recovery;
- Git competence;
- local development workflow;
- safe rollback;
- disposable fake-backend work.

## RED / DO NOT DO YET
🔴 Do not use the laboratory tests as permission to make consequential Beerlicity production changes.  
🔴 Do not make unreviewed live Supabase mutations.  
🔴 Do not use real Pints / Reward Ledger data as test material.  
🔴 Do not use browser/client authority for Pints or financial state.  
🔴 Do not skip fake-repository and fake-backend rehearsal because DRC feels convenient.

## Reopening sequence
When the laboratory program is mature:

1. **Beerlicity read-only inspection**
   - repo state;
   - branch;
   - local files;
   - migrations;
   - GitHub main;
   - live Supabase state.

2. **Rebaseline**
   - local ↔ GitHub ↔ Supabase;
   - identify stale assumptions;
   - no duplicate "repair" migrations without evidence.

3. **Disposable rehearsal**
   - isolated branch / clone;
   - one bounded task;
   - acceptance criteria;
   - rollback path;
   - evidence.

4. **Taste the Batch**
   - run tests;
   - inspect actual result;
   - verify no unintended movement.

5. **Owner decision**
   - only then decide whether a real Beerlicity backend change should proceed.

## PBE
Tom keeps the real cellar locked.
Donkey may practice with empty barrels upstairs.
Mario and Luigi can map the pipes.
Jerry can inspect for Mouse Holes.
Professor Farnsworth can challenge the test.
Nobody serves the real patrons until the rehearsal is boring.

## Current verdict
🟣 KEEP BEERLICITY PARKED.  
🟢 CONTINUE DONKEY'S LABORATORY.
