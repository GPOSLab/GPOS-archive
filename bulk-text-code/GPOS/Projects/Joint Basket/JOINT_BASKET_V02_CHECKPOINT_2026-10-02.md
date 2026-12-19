# JOINT BASKET v0.2 — CHECKPOINT — 2026-10-02

Status: 🟡 BUILD + CLOUD BACKEND GREEN / PHONE RUNTIME PENDING

## Proven v0.1 runtime
- app launch
- manual Add Item
- local persistence
- Wanted -> Approved
- Open retailer product
- Amazon/browser Share -> Joint Basket

## v0.2 build
- GitHub branch: joint-basket-v0.2
- source commit: 9c43a5b6e805353e1961f920157206d5d71bb467
- workflow run: 37094452068
- result: SUCCESS
- deterministic QA: 21/21 PASS
- APK bytes: 27,021
- APK SHA-256: 7144b75e340160be6937a2ede4fe19e8b53807139a02e2dc6baf9029e6d5f8b4
- cleartext traffic blocked
- Android Share intake retained

## Proper-look repairs
- raw retailer URL removed from basket card
- clean rounded item cards
- Wanted / Approved / Bought / Declined status chips
- actions split into readable rows; no wrapped Approve button
- Open product is explicit
- cleaner spacing and typography
- shared product title is prefilled when Android supplies it

## Cloud backend
Supabase project: jovkiokgorpwfblcmyce
Edge Function: joint-basket-api v3 ACTIVE
Tables:
- public.joint_households
- public.joint_members
- public.joint_items

Security boundary:
- RLS enabled
- direct anon/authenticated table privileges revoked
- member tokens stored server-side only as SHA-256 hashes
- join codes stored server-side only as SHA-256 hashes
- server enforces status-transition and delete boundaries

## v0.2 intended phone behavior
- existing v0.1 local items auto-create an owner cloud basket and migrate when possible
- fresh phone can Start new basket or Join existing basket
- owner gets a 10-character share code
- second phone joins using that code
- cloud list/status/delete operations use member token
- retailer checkout remains outside Joint Basket

## Current HOLD
- v0.2 install/runtime on Samsung
- HTTPS API call from Android
- two-phone join/sync
- cross-phone status propagation

## Next exact action
Install Joint Basket v0.2 on the Samsung phone and run first cloud bootstrap.
