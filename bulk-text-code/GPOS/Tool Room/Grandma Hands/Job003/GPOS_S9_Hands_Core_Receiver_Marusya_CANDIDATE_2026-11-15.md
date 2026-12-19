# GPOS — Grandma Hands / Job003 | S9 Core receiver candidate (additive Marusya checkpoint)

Date: 2026-11-15 America/Toronto (cloud UTC 2026-11-16). Original home: `/GPOS/Tool Room/Grandma Hands/Job003/`.
Classification: **SOURCE-ONLY / DISPOSABLE OFFLINE QA**. No deployment, source-shelf publication, phone installation, background job, phone/cloud mutation, secrets export, signers, TOOL006 ingress or automatic work claimed.

## My English / Owner requirement
Owner expressly rejects manual download/Python/SH/ZIP courier and repeated giant Termux pastes. Existing S9 Grandma Termux toolbox is installed, S9 GPOS Core device is registered/enabled and a signed `/update-manifest` request obtained real `NO_MANIFEST` and matching cloud `last_seen=2026-11-16 04:02:06.082+00`. This proves identity/authentication, not automatic work. No RDC. No new factory. Existing Grandma Hands v0.3 remains uninstalled on S9 and stays distinct from the Job003 cloud receiver.

## Recovered original contracts / preserved originals
- Original S8 Hands Job003 restricted worker SHA `f35404e43af282f4a0b3fb932d35a4819ea74e4c645e56332fa776fa65b3cb08`: PING/TOOLS only, STOP, limited logs, no shell, previously a real S8 PING receipt on 2026-11-07. S8 client and credentials are NOT portable to S9.
- Existing live GPOS Core v2 (protocol `gpos-core/0.4.1`) requires RSA PKCS1-v1_5/SHA256 per-request signature over `METHOD\nPATH\nMILLISECONDS\nNONCE\nBODY_SHA256`; signed endpoints `/poll`, `/receipt`, `/update-manifest`. `/poll` claims a queued job before the phone can assess action allowlist. Existing service was inspected read-only. This risk is explicitly not silently broadened.
- S9 device `core-d881358430718cbea4afcb19`, pinned public SPKI DER SHA256 `d881358430718cbea4afcb19d4c182854f5062d96d07677a85116999df01aa8e`; only public identity present in source. **No private key material copied or inspected**.
- Existing original local panel `hands_panel_v0_3.py`: SHA `41501f85a4343151ab8109f198a583899a71bf13cea20620c6608d1fb71ddcd2`; file engine SHA `f3f961ca253c65f66c10bf0a30297397ec1abb940aecf371447247e83172e57e`, JS SHA `af0ac21b2dbbd019b1a91b1d085025cf1c9a8253318a88189dd8fcf64c65c931` unchanged/uninstalled on S9.

## Actual new disposable candidate, not an alternate system
- `gpos_s9_hands_core_client_v01.py` (7,464 bytes) SHA256 `003195755ab7d08296d54364d52a9dc5649c4f99fcc922377b740f3901034799`.
- Client is a *bounded adapter for existing Hands Job003/Core*, not another factory. `--offline-status` is network-free. `--probe` performs only the previously proven signed NO_MANIFEST probe, no job claim. `--poll-once` performs **one explicit** signed job poll; only exactly empty-payload PING/TOOLS are handled; unknown actions and nonempty payloads produce a failed same-job receipt, no shell/process launch. Result of actual phone run: NOT TESTED. It cannot act spontaneously; no loop or boot hook. It does not download a script or touch shared storage.
- Every request enforces nonce/time/body SHA signature, pinned existing device ID/public key fingerprint, no redirects, restricted routes and response cap. Openssl signs using S9 private key on S9 only, when installed by separately authorized route.
- `test_s9_hands_core_client_v01.py` (8,030 bytes) unit tests use disposable generated RSA keys, fake HTTP responses, no cloud calls. SHA256 to be recorded by accompanying file hash.
- `qa_run_2026-11-15.log`: **23/23 PASS** in Linux container, including a real RSA sign/verify check, reject symlink/wrong public key/loose key perms, no-job, PING/TOOLS, rejected SHELL/nonempty payload, HTTP errors, malformed or oversized response, no redirect. This is **not Android device QA** or real cloud job execution.

## Missing seam / explicit HOLD
- The S9 has no verified installed local Hands v0.3 panel or Job003 receiver. ChatGPT tools cannot directly send this Python source into Termux. **Do not send Owner another download link or large paste**.
- Existing GPOS Core has **no qualified S9-specific authenticated source-shelf download route** and no evidenced chat-originated TOOl006 job dispatch. The S8 v5 shelf is bound to older identity. Dropbox storage backup is not a phone receiver or authenticated file-delivery route.
- Safe delivery requires a separately authorized use of existing authenticated source-shelf infrastructure, pin/readback, restricted non-overwriting on-phone first bootstrap, and real device receipt. Do not bypass earlier RC15/Froggy deployment safety block by renaming an endpoint or using alternate provider. Review exact provider authority before mutation.
- Cloud server currently claims jobs before verifying their action. This client fails closed for unsupported jobs *after claim*, but server-side admission filtering or gated queue schema would be required for a stronger production guarantee. Do not silently queue or attempt live `--poll-once`.
- Browser v0.3 ChatGPT-app cookie boundary remains unqualified on S9. Don't promise in-app ChatGPT voice → direct Termux execution.

## Owner return / stage
KEEP S9 approved identity, real signed PROBE, workshop/Dropbox recovery candidate, original S8 Job003 LKG and v0.3 panel source unchanged.
NEW source-only S9 narrow Core adapter + 23 offline QA only. No automatic phone execution.
HOLD all cloud publication, job enqueue, phone installation, background execution, signer/protected-source changes pending separate explicit authority and transport qualification.
NEXT: inspect existing source-shelf publication contract and any prior safety restriction; if allowed and separately GO-approved, publish exact pinned source on authorized existing shelf with authenticated GET and negative access test, then execute a bounded one-time S9 source admission, then real no-job/allowed-job receipt. If not permitted, report precise HOLD, not a file-courier workaround.

Jerry: keep no-manual-courier gate; 23 local tests are not real automation. Mario/Luigi: transport absent, not Termux package shortage. Marusya: original `Job003` home is right destination, existing sources do not supersede. Dobby/Gertruda/Bone Smuggler: candidate recurring R-014F; no new Bone ID/XP.

## BONE WATCH / MINING FINDINGS
Candidate: `/poll` claims before allowlist; client-side rejection prevents unauthorized execution but does not avoid claiming a job. Requires dedicated server-side admission review before production. Dedupe with prior delivery/receipt routing defects; no Bone or XP awarded.
