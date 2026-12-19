# GPOS Fairies — Fairies Dwelling: Owner Naming and Dual-Platform Decision

Date: 2026-10-10
Status: OWNER DIRECTION RECORDED / ANDROID DESIGN & BUILD NOT YET STARTED / WINDOWS CANDIDATE NOT RELEASE-QUALIFIED

## Owner names (do not rename the family)
- Family/subsystems: **GPOS Fairies** (collective); individual named **Source Fairy**, **Delivery Fairy**, **Archive Fairy**, **Evidence Fairy**, later specialist candidates.
- Application/home for the Fairies, both platforms: **Fairies Dwelling**.
- Windows desired final executable: **Fairies Dwelling.exe**, not GPOS Fairies.exe. This is a name for a FUTURE properly branded versioned build, not a claim that the existing RC1 candidate was renamed or tested.
- Owner-created and intended final Windows destination: `C:\GPOS\Projects\STANDALONE\Fairies Dwelling\`. Physical existence reported by Owner, not independently verified. The previous `GPOS Fairies v0.2 RC1` Windows candidate in GPOS Library is immutable predecessor; no overwrite / silent cosmetic change.

## Android/phone product line
- Build a separate, real installable Android application also called **Fairies Dwelling**. NOT a Windows EXE in an APK wrapper and not just a browser preview.
- Target phone source shelf: visible `Internal storage/GPOS/Projects/STANDALONE/Fairies Dwelling/` (Termux `$HOME/storage/shared/GPOS/Projects/STANDALONE/Fairies Dwelling/`).
- Phone test APK destination: `Internal storage/GPOS/APKs/TEST/Fairies Dwelling/`; phone release APK destination: `Internal storage/GPOS/APKs/RELEASED/Fairies Dwelling/`; preserve rollback/archives under established APK policy.
- Use existing Android APK Builder / qualified GPOS production road and existing free infrastructure. No new paid subscriptions, unsupported bridge bypass, security bypass, or RDC.
- Independent versioning: **Windows shell version**, **Android shell version**, and **individual Fairy capability versions/qualification** must remain distinguishable. Only label what is actually built and tested.

## Product concept: one family, two platform shells
- Each shell shows the Fairy family, availability per device, assigned tasks, permissions, receipts/history, and status (implemented/offline-tested, local-device-qualified, remote-qualified, planned/locked).
- The first working specialization remains Source Fairy (currently built and offline tested in the Windows candidate; real Windows acceptance still pending). Do not assume the Android Source Fairy is implemented until ported and tested.
- Planned locked specialists: Delivery Fairy, Archive Fairy, Evidence Fairy; later Session Fairy (organizes text, PNG/JPEG, video capture/evidence) and Insertion Fairy (file recovery/organizer use case) as future candidates. Session/Insertion design discussion follows the agreed Diablo recording proof checkpoint and should not interrupt the current project.
- Every Fairy is a named capability/identity that can coordinate a qualified worker. **Fairy != unrestricted OS worker**. Workers/engines remain existing qualified machinery; no duplicate universal factory, no unrestricted commands, no implicit access to other devices, profiles or users.
- Android native file access requires scoped storage/document picker and explicit user approval; do not request broad storage access by default. No auto-transfer between Windows and phone without a verified, authorized channel.
- Phone UI proposal: compact Fairies cards, clear READY / PLANNED / LOCKED states, detail views showing `Can do`, `Cannot do`, `Needs permission`, and `Test evidence`, with task handoffs and visible progress. Preserve the conceptual visual family but request OWNER VISUAL PREVIEW KEEP/CHANGE/REJECT before implementing the phone design.

## Production sequence and gates
1. Marge/Jenny produce bounded mobile brief and platform feature truth table.
2. UI Forge creates phone-specific preview (not simply resized Windows), Kolobok/Jerry perform visual/semantics checks, Owner KEEP/CHANGE/REJECT; freeze approved appearance via Liquid Nitrogen.
3. Build minimum Android shell plus capability registry and honest locked cards. Source Fairy native action only when ported and tested with scoped storage permission.
4. Run code, security, Android install and device QA, actual mobile workflow, character QA, Team Karren, Farnsworth, Homer Taste the Batch on phone, Spike release decision, Marusya closeout.
5. Separately complete the Windows candidate's real Grandpa runtime check; only then produce and stage `Fairies Dwelling.exe` into Owner's folder through an authorized non-RDC file delivery road.

## Boundaries / present truth
- No APK built by this memo. No Windows file written to Grandpa. No deployment completed.
- Prior Windows candidate remains `GPOS Fairies v0.2 RC1` until an independently produced, retested, properly named Fairies Dwelling candidate exists.
- Full study PDF cataloging all GPOS subsystems and Fairy abilities remains deliberately deferred to another day.

## Crew / Marusya delta
- Name and target location recorded.
- Current implementation remains smaller than the proposed family.
- Bone Watch: multi-platform capability registry requires platform-qualified status and per-Fairy permissions, not a global `ready` flag.
