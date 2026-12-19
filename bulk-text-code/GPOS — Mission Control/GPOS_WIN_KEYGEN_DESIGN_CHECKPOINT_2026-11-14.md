# GPOS WIN KEYGEN — Design checkpoint, 2026-11-14

**Status:** 🟡 PROPOSED VISUAL DIRECTION, 🟣 OWNER DESIGN APPROVAL PENDING.
**Existing factory:** GPOS Production Cycle CURRENT approved 2026-10-09, design-only slice. This is a standalone checkpoint artifact, not evidence that GPOS's external CURRENT repository was updated, that UI Forge generated native UI, or that an EXE was built.

## Owner-approved scope (discussion)
- A new, separate **Windows WIN KEYGEN** application; keep Android KeyGen, PIT STOP, and other apps untouched.
- One simple, offline Ed25519 signing identity per Windows application, created after entering the program name; never overwrite a previously established identity.
- Existing identity can be reopened, used for updates, checked, backed up, and recovered.
- Grandpa laptop primary storage and removable USB backup; no online key transfer.
- Optional original funny old-school 8-bit music, controlled by Play/Stop, isolated from security operations.
- Owner does not want an elaborate vault or unnecessary password bureaucracy.
- This application creates a signing identity; it does not by itself solve the existing PIT STOP test-key-to-permanent-key migration, release authorization, Windows Authenticode signing, or Supabase publishing.

## Marge — Master Brief (design direction candidate)
Working look: **RETRO SIGNAL / PROFESSIONAL UTILITY**. The humor lives in the chip-music button and subtle pixel details; the functional work area stays sharp, calm, restrained, and readable. A compact native Windows desktop window, approx. 760x490 reference canvas (not frozen dimensions), dark graphite/night-navy outer housing, warm champagne metal highlights, muted phosphor-green status, generous spacing and strong typographic hierarchy. No giant header, no clutter, no cyberpunk dashboard. Product identity separate from existing Android KeyGen; shared GPOS family only.

Screen hierarchy:
1. Header: GPOS / WIN KEYGEN — OFFLINE; compact status indicator; small music Play/Stop.
2. Program name entry with clear example PIT STOP and a prominent CREATE PERMANENT KEY action.
3. Inactive/no-key state = 'NO KEY CREATED' (never show invented key or fingerprint). Later existing-key state shows public fingerprint / status, not the secret.
4. Storage summary: GRANDPA (main) / USB (backup) with truthful connected/saved/verified indicators only when actually implemented.
5. Lower-priority LOAD EXISTING, VERIFY, BACK UP and RECOVER actions; exact command layout subject to design acceptance and engineering scope.
6. Small footnote: 'One application. One permanent identity. Reuse for every update.'

## Jenny — specialist brief / engineering risk questions (not permission to code)
- Design and implementation must keep secret-key generation offline and use qualified cryptographic primitives, not novel homemade encryption.
- Existing program name must never automatically replace an existing private signing identity. A clear refusal/restore path is essential.
- For backups, verify both write and restore/compare; keep file paths/selectors accessible to nontechnical Owner.
- A key-management program and an update-signing/publishing tool have different responsibilities; exact handoff is a separate engineering discussion.
- Music is strictly optional, original, and decoupled; no playback implementation or audio file has been produced.

## QA interpretation
- Jerry: reduce fields and friction; no key or backup status shown as proved without evidence; no large/ugly headings.
- Kolobok: later check visual spacing, alignment, readable body copy and Windows scaling before acceptance.
- Owner is design authority, not automatically approved by this draft.
- UI Forge M7.1 historically supports geometry checks, not proof of aesthetic quality or native integration; no UI Forge engine was run here. The in-chat preview is a manual design representation only.

## Next gate
🟣 Owner accept / modify / reject **visual direction**. Only after explicit design approval, produce a frozen Jenny implementation brief and authorize a build separately. No native build, signing keys, OS files, PIT STOP folder, Supabase objects, Android package, or protected artifacts were changed.

## BONE WATCH
Candidate: separating sober primary security task from optional retro personality may preserve UX delight without introducing operational risk. Must dedupe/appraise before treating as Bone. No XP/Bone.
