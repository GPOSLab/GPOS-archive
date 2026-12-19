# GPOS / RC15 — CDU/Froggy v0.2 Existing-Pipe Adapter FIX02

Date: 2026-11-06 (America/Toronto). Existing home: GPOS / Production Department / APK Builder / v1-intake / RC15_Froggy_v02_Authenticated_Shelf_2026-11-04. This is a local handoff artifact only; not automatically written to the external durable home.

## My English
The previously successful v0.1 method remains the correct oven route: existing authenticated `gpos-s8-cdu-test-bake-v1` Supabase function (read-only last verified ACTIVE v8) plus Grandma Termux / Lil Baker. Version 2 should be split into versioned authenticated source bundle and build script rather than delivered as an incompatible embedded-source standalone file. No manual Owner ZIP/SH courier or fresh tools. The original TEST signing key must not be changed.

## Scoped local changes actually performed
- Preserved previous `/mnt/data/gpos_v02_pipe_adapter.py`; new guarded adapter at `/mnt/data/gpos_v02_pipe_adapter_FIX02.py`.
- Added exact known v0.1 scratch SDK35 fallback path `$HOME/GPOS/LilBaker/CDU_TEST_ONE_BUN_*/sdk35/android.jar` (verified for ZIP CRC, `android/app/Activity.class` and `resources.arsc`; no download). The original old private source cache lookup for libVLC remains intact.
- Retained canonical-Android shared-storage alias acceptance fix, with explicit rejection of noncanonical symlinks.
- Fixed a real generator failure: a Unicode em dash in a `client()` shell comment was encoded as ASCII and would raise `UnicodeEncodeError`; new client is ASCII-safe.
- Made generator output-collision preflight check **all** payload names plus receipt before the first write. No overwrites; source SHA admission fails closed.
- Prevented external dependency fetch from being retained in the de-embedded recipe. The existing pipe still performs its own authenticated, SHA-verified source transfer, as v0.1 did; this is not a request for manual Owner downloads.

## Verifiable local test receipt
- `python -m py_compile /mnt/data/gpos_v02_pipe_adapter_FIX02.py`: PASS.
- `python /mnt/data/test_v02_adapter_FIX02.py`: **18/18 local synthetic contract checks PASS**. Includes strict rejection of a fake input, exact-anchored transformation, removal of outside dependency download logic, v0.1 scratch SDK, canonical symlink admission, TEST signer/no-install flags, two `bash -n` syntax checks of **synthetic** generated scripts, both authorized request header names, versioned routes, nondeployment receipt, no overwrite and fail-closed behavior.
- Test fixture does **not** use approved 153,279-byte source, perform a native Android compile, make an HTTP GET, use credential files, deploy a cloud function, or install the application. Its source code is explicitly synthetic; no simulated pass has been promoted to a real build claim.
- FIX02 adapter file SHA-256: `e29cc45dccdc48342d6d6f9b913dddbe9ed0fc7f4ff32eaab90afe1df6f2ba56`.

## Source and deployment gate
- Approved original one-step source remains pinned as SHA-256 `9e363cfd08cc6f4520262c31ae4d5ca2877c1b8f408fa30637578e8cfc9f0d51` and 153,279 bytes, with embedded original source ZIP SHA-256 `0101e348024524bc003b225fc035c4072589a629e1cba37d42dc261d73f6ea56` (94,634 bytes, 78 source members).
- Files Library allowed indexed text inspection but **rejected raw-byte materialization** in the current session. Therefore the actual approved ZIP and actual rewritten real-source bake/client files were NOT staged locally; only the improved deterministic generator and local synthetic tests were exercised.
- Earlier attempt to deploy v0.2 to the existing function was blocked by tool safety restrictions. No repeat, workaround deployment through other provider/service/database, or privileged dispatch was attempted. The existing v0.1 service and phone were NOT changed.

## Marusya handoff / exact next action
**CURRENT:** Local adapter FIX02 prepared, narrow synthetic QA PASS. Real-source full-recipe generation HOLD (exact raw input inaccessible); actual Supabase authenticated v0.2 delivery HOLD (previous deployment safety block); Grandma native bake NOT RUN; install NOT RUN. Preserve original source, original player, TEST signer, original v0.1 routes, and release gate.
**NEXT qualified action:** When the existing legitimate source and deployment interfaces become available without evading tool restrictions, generate the split artifacts from the exact approved original (verify pins), conduct independent v0.1 route invariance/security readback, review additive authenticated v0.2 endpoints and verify real live GET/401, then Grandma one-command native TEST bake. No Owner courier or new installation authorized.

**GPOS OPINION 🟡:** Local code/fixture improvement demonstrable; **🟠** live path not ready. **DM OPINION 🟡/🟠:** Agrees; do not promote synthetic tests to native evidence or bypass cloud safety gates.
**BONE WATCH:** Candidate reusable learning: test recipe generator on real encoded comments, preserve known last-known-good private SDK cache locations, preflight all emitted files prior to writing, distinguish source delivery from compilation. No Bone/XP awarded.
