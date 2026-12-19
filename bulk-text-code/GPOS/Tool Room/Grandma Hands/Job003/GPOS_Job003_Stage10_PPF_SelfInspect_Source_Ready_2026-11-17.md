# GPOS — Grandma Hands / Job003 | Stage 10 read-only PPF self-inspect source ready

**Date:** 2026-11-17, Toronto. **Existing home:** `/GPOS/Tool Room/Grandma Hands/Job003/`. **Nature:** source candidate and authenticated signed shelf deployment; NOT real S9 execution or a remotely completed PPF job.

## Owner meaning
Previous Stage 9 real S9 source staging remains GREEN. The actual pinned PPF code is on Grandma S9, but the Stage 7 `LIL_BAKER_PREFLIGHT` binding requires the Froggy v0.2 FIX01 script that is not field-proven and whose delivery had a previous safety refusal. This work does not attempt to deliver that recipe or bypass it.

Instead the first real PPF execution candidate uses the exact original `ppf.py` **inspect** action with fixed `sha256sum ppf.py` and a fixed local manifest created with no-overwrite protection in the existing private `~/GPOS/Hands/PPF_v0_1/` directory. This independently exercises PPF on the phone without invoking a compiler, signer, installer, shell text from remote jobs, or Froggy recipe.

## Exact engineering executed
- Existing original S9 Core client `s9_job003_core_client_v01.py` SHA256 `003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799` preserved; existing original `ppf.py` SHA256 `e9a97912598cd8727cc0f9e6153856f4c564502aebdef04d0b5fb0dff333791b` preserved.
- Additive `gpos_s9_ppf_selfinspect_v01.py` (9,964 bytes, SHA256 `2b09a59ed431cd4a730f95bb7249b3a14c9026abdba093d1ae969db22668685c`): fixed action `PPF_SELF_INSPECT`, empty payload, canonical UUIDv4 + 5-minute job lease, read-only SHA inspection, real original PPF JSON receipt verification, signed original Core `core_post` for job and matching receipt, bounded explicit foreground `--session` (600 s, 30 s cadence, max 20 polls), no boot hook.
- Additive one-time `stage_and_run_ppf_selfinspect_v01.sh` (1,453 bytes, SHA256 `b1f4b1c04eaeda485defdc45d75bb32f9bd0b6fc8311fcf9c8db9e3b3b560b66`): signed exact S9-only GET; hash check before no-overwrite staging; idempotently reuses pinned local handler on repeat sessions; invokes the handler only with authorized `--session`.
- Isolated Linux local QA: **25/25 PASS** (19 direct/PPF tests + 6 bootstrap tests). A genuine `ppf.py` inspect process ran locally with exact pinned artifact and matching JSON receipt. Core request/receipt flow in these tests is MOCKED and must not be claimed as real phone proof.
- Existing `gpos-core` v6→v7→v8 **ACTIVE** additive signed S9-only source-shelf deployment. v7 added the handler; v8 added the bootstrap script. Independent `get_edge_function` exact source readback at each revision verified original Core code and authentication boundaries preserved. v8 SHA256 `3d74a101c5b5a4a109beb3c863ab5cc7ea4a96437fd06c6a54576383ac9cb7f3`. Existing `/poll`, `/receipt`, original signed shelves and `verify_jwt=false` with original custom RSA auth unchanged. No new permitted actions or cloud jobs from this work.

## CURRENT state, hold and exact next
- 🟢 Stage 8 real S9 unattended-within-session PING `done`; Stage 9 real S9 PPF three-source staging PASS. Preserve.
- 🟢 Stage 10 source-only QA 25/25, authenticated signed delivery shelf live v8.
- 🟡 Stage 10 real on-phone original PPF inspect is **NOT executed**. Next Owner action is one short existing-key signed-get bootstrap from Core v8. It should show `S9_PPF_LOCAL_INSPECT_OK`, then `S9_PPF_SESSION_STARTED` and `S9_PPF_SESSION_NO_JOB`; send nonsecret screenshot.
- 🟣 Do not allow/queue `PPF_SELF_INSPECT` until live S9 session proof; separate narrow action constraint / Core claim-time admission / fresh heartbeat / conditional single job and independent same-job receipt after that proof.
- 🟠 `LIL_BAKER_PREFLIGHT` and Froggy v0.2 recipe delivery remain explicitly HOLD, not bypassed by self-inspect success. Native APK build/sign/install/release and permanent self-start remain unqualified.

Jerry: minimize one-time bootstrap, no interface or manual per-job courier. Marusya: preserve continuity in original Job003, distinguish source readiness from phone execution. Mario/Luigi: reuse signed Core transport. Dobby/Gertruda/Bone Smuggler: candidate actionable learning on source-inspect before protected recipe delivery; dedupe against existing R-014F, no new Bone/XP.

### 🦴 BONE WATCH / MINING FINDINGS
Reusable insight: a fixed-source, no-bake PPF self-inspection can qualify the exact executor and receipt path without bypassing a separate protected release recipe's delivery HOLD. Candidate only; no promotion.
