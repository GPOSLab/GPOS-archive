# GPOS PIT STOP — Native Windows Recovery and Repeat-Update Repair Workcard
**Date:** 2026-11-08 (Toronto)  
**Existing home:** `/GPOS/Projects/Pit Stop/`  
**Scope:** Existing PIT STOP only; additive, read-only diagnosis and exact native-Go implementation handoff.  
**State:** 🟢 recovered architecture and live cloud code; 🟠 repeat-version updater incomplete; 🟡 native source bytes unavailable to this session; 🟣 design freeze/installation/release Owner HOLD.

## My English — what the actual problem is
The first PIT STOP online update worked at its tested scope, but the online delivery endpoint is tied to **one exact 1.1.0 ZIP**, not a changing list of releases. A future 1.2.0 cannot appear automatically in the current endpoint's manifest. Separately, the upgraded PIT STOP v1.1.0 test window reportedly disables the next self-update control. The latter needs a source-level inspection; do not assert an exact conditional without seeing the corresponding Go code.

A new ZIP from ChatGPT is not the answer. The real solution is to repair the current native Go program and its existing update channel, leaving its successful test release and rollback copy protected.

## Recovered CURRENT evidence
- Platform: **native Windows x64 Win32 GUI, written in Go**, cross-build target `GOOS=windows GOARCH=amd64 CGO_ENABLED=0`. It is **not** C#/WinForms, and browser previews are not the actual PIT STOP application.
- Existing reusable core: `SOURCE/internal/upgrade/upgrade.go`, shared across native GUI, packer, and test program in earlier kits; LAB02 retained its core byte-identically in the reported original.
- Existing self-update helper: `PitStop_SelfUpdate_HELPER_TEST_ONLY.exe` (a narrowly bounded disposable Windows helper). Existing logic: review/verify, back up old EXE, replace sacrificial EXE, restart, require startup acknowledgment, attempt rollback on failure. Backup and restart passed the Owner-reported Grandpa flight at the demonstrated scope, but failed-install rollback is not fully qualified.
- Nov 7 online variant: additional Go **onlinefetch** code and a Windows v1.0.0 client which fetched a private Supabase manifest and package before handing off to the unchanged helper after Owner consent. New and existing local Go tests passed in the recorded checkpoint; this is not proof of recurring versions.
- Exact source-kit pointers discovered in personal Library:
  - `/GPOS — Mission Control/GPOS_Pit_Stop_LAB02_FIX01_Windows_Field_Kit_2026-11-06.zip` — 16,324,492 bytes, Library file `file_00000000c4a881f5930710b6d9aa7dc5`.
  - `/GPOS — Mission Control/GPOS_PIT_STOP_Supabase_Online_Update_LAB01_TEST_2026-11-07.zip` — 7,280,527 bytes, Library file `file_0000000032ec81f5b867e5af1c2ff96f`.
  - `/GPOS — Mission Control/GPOS_PITSTOP_SUPABASE_RDC_FREE_PUBLISH_AND_TEST_2026-11-08.zip` — 7,307,583 bytes, Library file `file_0000000050d881f589175373eb5523ff`.
- **Critical file-access result:** Library entries and metadata were recovered, but the authorized raw-byte materialization endpoint refused these three ZIPs. No archive was extracted, no Go source file inspected, and no native GUI was changed or compiled in this session. Library metadata is not a source-code hash or verification of kit contents.

## Cloud read-only evidence checked LIVE on Nov 8
Supabase: existing active `GPOS Grandma Relay`, project `jovkiokgorpwfblcmyce`; private Storage bucket `gpos-updates`.

Storage `storage.objects` read:
`windows/pitstop/lab01/PitStop_SELF_UPDATE_1.1.0.zip`
- recorded size: 2,356,757 bytes
- object created: 2026-11-08 13:57:50.878346 UTC
- no other `windows/pitstop/%` object returned in that query.

Deployed `gpos-updates-pitstop-lab01` Edge Function **ACTIVE v1**:
- `OBJECT` fixed to the path above.
- `SHA` fixed to `bd28de8982afa591b7ad5aa86c2dbbab0d6d50f304ff0584301ac842ed1f4b4f`.
- `BYTES` fixed to `2356757`.
- `manifest` response fixed to `product_id=gpos.pitstop.selfupdate.test`, `channel=lab01`, `version=1.1.0` and this single package URL.
- lab access and deadline are fixed; it has no version catalog, no lookup for `current_version`, and no later-version selection.
- server hashes the ZIP before returning it; this is good test integrity but it is **not**, on its own, authenticated independent publisher signing.

Deployed `gpos-updates-pitstop-publisher-lab01` Edge Function **ACTIVE v1**:
- accepts exactly the same one ZIP (size/hash/path); `upsert:false`; a controlled lab publisher, not a repeat-release publisher.
- custom test token and fixed expiry (2026-11-30T23:59:59Z); no general production signing or universal update grant.

**DO NOT change these original deployed lab functions merely to make an unapproved next release appear.** Existing known-good test provenance stays intact.

## Confirmed versus awaiting exact source inspection
| Question | Evidence / disposition |
|---|---|
| Actual native UI technology | 🟢 Go + Win32 GUI established by prior build/field-kit records |
| Reusable updater parts | 🟢 Go `internal/upgrade` verifier and Win64 external helper established |
| Network/shelf live? | 🟢 Edge functions ACTIVE, and exact archive object metadata found; Nov 8 Owner field report of online success |
| Why 1.2.0 is not discoverable | 🟠 **CONFIRMED:** server manifest is immutable 1.1.0; publisher admits only that same release |
| Why v1.1.0's next button is disabled | 🟡 **REPORTED:** exact client-side condition still needs current Go source |
| Native CRT Industrial candidate | 🟡 Design direction only, not a frozen UI or native executable |
| General authenticated publisher and rollback | 🟣 Not qualified; release and protected changes held |

## Smallest permitted native production slice, once source bytes are readable
1. Open a **disposable copy of the existing Nov 7 online PIT STOP source** and record source-file SHA256s; also compare its `upgrade.go` and helper against the protected Nov 6 baseline. Never alter original kit or real installed EXE.
2. Identify existing Win32 window procedure, control IDs, `TEST SELF-UPGRADE` button enabling logic, version introspection and Go `onlinefetch` public API. Write an exact source-map with line references.
3. In **that same existing GUI**, make `CHECK FOR UPDATES` usable for subsequent versions, not only `1.0.0`. Keep it narrow, with normal Windows feedback: checking / up to date / update found / verification failed / installation requires approval. No speculative `✣` or `>_` permanent emblem.
4. Replace the one-version fetch assumption **in a disposable versioned endpoint candidate**, not the live LAB01 server: signed catalog/manifest or separately authenticated publisher trust root, product/channel/version ordering, content size + SHA256, hard maximum download size, secure HTTPS fetch, no arbitrary redirect to untrusted hosts, and independent signature verification before installation. Preserve signed publisher key material outside attacker-controlled manifest. Do not put service-role keys into the Windows client.
5. Reuse existing `upgrade.Review`, same exact helper/copy-then-switch path where compatible, Owner YES/NO installation gate, protected `LAST_KNOWN_GOOD`, startup acknowledgment and rollback.
6. Cross-build the actual changed Go Windows x64 GUI in a new disposable output, run Go unit/negative tests and `go vet`, independently verify PE/manifest/archive hashes, and only then request one bounded Grandpa native field flight. A cross-compile is **not** Windows GUI or rollback proof.

## Native design mapping — only when integrated into original source
- **Candidate:** CRT phosphor + restrained industrial Windows surfaces, cooler work area, decorative-header-only subtle scanlines, comfortable high-contrast labels, narrower sensible action buttons.
- Preserve working existing controls; put normal `CHECK FOR UPDATES` near version/status, and `INSTALL APPROVED UPDATE` only once a fully verified newer release is present.
- No green/cream bank-style return, no false status indicator, no permanent fake cross or unapproved terminal logo.
- Marge/Michelin/Moe review the *actual changed Windows executable*, not the old HTML candidate; Owner chooses final visual freeze.

## Bounded acceptance (no endless retesting)
**Positive:** `1.1.0 → 1.2.0` (future Owner-approved disposable fixture only); installed correct identity and version; source URL and trusted publisher verified; Owner consent; restart, acknowledgment, last-known-good retained.

**Negative:** current/latest equal (`UP_TO_DATE`); attempted downgrade; wrong product/channel; bad signature; tampered archive; truncation; oversized payload; refused access; expired/disconnected service; download cancellation; helper missing; protected path or reparse/junction; startup-ack timeout with rollback. Use only a few targeted changed-seam tests plus existing regression suite, then one true Windows field receipt.

**Release gate:** No native-source edit, installer, signing change, new cloud release, protected overwrite, public publication or production promotion is claimed here. No RDC. No ChatGPT Image Creator. No HTML production detour.

## Marusya continuity checkpoint
- **KEEP:** existing original ZIPs, Grandma Relay original LAB01 functions, 1.1.0 cloud fixture, protected installed original and `LAST_KNOWN_GOOD`, Download Manager Option C/Win95Plus, prior genuine Grandpa receipts.
- **NEW / VERIFIED:** read-only source-kit Library pointers; active cloud code pinning to 1.1.0; storage object presence, size and upload timestamp.
- **OPEN:** raw Go source availability; exact client disabled-button predicate; general signed manifest and publisher; actual native CRT candidate; full repeat-update / failed-install-rollback field tests.
- **OWNER HOLD:** design freeze, installation, signer, protected overwrite, release, cloud publisher replacement.
- **NEXT:** retrieve actual online-source ZIP **bytes**, preferably by directly attaching the existing Library kit into a conversation without new download/extraction, then inspect and patch only a copy of actual Go files. Do not rebuild an alternate program.

## 🦴 BONE WATCH / MINING FINDINGS (candidates only)
1. One successful updater flight plus a fixed-version cloud endpoint is a useful LAB proof, **not** a recurring update channel. Record as a general product-version seam for TOOL006 / Hermes / Jerry appraisal.
2. Library metadata can locate authentic-looking kits while raw-byte access remains unavailable; source recovery must distinguish **pointer found** from **source opened**.
3. Native GUI work must route to native source and native acceptance; browser palette proof cannot satisfy Win32 app quality or end-to-end update QA.

No new Bone ID, XP, independent character execution, native Windows PASS, or app release awarded.
