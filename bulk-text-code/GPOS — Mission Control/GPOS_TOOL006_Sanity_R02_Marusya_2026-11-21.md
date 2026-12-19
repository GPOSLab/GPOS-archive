# GPOS — Sanity R02 / AntiSKID surgical return repair

**Date:** 2026-11-21 (America/Toronto)  
**Existing primary home:** `/GPOS/Tool Room/TOOL-006 Mission Control/`  
**Owner scope:** explicit `@gpos-universe @gpos-character-crew @gpos-fairies-dwelling @gpos-mission-control-antfarm` and “let's do good sanity fix” after Atlas↔Plumbing↔TOOL006 R01. CREATE + local tests, not installation/deployment, credential/auth changes, source overwrite, or release.

## My English — incident, correction, proof
A genuine old TOOL006 dispatcher receipt could be reattached to **another unexecuted job** by R01’s original `check_return` and still result in `LOCAL_VERIFIED_RETURN`. All underlying file hashes were genuine, but the **new job was never executed**. This is a source-reproducible false-success finding, not just a hypothetical risk.

**R02 surgical source-only repair:** a copied TOOL006 front door now requires a pre-dispatch Sanity observation of an empty exact receipt/audit slot, records a same-process invocation witness bound to the admitted job, work card and contract, then accepts the returned receipts only if new files appear in the correct slot after that observation. It rejects attached old receipts, wrong-job/wrong-path return, and explicit unresolved QA/success-denied evidence. The returned record has `overall_mission_verdict=HOLD_UNAUTHENTICATED_AND_NOT_DEPLOYED` even when the **local preview test** passes.

**Not a new dispatcher or gate.** This implements existing October 29 TOOL006 AntiSKID/Sanity receipt-vs-effect method and reuses R01's existing Atlas and Plumbing checks. The original R01 and TOOL006 sources are preserved. No native ChatGPT principal proof arises from an in-process token or file timestamps; a disk writer with uncontrolled privileges can spoof local artifacts. In this bounded test, the exact causal sequence is verified by the test harness, not by an external authentication authority.

## Original-source identity / surgical change
| File | SHA-256 |
|---|---|
| Preserved R01 `gpos_atlas_plumbing_r01.py` | `5a808c9ad8190a00909b481d8d5a8f64e94e82c428024796d5ed637e3579fa8d` |
| Preserved R01 copied front door | `b04bc342fdd0689881c30a710e0577035025e79133df6dc3ea6658027aaffe59` |
| Preserved original TOOL006 bridge ZIP | `22c6828204a6d42a60369641d6a8e0373863f581e00c4352ad9e3b37b0a715ea` |
| R02 additive helper | `f15170cfd6158785689533bfacbbc4122c7e450a1a54d90ef85bd13b1b8329d8` |
| R02 copied front door | `6ebce27e21ecca0a7260ba256b56c85c07f1303d84dc16918a2d03916b702403` |

New R02 code modifies only the **copied** R01 helper return boundary and copied front-door admission wiring. Original twelve top-level TOOL006 front-door function/class AST definitions are unchanged. The original bridge ZIP, AUG01–AUG03, the R01 work card, Atlas, Department Registry, Inside Job Warehouse Blood Pact, Bone Notebook and BN-006 Bone Museum HOLD are not edited.

## Actual QA — do not combine unrelated tiers
1. **Before repair:** in `proof_of_defect/defect_proof.json`, R01 `check_return` accepted historical dispatcher/audit hashes for `GPOS-R01-DIFFERENT-UNEXECUTED-JOB` with **no new dispatch**. This confirms the defect.
2. **R02 focused local run:** 14/14 scenarios: one genuine invocation of existing TOOL006 **read-only dispatcher preview** and 13 fail-closed negative tests. Rejects old file reuse, witness mismatch, wrong socket, explicit QA incident/unresolved status, failed success claim and replay.
3. **Independent same-sandbox checker:** genuine R02 joined receipt accepted; 13/13 deliberately forged returns rejected (job, route, source/receipt hashes, missing invocation, false QA clearance, false whole-mission GREEN, forged authority/native/worker claims). Code does not import the checker-under-test.
4. **Sealed source clean extraction:** 14/14 fresh isolated scenarios and 13/13 forged-return detections again, using a self-contained copied R01 source snapshot. This is packaging/compatibility test, **not Windows/Grandpa field proof**.
5. **Initial test harness issue:** direct `python -I script.py` omitted adjacent module import path and halted before any TOOL006 execution. Reproduced known isolated-interpreter import semantics, corrected only the disposable test launcher to match the earlier qualified `-I -c sys.path.insert()` approach, then ran in a fresh lab; no product source changed for this launcher issue.

**Evidence semantics:** the original shared dispatcher returned `verified_method_count=0`, `local_qwen_calls=0`, `owner_gate=HOLD`, `final_decision=HOLD_UNPROVEN_ACTION`. The repeat has the *same deterministic original receipt hash* as R01: that does not itself prove fresh execution. The observed **pre/post empty-to-new-file transition** in the same actual invocation is the narrower local causal evidence. No separate Fairy Go worker, character AI, Windows-native process, remote ChatGPT listener or actual customer service ran.

## Specialist relevance and truthful attribution
- **Universe/Mission Control / Mario–Luigi:** actual existing local path preserved and invoked once per scoped positive lab; no alternative dispatch controller.
- **Character Crew:** Jerry's false-GREEN terminology/return review, Tom/Spike's Owner HOLD and authorization fence, Mayya/Donkey negative-path design, Farnsworth second implementation checker, Shaun R-014F OPEN. These are applied specialist *methods*, not autonomous character processes.
- **Fairies:** Source/Evidence Fairy methods applied by file read/hash/source provenance, Archive/Delivery by Library save + readback if performed; original native Fairy workers NOT FIRED. The October 29 actual Evidence Fairy worker receipts remain historical and separate.
- **Marusya:** record changed seam and exact next target to original TOOL006 home without rewriting protected CURRENT. Dobby/Gertruda/Bone Smuggler capture reuse signal; no Bone/XP minted.

## Honest return / traffic lights
- 🟢 **LOCAL FIX PASS:** reproduction before, repaired narrow positive/negative, second-checker, clean extraction.
- 🟡 **CANDIDATE:** no live source overwrite and no current installed-tool compatibility field check; local witness is not tamper-proof authentication.
- 🟠 **R-014F OPEN:** natural unprompted chat→TOOL006 activation and connected authenticated Owner ingress remain unproven. R02 does NOT fix cross-chat memory.
- 🟣 **OWNER HOLD:** protected sources, installed Skills, native Windows/Android/Grandpa changes, signing/remote/auth credentials, cloud writes, paid services, release. Bone Museum BN-006 stays parked; Warehouse cannot self-promote.

**GPOS OPINION:** 🟢 approve R02 as a **local corrected source candidate**, 🟠 overall runtime incomplete.  
**DM OPINION:** agrees for narrowly verified source, 🟡 for operational readiness. The next useful proof is a genuine supported Windows/native entrypoint with authorized origin, not more isolated synthetic gates.

## Marusya KEEP / NEW / HOLD / NEXT
- KEEP: protected original TOOL006, R01 source and evidence, Oct29 Sanity/Truthglass records, Atlas/Plumbing/warehouse/museum identity, source custody and Owner gates.
- NEW: R02 source-only correction, reproduced R01 false-pass incident, fresh 14-case local proof, independent 13-mutation checker, clean package proof and exact before/after diff.
- HOLD: install, source promotion into resident TOOL006, independent agent/worker claims and R-014F closure.
- NEXT: before any production promotion, qualify real Windows isolated-interpreter host **and** authenticated supported entrypoint; test the actual current job through the receiving-side return, including an old-receipt replay. In a genuinely fresh chat, test whether this correction is naturally retrieved rather than requiring Owner reminder.
- OWNER ACTION: **none** for this preserved local fix. Protected promotion requires a separate exact change approval.

### 🦴 BONE WATCH / MINING FINDINGS
Strengthens existing Sanity / One-Lego / A08-A09 / §31B.2: **valid source and receipt hashes do not prove same-job execution**. A causal pre/post witness plus incident check must precede bounded local PASS; proof is still not authentication. Dedupe/appraise using existing TOOL007; no fabricated new Bone or XP.
