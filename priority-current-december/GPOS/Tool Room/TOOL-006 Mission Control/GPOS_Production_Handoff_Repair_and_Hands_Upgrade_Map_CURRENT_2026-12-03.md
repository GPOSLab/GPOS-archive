# GPOS production handoff repair and Grandma Hands upgrade-map addendum — CURRENT 2026-12-03
Owner reports third/fourth recurrence of download-first bake delivery after established ONE-PASTE; requests repair, finish Grandma Hands on upgrade map, clearly differentiated Termux signing prompts, eventual chat-approved automatic signing. This additive checkpoint in existing TOOL006 supersedes download-first as normal manual handoff (including optional Downloads instruction in CDU pre-bake checkpoint); does not create a second factory, grant remote execution, change protected source or supersede unrelated Owner HOLDs. No new spending.

## Jerry defect / immediate delivery contract
Before handing off any phone bake: recover accepted current product and existing Lil Baker recipe; if qualified Grandma Hands route unavailable, use complete self-contained INLINE copyable ONE-PASTE recipe in chat. No attachment/download/path-transfer requirement by default. A stored recipe, link, abbreviated placeholder, snippet missing embedded payload, or claim that recipe is ready is NOT completed inline delivery. If actual length/platform prevents faithful inline transfer, declare HANDOFF_HOLD, explain limit, and keep original recipe protected; do not silently substitute download or pretend delivery. Owner must not repeat this rule. Check current source pins, exact device/package, no-overwrite, native success/failure markers, one complete recipe, no secrets. Separate build/sign/install/release. Source-only rule; not an installed chat runtime hook. Current CDU v2.2 recipe remains unsigned and not yet run; not pasted in this record. Exact existing recipe SHA a88b85fa6b138c0cb106d9fa16c7243cb0801029334de2775f887a990b41e44f, 32864 B, file_0000000076f881f5b1489ec5c1aefa31. CURRENT pre-bake file_00000000aedc81f58c5a343877c093c9: actual field package com.gpos.cdutools.polish, v2.1 code2; provisional v2.2 code3 same package; old test key generated/deleted, custody and installed cert not independently verified. SIGNER_IDENTITY_HOLD; no new key or uninstall/overwrite.

## Manual prompt convention — Owner requirement, candidate implementation not deployed
Routine progress lowercase, distinct uppercase YOUR ACTION REQUIRED / ENTER KEYSTORE PASSWORD (or exact action), bold/yellow ANSI when tty supports colour, plain uppercase fallback. Success green; failure red, explicit HOLD reason and next action. Do not uppercase password itself, echo secrets, expose passwords via command line, logs, chat, receipts or automatic clipboard. Only show prompts that actually await input; no false PASS. Cancellation and EOF fail closed. Apply to actual qualified existing signing adapter when reopened, not to unsigned bake or stale signer script. Local display helper prototype/test evidence separate; no native prompt test or integration claimed.

## Upgrade-map priority — existing Grandma Hands Job003, existing TOOL006 and Bakery/KeyGen
Prior Hands-first KeyGen direction file_00000000e89881f58e652be51a755427. Latest recovered post-Reader parked scope file_000000005f3881f5a006e6ad6b023546 (Dec2): preserve LAB17 v02/Core v20 and LAB18 candidate; Reader parcels intact, no ACK/report, cause unresolved. This Owner instruction adds priority and explicit production acceptance; does not assert Reader finished or authorize bypass of its gate. Existing Phase06 patient can remain unsigned/manual; Grandma Hands completion is a priority cross-cutting upgrade after existing Reader gate, not a new numbered phase or competing route. Existing Phase01 file_00000000922c81f5984fdc4366ec6571; additive record only, no live DB write.
1. Re-enter actual Job003 LAB18/Reader failure and inspect exact existing Pocket Inspector, Universal Finger, Pacemaker, Medicine Cabinet, Doorbell, Supervisor, TOOL006 contracts. Recover bounded independent failure/health reporting. No assumed automatic execution.
2. Qualify typed result return, two-way bounded transfer with hash, ACK distinct from actual outcome, recovery/timeout/STOP and duplicate/replay refusal. Existing LAB18 and Reader/Bakery profiles; no routine screenshot courier.
3. Finish authenticated, narrowly scoped Owner approval ingress and wake/claim path. Bind job ID, exact input hash, operation, target/package, version, signer fingerprint, expiry, one-use authorization and STOP; no arbitrary shell, blanket Termux rights or chat words treated as cryptographic proof.
4. Connect only existing qualified Lil Baker/Mayya/KeyGen procedures. Grandma Hands first, KeyGen modernization second; prior 06F FIX05 synthetic signing/publication field PASS file_0000000043ac81f5b43a1b28b4bf1b84 is NOT permanent signer custody, deployed production CLI or real CDU update. Local protected credentials, package certificate matching, verified recovery/backup, explicit approval; no new key without Owner permission. Never transmit passwords to chat or assistant. Where system requires local unlock/confirmation retain it. Sign exact approved unsigned hash, verify resulting APK signature/cert/hash, return receipt, do not install/release unless separately approved.
5. Real product acceptance: one bounded chat-approved bake, then separate explicit chat-approved sign with no routine paste/download/file movement/screenshots/password entry IF qualified local credential custody permits; independently verified outcome, refusal for wrong/expired/replayed scope, failure/STOP/offline handling, preserve LKG. Physical OS security prompts may still be mandatory. Do not claim future automatic execution until demonstrated on S9. No live device, cloud, credential or release changes in this job.

## Disposition
GPOS ORANGE recurring handoff defect; GREEN rule repair recorded; YELLOW prompt source pattern and Hands roadmap qualification; PURPLE signing/automatic execution until proof/authority. DM agrees: Owner approves decisions, machine transports and executes only verified scope. Jerry flags recurrence; Marusya additive CURRENT record; Dobby/Gertruda/Bone Smuggler candidate learning: delivery complete means executable payload reaches intended surface, not a link to it. No Bone/XP. Exact original checkpoints preserved; no governing skill code updated, no live integration or database mutation.

## Local prompt formatting evidence
A source-only Bash formatting helper was syntax-checked and exercised with five actual subprocess checks: plain stderr, ANSI bold yellow on a pseudo-terminal, NO_COLOR fallback, TERM=dumb fallback, unknown prompt refusal. 5/5 PASS. It does not read passwords, modify recipes, sign, or grant permission. Existing signing adapter integration and native S9 rendering remain HOLD. Proposed exact implementation is retained below for later integration, not a new production tool:
```bash
# Source-only formatting helper for existing signing adapter. No key handling or signing.
# Call immediately before actual local input; never pass a password as an argument.
gpos_action_prompt() {
    local action="$1"
    case "$action" in
        'ENTER KEYSTORE PASSWORD:'|'ENTER KEY PASSWORD:'|'CONFIRM SIGNING [y/N]:') ;;
        *) return 64 ;;
    esac
    if [ -t 2 ] && [ "${TERM:-dumb}" != dumb ] && [ -z "${NO_COLOR+x}" ]; then
        printf '\n\033[1;33mYOUR ACTION REQUIRED\033[0m\n\033[1m%s\033[0m ' "$action" >&2
    else
        printf '\nYOUR ACTION REQUIRED\n%s ' "$action" >&2
    fi
}

```
