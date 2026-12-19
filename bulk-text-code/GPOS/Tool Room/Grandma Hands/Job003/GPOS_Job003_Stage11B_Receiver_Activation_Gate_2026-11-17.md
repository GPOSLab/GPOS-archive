# GPOS — Grandma Hands / Job003 | Stage 11B receiver activation gate (read-only)

Date: November 17, 2026, Toronto. Existing home: `/GPOS/Tool Room/Grandma Hands/Job003/`.

## Verified CURRENT
The latest real S9 screenshot/receipt proves placement of dormant `~/.termux/boot/99-gpos-hands-job003` with hash-check and no enable marker. The previous Stage 11B worker source and boot gate are unchanged. Read-only Supabase check at 2026-11-17 21:26:10 UTC: Core `gpos-core` v10 ACTIVE, digest `c33af7d9e9045e79a923f8a320288ab3b69dcdc32c486dfa6c92865a273b3090`, S9 enabled, last_seen 21:03:29.032 UTC, total historical S9 jobs 3, outstanding 0. No new job/worker start.

## Exact source-derived safety finding
`~/GPOS/Hands/Auto/s9_job003_ppf_auto_worker_v01.sh` invokes the existing PPF handler with `python ... --session` and checks STOP only before/between sessions. The unchanged handler has a 600-second/30-second bounded foreground session and may exit earlier on a receipt. Thus STOP is fail-closed at the session boundary, but not a guaranteed immediate kill. Operator should allow up to approximately 10 minutes for cooperative STOP under idle conditions; verify process exit, not just STOP file existence. This is a source review, **not observed S9 interruption timing**. No change to original source or tested pins authorized.

## Decision required, not implicitly granted by 'Continue'
Explicit Owner authorization for a **single controlled S9 receiver activation trial**: local temporary exact enable marker, invoke the already installed gated hook once without reboot, then remove enable marker promptly to prevent persistence on subsequent boots, observe actual Core last_seen/worker log, request STOP, and wait for verified process exit. No new jobs or PING/self-inspect dispatch, no wake lock, no reboot, no expanded commands, no new cloud deployment. The worker's internal local PPF preflight may still run; no extra remote job is requested. Abort/fail closed on hash/permission conflict; don't assume device presence from a cloud ACTIVE function. Since STOP is delayed, ensure Owner accepts this bounded-control limitation before execution. Real reboot/sleep reliability remains a separate later gate.

Marusya: Preserve Stage 11B dormant placement FIELD PASS; receiver startup remains PURPLE HOLD, not FIELD PASS. Jerry/Shaun: STOP-latency usability and liveness distinction. Dobby/Gertruda/Bone Smuggler: candidate reusable finding for deduplication, no Bone/XP.
