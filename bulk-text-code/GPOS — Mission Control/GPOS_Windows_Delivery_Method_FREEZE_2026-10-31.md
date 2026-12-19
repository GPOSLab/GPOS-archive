# GPOS — Windows Portable Artifact Delivery Method

**Date:** 2026-10-31  
**Authority:** Owner instruction: “here we go..freeze this method for windows delivery”  
**Status:** 🟢 OWNER-ACCEPTED DELIVERY PATTERN / FROZEN  
**Scope:** Delivery of GPOS portable Windows executables and their test kits through the current ChatGPT conversation. Does not prove Windows runtime/installation or qualify unrelated delivery channels.

## Frozen method

1. Build/identify the **actual existing artifact** and verify its exact local `/mnt/data/` path in the active container session. Confirm file existence and relevant ZIP integrity/hash when packaging makes that appropriate. Do not rebuild just to retry delivery.
2. For a Windows test package, prefer **one small ZIP** containing the actual portable `.exe` file(s), source/receipt where applicable, and simple instructions. Preserve protected prior versions.
3. In the user-facing final message, display **one conspicuous, clickable Markdown download link** using the verified `sandbox:/mnt/data/<exact-filename>.zip` path. Do not replace the link with an inert filename, decorative UI card, or text claiming an attachment was sent.
4. After providing the link, describe status truthfully: verified file and link authored; **Owner-confirmed delivery only after Owner indicates the download worked**. Browser-download success is not proved by local hashing alone.
5. **Never switch to Google Drive, Dropbox, external storage, repositories, email, or other off-chat delivery without fresh, explicit Owner authorization for that destination and operation.** A broken chat link is not permission for a cloud fallback.
6. Use FLYPAPER / WRONG DOOR, Jerry and Marusya on recurrence: retain original artifacts; diagnose delivery separately from build and platform qualification; do not loop/rebuild without a meaningful delta.

## Grounding / acceptance evidence

- User previously supplied screenshots showing unusable/absent native card presentations and a failed ChatGPT delivery action.
- GPOS then sent a direct clickable Markdown sandbox link to the existing `GPOS_USB_Tester_v0.3_Portable_Kit.zip`.
- Owner subsequently said: **“here we go..freeze this method for windows delivery”**. This is direct Owner acceptance of the route. No independent browser instrumentation is claimed.
- Target program's real Windows execution, Fairy dispatch and general release remain under independent gates; this delivery pattern does not waive them.

## Continuity / non-supersession

**KEEP:** v0.3 LAB01 source, receipts, original RC2, current release HOLD, prior delivery failure evidence.  
**NEW:** Explicit Owner-frozen Windows direct-link delivery method.  
**SUPERSEDED:** Default fallback to external cloud storage or label-only pseudo-attachments.  
**HOLD:** Cloud transfer absent express authorization; any claim of successful Windows runtime until field evidence.  
**NEXT:** Reuse this method at the next actual Windows-delivery event without asking Owner to repeat the rule; verify exact active file path before linking.

**Source placement:** Local conversation checkpoint. This document is **not** evidence of an automatically updated Project Source/Library CURRENT or installed global dispatcher. If copied into durable GPOS governing records, retain its date, Owner acceptance and applicable CURRENT precedence.

## BONE WATCH / MINING FINDINGS

Existing FLYPAPER / ALREADY IN THE CELLAR lesson reinforced: actual Owner-visible link delivery is a separate postcondition from archive integrity or a claimed attachment. Dedupe against existing delivery-gate findings; **no new Bone or XP awarded**.
