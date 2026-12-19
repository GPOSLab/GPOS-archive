# GPOS / PIT STOP — LAB02 live Supabase gateway field checkpoint

**Date:** 2026-11-13 America/Toronto (live work 2026-11-14 UTC)
**Current home:** `/GPOS/Projects/Pit Stop/`
**Owner authority:** GO to move from source candidate to one bounded isolated LAB02 real-cloud test. No protected production change or Grandpa installation permission.

## Plain English / exact status
The independently named LAB02 Edge Function was really deployed in the existing `GPOS Grandma Relay` Supabase project. The functions tool returned ACTIVE v1, and a separate live `get_edge_function` call verified that the deployed code reads only `windows/pitstop/lab02` and has a fixed expiry.

**This does not yet give a working online update.** Live Storage SQL confirmed zero LAB02 objects. The connected Supabase plugin supports Edge deployment but has NO Storage object upload operation; the local container has no external network access. An attempted external web GET could not provide a trustworthy HTTP response. No package was downloaded from Supabase and no Grandpa update occurred.

## Verified live target
- Supabase project: `jovkiokgorpwfblcmyce` (existing project, no new project).
- New isolated Edge Function: `gpos-updates-pitstop-catalog-lab02`; deployed version `1`; status `ACTIVE`; `verify_jwt=false` to support the current unauthenticated Windows lab client, read-only signed releases only.
- Edge function ID: `7cbac2d6-285e-428d-8000-6e1b7135c4e8`.
- Deployed bundle hash `a3474f16ba45d18ae49447f0693112c2e19a06bd59c8ba3748cb06ddc3473948`.
- Local copy of deployed source: `LAB02_EDGE_DEPLOY_CANDIDATE_PUBLIC_TESTKEY_ONLY_2026-11-13.ts`, SHA256 `5b12a66df7dad9ad48ea9b9a3aeb440ab20a329420d8833522ce6366b9cd1ed1`.
- Public Ed25519 **test verification key** embedded in deployed source (public only, no private signer key). Old private signing seed remains local disposable custody, *not a production publisher key*.
- Expiry: `2026-11-30T23:59:59Z`.
- Private bucket `gpos-updates` confirmed `public=false`.
- **No storage files uploaded** in LAB02 prefix; deployment is source-only and cannot serve a valid manifest or release yet.
- Existing `gpos-updates-pitstop-lab01` ACTIVE v1 and `gpos-updates-pitstop-publisher-lab01` ACTIVE v1 unchanged.

## Exact missing Storage objects (source bytes already prepared and signed)
Upload to existing PRIVATE bucket `gpos-updates` (no upsert, no overwrite):

1. `windows/pitstop/lab02/signed-catalog.json` — exactly 839 bytes; SHA256 `e2b4e077fe2f7b66d1ee090b454d12b8047806b1d20fcaaad4b62f7df0a877de`.
2. `windows/pitstop/lab02/PitStop_SELF_UPDATE_1.3.0.zip` — exactly 2,667,611 bytes; SHA256 `9e0a320091e4b2e52df1d87daf47df533e3f75506d241579245d1e6978a4cd58`.

Prepared exact upload copies in `/mnt/data/signed-catalog.json` and `/mnt/data/PitStop_SELF_UPDATE_1.3.0.zip`. The original 6.62MB kit, original signed catalog, original release archive and source are preserved.

## Integrity/security truths
- The catalog is valid Ed25519 against the test key and describes the real prepared ZIP. This is NOT Microsoft Authenticode publisher signing.
- Function only accepts GET; reads signed catalog and exact version-named release; server verifies its signature before reading ZIP, checks its archive hash and size; no generic user object path is accepted.
- `verify_jwt=false` means the lab test release *would be downloadable* to a caller who knows its URL if both objects are uploaded. Do not treat the private Storage bucket as customer-authentication of the Edge Function. This is a deliberate test-only release, not a production deployment.
- Test key is ephemeral/non-durable; production needs legitimate key custody and rotation.
- Local source QA was positive; deployment tool's ACTIVE state is verified, but actual public HTTP manifest/package round-trip and Windows flight are **NOT PASS**.

## NEXT / exact GPOS stop condition
1. Current available Supabase connector has no Storage upload command. Do **not** invent SQL binary upload, overwrite LAB01, add a public privileged uploader, copy into unrelated services, or send service-role secrets to a client. HOLD package publication at this tool boundary. Authorized user may place the two files in the exact private bucket paths through Supabase dashboard, or use a future supported Storage upload connector/cloud browser workflow.
2. After upload, query live Storage metadata and read back signed manifest/package from the Edge endpoint; verify exact 839/2,667,611 bytes and both hashes. Do not call ACTIVE alone an update PASS.
3. Only then the Owner runs the *one* qualified native Windows disposable cloud flight v1.2.0 -> v1.3.0, with on-screen install consent and evidence receipt. Previous installed v1.2.0 legacy trial cannot bootstrap cloud; use the already-prepared online-capable starter only once.
4. Keep Marge Graphite/CRT complete native visual acceptance, rollback failure, permanent signer custody and final production release under separate gates.

## Verdict
**GPOS:** 🟢 isolated LAB02 function deployed; 🟠 no Storage assets or live HTTP receipt; 🟣 no native install or permanent promotion.
**DM:** Agree. This is a real cloud infrastructure increment, not the requested end-to-end cloud upgrade yet.
**Jerry:** no repeat local ZIP proof; protect Owner from inappropriate manual test loops and false-green labels.
**Marusya:** additive real live state, not superseding the tested former online and local flight artifacts.
**Bone Watch:** Candidate seam: deployment connector can mutate function source while lacking storage object write; verify complete capability chain before promising end-to-end publishing. No Bone or XP awarded.
