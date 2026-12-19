# GPOS — Grandma Hands / Job003 | Stage 11B short screen-off trial interim field receipt

**Date:** 2026-11-17 America/Toronto. **Existing home:** `/GPOS/Tool Room/Grandma Hands/Job003/`.

## Owner-facing outcome
**GREEN — short screen-off communication FIELD PASS.** Owner's real S9 screenshot `Screenshot_20261117-183519_Termux.jpg` displays `S9_SCREENOFF_WORKER_RUNNING_ENABLE_REMOVED`, `S9_SCREENOFF_WINDOW_START_UTC=2026-11-17T23:32:40Z`, `S9_SCREENOFF_LOCK_SCREEN_NOW`, `S9_SCREENOFF_WINDOW_END_UTC=2026-11-17T23:35:05Z`, `S9_SCREENOFF_WORKER_ALIVE_AFTER_WINDOW`, and `S9_SCREENOFF_STOP_RESTORED`. The screenshot does **not** yet display `S9_SCREENOFF_NEW_SHIFT_STOP_VERIFIED_STOP_PRESENT` or return to `$`; local shutdown remains **YELLOW/PENDING**. Do not repeat or mutate the test.

## Fresh independent live Supabase evidence
Read-only `mcp__Supabase__query_logs` for the **exact** 23:32:40–23:35:05 UTC screen-off window returned successful `POST | 204 | .../functions/v1/gpos-core/poll` events at:
- 2026-11-17 23:32:42.009 UTC
- 2026-11-17 23:33:12.721 UTC
- 2026-11-17 23:33:43.565 UTC
- 2026-11-17 23:34:14.769 UTC
- 2026-11-17 23:34:45.839 UTC

Independent matching S9-specific `PATCH | 204 | .../rest/v1/gpos_core_devices?device_id=eq.core-d881358430718cbea4afcb19` events occur at 23:32:41.921, 23:33:12.662, 23:33:43.432, 23:34:14.642, 23:34:45.757 UTC. Under the unchanged Core v10 RSA-authenticated route, these align real device contact with five no-job polls during the Owner-reported locked-screen interval. This is a short real screen-off communication proof, **not** a long Doze/reboot endurance proof.

Read-only DB at `2026-11-17 23:36:05.821211 UTC`: S9 device enabled=true, `last_seen=2026-11-17 23:35:47.553+00`, total historical S9 jobs=3, queued/claimed=0, latest completed job unchanged at Stage 10. Existing `gpos-core` ACTIVE v10, deployment digest `c33af7d9e9045e79a923f8a320288ab3b69dcdc32c486dfa6c92865a273b3090`. No new job or cloud mutation by assistant.

## Qualification split, safety and exact next action
- 🟢 **Real S9 short screen-off worker survival + five authenticated Core polls:** FIELD PASS within 145-second observation window, based on Owner screenshot and fresh logs.
- 🟢 **STOP restoration requested/reported:** Owner screenshot shows `S9_SCREENOFF_STOP_RESTORED`. This proves the test procedure reached that check, not process exit.
- 🟡 **Verified local shutdown:** PENDING; must see `S9_SCREENOFF_NEW_SHIFT_STOP_VERIFIED_STOP_PRESENT` and return to `$` before full trial closure. Original worker cooperatively checks STOP between fixed sessions; a waiting period is expected.
- 🟣 **Owner HOLD:** leave STOP in place; no autonomous persistence/reboot, wake-lock, fresh jobs, signing, installation, expanded shell commands or release; prior approval covers only the current supervised test.
- 🟠 Native authenticated Owner-message → TOOL006 ingress remains open separately; this test does not qualify it.

**Exact next:** Ask Owner for a screenshot of the final Termux result after the existing command finishes. Do not enqueue more jobs or re-run the screen-off trial. If HOLD/timeout or terminal fails to return, stop and inspect, preserve STOP.

**Jerry:** avoid calling `STOP_RESTORED` equal to `STOP_VERIFIED` and avoid equating 145 seconds to overnight Android reliability. **Marusya:** preserve this interim addendum alongside prior Stage 11B receipt, supersede only short screen-off communication UNKNOWN. **Farnsworth/Shaun:** matching per-device heartbeat and five poll log events beat a stale single last_seen. **Dobby/Gertruda/Bone Smuggler:** candidate reusable proof pattern; no Bone/XP invented.

## 🦴 BONE WATCH / MINING FINDINGS
Candidate: correlate exact user-device locked-screen time window with authenticated per-device heartbeat updates and server poll logs; treat application liveness and cooperative shutdown as separate receipts. Await dedupe/appraisal, no new Bone/XP.
