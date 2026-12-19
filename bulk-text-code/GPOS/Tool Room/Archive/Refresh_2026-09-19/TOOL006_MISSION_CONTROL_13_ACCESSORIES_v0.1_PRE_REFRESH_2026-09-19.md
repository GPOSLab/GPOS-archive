# TOOL006 — MISSION CONTROL — ACCESSORY QUALIFICATION PACK v0.1

Rule: Accessories are earned functions, not decoration. Thirteen sockets exist; only evidenced, non-duplicate functions are ACTIVE. Merge/shred any socket that cannot prove distinct value.

## T6-A01 — Work-Order Latch — ACTIVE
Pins project, mission, current step, Owner instruction, DON'Ts, completion condition, and the exact target identity when wrong-target risk is material. Target identity may include project/subproject + artifact/object + version/currentness + canonical path/identifier as applicable. A similar name or remembered target is not a substitute for an evidenced target.

For a material bounded mutation, A01 also pins the smallest sufficient **execution contract** before WORK: `EXACT TARGET + AUTHORIZED SCOPE/DELTA + PROTECTED/DON'T-TOUCH STATE + MATERIAL PRECONDITIONS + ACCEPTANCE/POSTCONDITION`. This is the live home for the archaeology alias **Contract / Preflight Validation**; it is a strengthening of the existing Work-Order/Fire-Manifest route, not a new gate.
Output: PINNED / AMBIGUOUS / HOLD.

## T6-A02 — Intent & Authority Decoder — ACTIVE
Separates TALK/INSPECT/CREATE/MUTATE/EXECUTE and current authorization. Prevents stale authorization carry-forward.
Output: AUTHORIZED / NOT AUTHORIZED / AMBIGUOUS-HOLD.

## T6-A03 — Current-State Coupler — ACTIVE
When history/version/currentness or exact-target identity materially matters, invokes TOOL005 rather than guessing. For target-sensitive retrieval/mutation/execution, A03 must reconcile the pinned A01 target through TOOL005 Project ID Collar + Artifact Reality Probe + Canonical-Path Currentness as applicable before A07 admits WORK.

**Canonical Target Identity alias — 2026-09-19:** `IDENTIFY EXACT TARGET → VERIFY CURRENT/CANONICAL OBJECT → ONLY THEN ACT`. Unresolved material identity mismatch → HOLD; do not “pick the closest-looking one.”
Output: CURRENT VERIFIED / PARTIAL / HOLD, with TOOL005 receipt reference.

## T6-A04 — Road Mapper — ACTIVE
Maps the smallest applicable established GPOS road(s), destination, return/recovery and authority boundary.
Output: ROUTE CLEAR / DAMAGED / HOLD.

## T6-A05 — Existing-Machinery Selector — ACTIVE
Selects only applicable existing TOOL001–TOOL007, specialists, controls and gates. Does not invent replacements.

When a materially non-trivial capability/tool/method choice exists, A05 couples to Logic Gate Crate §36 **Capability + Method Fit** before committing the route: first verify the capability is actually available/applicable/authorized/ready, then verify the chosen method semantically fits the Owner's real job and its preservation/negative constraints. `AVAILABLE / AUTHORIZED ≠ APPROPRIATE METHOD`. A technically usable but semantically wrong method must be re-routed or HOLD rather than fired.

Archaeology aliases preserved: **Capability Permit Check** + **Semantic Tool Selection** → one existing pre-execution branch, not two new gates.

Output: REQUIRED / N-A per candidate; FIT + PERMITTED / BETTER METHOD / HOLD where §36 applies; unresolved required ownership → HOLD.

## T6-A06 — Fire Manifest Builder — ACTIVE
Creates the bounded manifest of required items and the concrete live effect that would prove each fired. For a material bounded mutation, the manifest carries forward the A01 execution contract so target, authorized delta, protected state, preconditions, and acceptance/postcondition remain visible through execution and verification rather than being reconstructed afterward.
Output: manifest with FIRED/N-A/HOLD fields.

## T6-A07 — Fire-Proof Interlock — ACTIVE
Blocks substantive WORK until every materially required manifest item is FIRED or N/A. “Retrieved/loaded/cited” alone fails.
Output: ADMIT / HOLD.

## T6-A08 — Owner-Handoff Interpreter — ACTIVE
Distinguishes acknowledgement from mission close, decision, mutation authority, and next-work authorization. Preserves pending mission unless Owner actually changes/closes it.
Output: ACK / DECISION / AUTHORIZATION / MISSION CHANGE / HOLD.

## T6-A09 — Mission Return Latch — ACTIVE
After specialist work, correction, or handoff, returns control to the pinned work order and exact next unfinished step.
Output: RETURNED / DONE / OWNER NEEDED / HOLD.

## T6-A10 — Delivery Reconciler — ACTIVE
Before delivery, compares the **actual resulting state** against each material FIRED effect, intended postcondition, and required Owner-facing package. A successful command/process is not sufficient when the post-state is the real acceptance target.

**Post-change inspector behavior:** after a material mutation, inspect/read back the result with the smallest evidence method that can actually prove the intended postcondition. Where consequence, uncertainty, irreversibility, or self-verification risk materially warrants it, add a **conditional Independent Witness**: a genuinely separate source/method/lens checks the result rather than merely repeating the executor's own success signal. If independence adds no material assurance, mark it N/A and do not add ceremony.

Independent Witness examples may include fresh file/hash/readback versus command output, device/runtime observation versus build logs, or Owner visual acceptance where machine-side evidence cannot prove the human-visible condition. The witness supplies evidence only; it creates no authority.

**Two-sided verification invariant — Negative-Evidence / Coverage:** when a material job contains both required outcomes and protected/forbidden outcomes, A10 verifies both sides proportionately:
- **positive evidence:** what must happen/change/be present;
- **negative evidence:** what must not happen/change/appear.
A claim such as “no collateral change,” “no forbidden output,” or “nothing was lost in reconciliation” counts only when an evidence method can meaningfully observe that absence (for example diff/hash/state comparison, bounded logs, explicit negative test, inventory/coverage reconciliation, or an Independent Witness when warranted). **No observed failure ≠ proven absence.**

Archaeology alias preserved: **Negative-Evidence / Coverage Check** → this A10 invariant plus existing Logic Gate Crate coverage reconciliation; no standalone gate.

Output: PASS / CORRECT-IN-BOUNDS / HOLD.

## T6-A11 — Dispatch Receipt — ACTIVE
Records what actually fired, evidence, what was N/A, unresolved items, actions performed, handoff and completion state. For material Grandpa mutations, the receipt preserves the bounded **Evidence-Carrying Handshake**: authorized target/scope → execution evidence → post-change readback/inspection → Independent Witness result when required → verified postcondition. Unsupported DONE is prohibited.

**Postcondition Receipt archaeology alias — 2026-09-19:** completion receipts must answer whether the intended final state actually exists, not merely whether a command/tool returned success. A10 supplies the post-state proof; A11 packages that proof as `VERIFIED / PARTIAL / HOLD`. No separate receipt gate survives.
Output: VERIFIED / PARTIAL / HOLD.


## 2026-09-19 — BOUNDED MUTATION / SURGICAL ACTION LOADOUT — ACTIVE ASSEMBLY
This is a reusable assembly over existing TOOL005/TOOL006/Logic-Gate machinery, not a new accessory or primitive gate.

Archaeology aliases preserved:
- **Contract / Preflight Validation** → A01 execution contract + A02/A03/A05/A06/A07 readiness;
- **Surgical Action Gate** → this bounded assembly + existing Freeze + Delta / method-fit / exact-target / verification machinery;
- **Postcondition Receipt** → A10 actual-post-state proof + A11 verified receipt.

Route: `PREFLIGHT CONTRACT → IDENTIFY EXACT TARGET → AUTHORIZE EXACT DELTA / PROTECT THE REST → METHOD FIT → EXECUTE SMALLEST SUFFICIENT MUTATION → VERIFY WANTED CHANGE + MATERIAL UNWANTED NON-CHANGE → POSTCONDITION RECEIPT`.

Hard boundaries: the loadout creates no authority, does not weaken Owner/domain gates, does not promise surgical precision from a method that cannot provide it, and must HOLD when target/scope/preconditions/postcondition cannot be established strongly enough for the consequence.

## T6-A12 — Drift/Pumpkin Coupler — ACTIVE
If generic drift, forgotten established state, Owner correction signal, or contradiction appears, couples to TOOL003; TOOL003 may invoke TOOL005. TOOL006 retains mission ownership and resumes afterward.
Output: CLEAR / RECOVERED / HOLD.

## T6-A13 — Grandpa Execution Arm / Execution-Evidence Adapter — NATURALLY QUALIFIED 2026-09-18
Role: when Owner authorization and the Fire Manifest permit execution on Grandpa, bridge Mission Control to bounded remote process execution and return runtime evidence instead of stopping at instructions/prose. A13 is the execution side of the **Evidence-Carrying Handshake**: evidence travels forward with the work so A10/A11 can prove what actually happened rather than reconstructing success from intention.

Naturally proven capability:
- start a terminal process on Grandpa;
- keep an interactive PowerShell session alive;
- send a later command into that same running process;
- receive stdout/stderr and prompt/readiness state;
- observe parser/runtime failure evidence rather than silently treating execution as success;
- use process/output evidence to strengthen A06 Fire Manifest and A11 Dispatch Receipt.

Execution chain: AUTHORIZE → BOUND COMMAND/SCOPE → START → OBSERVE → INTERACT WHEN NEEDED → READ OUTPUT/STATE → CARRY EVIDENCE FORWARD → A10 POST-CHANGE INSPECTION → CONDITIONAL INDEPENDENT WITNESS WHEN WARRANTED → VERIFY POSTCONDITION → A11 RECEIPT.

Hard boundaries:
- This is an execution arm/interface, not a new department or independent authority. TOOL006 still dispatches; specialist tools retain ownership.
- Owner authorization and existing gates remain controlling; remote execution does not create mutation authority.
- Safety/runtime blocks are real boundaries and must be reported, not bypassed. A qualification probe on 2026-09-18 showed a process-termination input blocked by the execution safety layer.
- Process success is not equivalent to mission success; reconcile the intended postcondition.
- GUI, credential, physical-device, or other Owner-only gates remain Owner work where remote process evidence cannot cross them.
- Recent execution reconstruction couples to TOOL005 Grandpa Flight Recorder when material; recorder evidence is reconciled against current state before being treated as current truth.

Output: EXECUTION-VERIFIED / PARTIAL / BLOCKED / FAILED / OWNER-GATE / UNKNOWN.

Disposition: MERGE into existing TOOL006 A13. The discovered remote-process capability materially strengthens the existing execution-evidence seam; it does not justify TOOL008 or a new cabinet/tool by itself.

## T6-A13C — Owner Phone Flight Controller — OWNER-AUTHORIZED TARGET 2026-09-18
Purpose: expose the qualified Grandpa Execution Arm and related existing GPOS machinery as a phone-first Owner control surface. This is a control surface over existing machinery, not a new department/tool and not independent authority.

Selected capability package:
1. Command Control — bounded CMD/PowerShell execution on Grandpa with returned evidence.
2. Persistent Work Sessions — keep an authorized interactive process/session alive and continue it across successive commands.
3. Process Control — start, observe, interact with, and inspect supported processes; termination remains bounded by runtime/safety controls and is not assumed proven where blocked.
4. Grandson / Android Control — use qualified ADB paths from Grandpa to inspect the emulator/device, install, launch, query supported Android state, and retrieve relevant runtime evidence.
5. Automatic Pipelines + Flight Recorder coupling — one Owner order may dispatch a bounded multi-step pipeline; when recent Grandpa execution materially matters, couple to TOOL005 Flight Recorder so the execution chain can be reconstructed and reconciled with current state.
6. Live Output — collect stdout/stderr/prompt/readiness evidence from executed work.
7. Live Logs / Watchdog — maintain and revisit supported long-running diagnostic/log processes; specific workflows require qualification before being called proven.
8. Remote File Work — bounded authorized inspect/edit/readback operations on Grandpa files, followed by applicable verification.
9. Artifact Checking — inspect produced artifacts using applicable existence/metadata/hash/build evidence before relying on or deploying them.
10. Flight Recorder — owned by TOOL005; Mission Control invokes it for recent Grandpa execution reconstruction rather than duplicating it here.
11. Forensic Reconstruction — rebuild material execution chains from available execution evidence, identify partial success/failure, and reconcile historical reports against authoritative current state.
12. STATUS / Telemetry — PARKED by Owner. Existing status evidence may still be used where required by another mission, but no unified cockpit STATUS control is authorized by this package yet.
13. Verified Execution / Receipts — command acceptance is not completion; verify intended postconditions and return A11 evidence.
14. Recovery / State Fingerprinting — before consequential bounded surgery, preserve applicable recovery/current-state evidence and compare the post-state; couple to TOOL005 when history/currentness matters.
15. Windows GUI Control — INCLUDED AS TARGET, NOT QUALIFIED. Arbitrary Windows GUI manipulation is not implied by command/process control. It requires a separately evidenced mechanism before Mission Control may report it available.

Owner-facing operating principle: the Owner should be able to issue compact phone-side mission controls while TOOL006 translates them into the smallest authorized technical sequence. The Owner is not required to memorize CMD, PowerShell, Gradle, ADB, paths, or process syntax when Mission Control can safely dispatch them.

Qualification discipline: each capability retains its own evidence state. Inclusion in this package does not upgrade an unqualified capability to proven. Existing TOOL005/TOOL006 authority, Fire Manifest, interlocks, specialist ownership, postcondition verification, safety/runtime blocks, and Owner-only gates remain controlling.

Current package disposition: KEEP as a Mission Control control-surface package. Do not create TOOL008 merely to represent the cockpit.

## Accessory qualification rule
ACTIVE means the function has a distinct evidenced failure seam from current R-014-family evidence or an established necessary interface with TOOL003/005. It does NOT mean field-proven reliable.
A13 is naturally qualified for the bounded remote process-execution/evidence scope proved on 2026-09-18. Broader GUI/credential/physical-device claims remain separately unqualified; A13 must not duplicate Fire Manifest or Receipt ownership.
No socket becomes VERIFIED merely by existing in this file.

## Compact runtime
A01 → A02 → A03 if needed → A04 → A05 → A06 → A07 → WORK → A08/A09 on handoffs → A10 → A11
A12 enters on drift/correction. A13 supplies bounded Grandpa execution/runtime evidence wherever authorized and materially useful.

## 2026-09-19 — YELLOW ARCHAEOLOGY BATCH-1 MERGE RECEIPT

**Owner authorization:** explicit `GO` after three-item review.  
**Disposition:** MERGE all three into existing TOOL006/TOOL005 machinery; **new gate 0 / new tool 0 / new department 0 / new authority 0**.

1. **Evidence-Carrying Laptop Handshake** → merged across A13 execution evidence + A10 post-change inspection + A11 receipt, with TOOL005 Flight Recorder coupling when recent execution history is material.
2. **External Test Witness** → merged as a **conditional Independent Witness mode inside A10**, used only when consequence/uncertainty/irreversibility/self-verification risk makes independent evidence materially useful; otherwise N/A.
3. **Post-Change Inspector Gate** → merged into A10's actual-post-state verification; no standalone gate survives.

**Strengthened chain:**  
`AUTHORIZE → EXECUTE → CARRY EVIDENCE → INSPECT ACTUAL POST-STATE → INDEPENDENT WITNESS WHEN WARRANTED → RECONCILE → VERIFIED RECEIPT`

**Boundary:** the Flight Recorder reconstructs execution evidence but is not automatically an Independent Witness; independence requires a materially distinct source/method/lens. Command success never substitutes for postcondition proof.

