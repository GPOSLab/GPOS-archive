# Pocket Reader TEST01 — Hands one-paste continuation CURRENT — 2026-12-02
Owner: “We can use fully termux already.” Existing pre-bake GO; baking HOLD. Supersedes previous parcel command, not source or admission evidence. Read actual previous delivery and native handoff checkpoints. SQL checked old ab0c64b5-6047-48a2-9648-408c2bb8dde6 at 19:26:10Z: expired, unreceived, size/hash match. Conditional resend of exact stored payload using existing H1 inbox, enabled target and absence of pending inbox/execution jobs. New 0ffb760f-18d0-40be-8eb7-50ebae20f5e8 created 19:26:20.137703Z, expires 19:41:20.137703Z (14:41 Toronto). Independent SQL readback size/hash true, received_at NULL, pending jobs zero. Same 140321 bytes SHA256 ff8ee2150adf324e1c431d0b8768f07abf9eeb69c1bb65e154607b275ae713df, transport filename GPOS_Reader_TEST01_Native_PreBake.zip. Old row retained. Owner explicitly invokes local inspection after receive and hash check; no remote execution job, Core/schema/permission/STOP change, baking/signing/install. No actual native result yet.

One paste:
```sh
id=0ffb760f-18d0-40be-8eb7-50ebae20f5e8
p="$HOME/GPOS/Hands/Inbox/$id--GPOS_Reader_TEST01_Native_PreBake.zip"
bash ~/GPOS/Hands/hands_v02 receive "$id" &&
printf '%s  %s\n' ff8ee2150adf324e1c431d0b8768f07abf9eeb69c1bb65e154607b275ae713df "$p" | sha256sum -c - &&
python "$p" --run-prebake
```
Expected PREBAKE_TYPECHECK_AND_NEWAPI_PASS; CHECK inbox and inspect actual native result. No blind retry. Typed Reader QA return remains unqualified. GPOS/DM GREEN delivery preparation, YELLOW receive/native inspection, PURPLE baking. Jerry: retain established Termux-first route. Candidate learning: combine explicit local receipt, independent checksum and authorized inspection with failure short circuit; not new execution authority or awarded Bone/XP.
