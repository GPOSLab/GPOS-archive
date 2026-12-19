# GPOS RC15 / Existing authenticated delivery step 2 — 2026-11-07

**Authority:** Owner said "Let's do step #2" in the original recovery plan: repair the existing delivery service (not another bakery, no files to courier).
**CURRENT home:** Existing GPOS Production Department / APK Builder / v1-intake / RC15.

## What happened
- Connected Supabase live read-only check: original `gpos-s8-cdu-test-bake-v1` ACTIVE v8, v0.2 clean source ABSENT. No deployment action attempted.
- Discovered original November 7 same-road SOURCE-ONLY candidate still used superseded November 6 v0.2 source/baker/client hashes. Material mismatch to the Owner-selected November 7 clean v0.1-based rebuild.
- Made one **additive source-only corrected version-selector candidate**, using that exact clean rebase packet (SHA `e8e3f047def7024fdb995035808c7edfb1928783029a1944d3be1bbf6a50b6f8`), preserving the original embedded v0.1 content, authentication, signer custody and paths.
- `/client.sh`, `/bundle`, `/bake.sh`: unchanged v0.1 default and explicit `?version=2` correct new bytes. `finish-v5.sh` remains v0.1-only.
- Existing focused Node VM regression re-executed against exactly matched artifacts: **22/22 PASS** including v0.1 response byte equality, version2 source/bake/client body SHA header equality, auth negative, wrong method/version negative, and no invented /v02 path. Auth/database **mocked**. Shell scripts syntax PASS.
- A first disposable generation iteration introduced a JS literal newline-escaping syntax error. Rebuilt via a literal replacement callback, reran real Node VM check and corrected it; test now PASS. Do not promote prior malformed candidate.

## Current exact selected candidate
- Server source: `GPOS_CDU_Original_v8_Rebased_v02_Exact_LKG_VersionSelector_SOURCE_ONLY_2026-11-07.ts`, SHA256 `31e55701fdd69fe8f00ef867ffddeffbefbff0defcd7b6eff36a16e69f368f7d`.
- Clean v0.2 bundle SHA256 `69de0f9bdc63947a25357622df93f67b95d4f068168ed016f892e8d5713f1a1d`.
- Clean v0.2 baker SHA256 `8b03665396c1eb1ca9c976e888f9f1dd1668ab2430e5db010ee8cc2da94fa4e0`.
- Clean v0.2 client SHA256 `536faa42ac861ee50aa174226e367b3e86872c0b2b9affa2e2072cc2edfad9c2`.
- JSON receipt and exact focused test preserved beside candidate.

## Stop/hold/next
- 🟢 Local corrected candidate + regression PASS. 🟢 Live original v0.1 service protected.
- 🟠 No real authenticated GET of v0.2 or phone bake. **LIVE function still v8**.
- 🔴 Previous Supabase deployment attempt refused by tool safety. **Do not retry/rephrase, use a different tool/provider, or transfer execution to Owner to bypass.** Owner GO does not override that gate. No alternate transport or file downloads.
- 🟣 Owner keeps installation/release and material privilege gates.
- **NEXT:** Only after a genuinely permitted resolution to the existing tool restriction: update the SAME service using the exact selected source, verify real v0.1 unchanged and authorized/unauthorized v0.2 readback, then Grandma/Lil Baker build. No false claim that this step deployed anything.

## Crew and continuity
Jenny/Mario/Luigi: one matched content handoff and hashes; Maya: actually executed isolated regression; Jerry: no manual courier and no route change; Marusya: preserves new selected candidate, supersedes earlier mismatched source-only candidate, original remains protected; Bone Mining candidate: later recipe rebase must invalidate stale shelf payload; dedupe/no award.
