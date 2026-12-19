# GPOS AntiSKID — Evidence Fairy receipts → existing TOOL006/Sanity
**Date:** 2026-10-29 America/Toronto  
**Classification:** exact-file-pinned, explicit **local source-only candidate**, not deployed or installed.

## Beer-English
The Evidence Fairy checked two actual GPOS documents in the previous bounded Linux lab job and issued receipts. This surgical existing TOOL006 front door now **reads those two receipts** at its existing Sanity return gate, recomputes both files' SHA-256 fingerprints and checks exact job/worker identity. Tampered bytes or receipts stop it. A separate intentionally failed QA job **still ends HOLD**, even though both earlier receipts are valid. No new bartender, inspector or separate dispatch booth was built.

## Bounded operational proof
- Existing Oct 25 TOOL006 original zip SHA256: `611bc27d8f816dee24fa185f51fd2dd4a4f91e05822f1c5df8f21a83ff96b769`, unchanged.
- Prior Oct 29 Sanity source SHA256: `9694c050dce0319f19c8ed0e0e3d841e5a0944a272c4ff144269a3fe4fce3d14`, unchanged in prior archive.
- Existing LAB06 source ZIP SHA256: `c375f883d5d698eebb49be98131471ac490a264a9b1f73153b5fbdd224ada0c9`, unchanged.
- Current surgical candidate source SHA256: `372d4eb70c31275ffd93ed62c973efc35f690a8c0b72c9639796d60f11688fe2`.
- Two exact prior Evidence Fairy receipts: `RECEIPT_sanity.json` and `RECEIPT_step5.json` issued by existing LAB06 worker in previous Turn, not reissued in this step.
- The new optional `--attach-evidence-handoff` flag only reads fixed files inside the disposable root `EVIDENCE_FAIRY_HANDOFF`; it is **not** an authenticated ChatGPT message route. No arbitrary user-supplied file path or external URL.
- Normal run **four** real existing Slice02/LAB06 worker successes; Sanity result `LOCAL_SANITY_VERIFIED`; prior two attestation receipts reconciled; final `VERIFIED_EXPLICIT_LOCAL_ENTRYPOINT`.
- Negative QA run **five** real worker successes and **one** expected refusal; Sanity result + final `LOCAL_QA_INCIDENT_UNRESOLVED_HOLD`; same two valid prior receipts did **not** override QA incident. The first attempted negative call was correctly refused because `GPOS_LAB_NEGATIVE_TEST=1` was absent; it was then invoked with this explicit existing disposable-only guard, no hidden bypass.
- Independent targeted negative witness: **20/20 PASS**, including modified source, modified receipt, removed/swapped receipt, symlink, forged success, protected-original integrity, nonpromotion, actual normal/negative worker results.

## Source-only assembly (NOT a production install instruction)
1. Recover protected exact original Oct 25 Slice03 and the prior Oct 29 Sanity candidate in a **new disposable lab copy**.
2. Replace the **copy only** of `gpos_tool006_frontdoor_slice03.py` with `GPOS_AntiSKID_EvidenceFairy_To_Existing_Sanity_SourceOnly_2026-10-29.py`.
3. Stage exactly the included `EVIDENCE_FAIRY_HANDOFF/` files into that copy. These are **pinned historical evidence records**, not a general dynamic job intake.
4. Within authorized disposable Linux lab, explicit CLI can add `--attach-evidence-handoff` to the original supported owner phrase and `--workstream AntiSKID`. Do not install, dispatch automatically, or convert fixed caller arguments into authenticated chat origin.
5. Reuse existing stage and Owner gates for any future production integration. No new caller identity guarantee or general source-recovery capability is implied by this package.

## Limits / next
- This code does not invoke the Evidence Fairy; it consumes her **real prior receipts**. Existing Slice02/LAB06 main worker chain DID execute normally and in negative QA during this step.
- The historical Evidence Fairy worker receipts are **hash-bound and local**, not cryptographic authentication of a ChatGPT message, not product/release approval and not proof of protected Dropbox ZIP restoreability.
- `R-014F` remains OPEN until unprompted natural-use proof on a different real GPOS task. Chat-wide automatic command and worker ignition are still unproven.
- Source-only candidate, receipt pack and Marusya checkpoint belong to existing `/GPOS/Tool Room/TOOL-006 Mission Control/` and `/GPOS/Donkeys_Laboratory/`. No new department, Fairy, paid tool, phone work or live deployment.

**GPOS** GREEN local receipt handoff and correct QA HOLD; ORANGE native hook; PURPLE Owner production gate. **DM** YELLOW: this safely plugs two qualified records into the existing return gate but is intentionally narrow and does not independently solve all-chat ignition.

**BONE WATCH:** `prior worker attestation == file identity observation`, not `overall mission accepted`. Existing receipt-vs-effect lesson reinforced; no new Bone/XP.
