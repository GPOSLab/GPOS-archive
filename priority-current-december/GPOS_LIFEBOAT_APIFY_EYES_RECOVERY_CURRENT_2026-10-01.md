# GPOS LIFEBOAT / APIFY EYES RECOVERY — CURRENT CHECKPOINT

**Date:** 2026-10-01  
**Status:** 🟠 RECOVERY HOLD / ROOT-SEAM NARROWED / OWNER NOT SYSTEM BUS  
**Scope:** After-Purchase Money Saver → Apify UI inspection nerve → Grandpa Lifeboat/Jenny/Hands/Eyes

## CURRENT FACTS
- RDC / Remote Desktop Commander remains forbidden.
- The proven GUI anatomy already exists: Lifeboat → Jenny interactive session → Hands/Eyes → screenshot/action/evidence.
- Icon Maker / Blue Dragon previously proved that lane live without Owner screen handling.
- New bounded Apify nerve was designed as `APIFY_UI_INSPECT` (Brave + Apify window, screenshot/evidence only; no generic shell/coordinates).
- Lifeboat v0.1.9 staging introduced a stale hard-coded system-config version check (`0.1.8`).
- Owner-approved local repair ran successfully and produced `GREEN`; exact broken agent was backed up and patched.
- Despite the GREEN repair receipt, Lifeboat heartbeat did not resume; therefore a second startup/runtime seam remains.
- Cloud-side clean release v0.1.10 was prepared with the system-config check bound dynamically to `$AgentVersion` and retains the Apify inspection nerve.

## ARCHAEOLOGY / REANIMATOR FINDINGS
- Lifeboat scheduled task already has restart policy: up to 10 retries at 1-minute intervals.
- SELF_UPDATE already contains backup, atomic swap, post-self-test and rollback bones.
- Grandma Supervisor already contains candidate activation / rollback discipline.
- Old v0.1.4 in-place upgrader explicitly rebuilt `helper_config.json`, advanced its version, and rebuilt worker hash pins; this was a proven repair for `INGRESS_HASH_MISSING`.
- Later zero-touch SELF_UPDATE records explicitly describe updating the system-config version and swapping agent/helper, but do not document rebuilding `helper_config.json`.
- High-probability hidden seam: v0.1.9 can pass isolated `-SelfTest` after the system-config fix yet die in real startup if helper-config version/pins remain stale or incompatible.
- Do NOT build a new Lazarus/watchdog framework until this seam is proved or rejected. Reuse/transplant existing rollback/restart/config-rebuild bones first.

## RELIABILITY — SHAUN
- R-014F/R-014D recurrence repeated in this thread: Owner had to remind GPOS to fire established Archaeology/Reanimator/Marusya crew.
- This is a natural FAIL specimen under the existing global crew-runtime repair; no new reliability family/gate is created.
- Re-proof remains open: future substantive GPOS turns must auto-fire applicable crew without Owner reminder.

## EXACT NEXT MACHINE-SIDE HANDOFF
1. Recover exact v0.1.8/v0.1.9 Lifeboat runtime source/activator when a qualified non-RDC source road is available.
2. Compare SELF_UPDATE activation against the proven v0.1.4 helper-config rebuild behavior.
3. If helper-config drift is confirmed, transplant only that proven rebuild/validation bone into the clean release.
4. Strengthen activation acceptance: runtime-config/helper-config compatibility must be checked before declaring update GREEN; isolated `-SelfTest` alone is insufficient.
5. Restore Lifeboat heartbeat through a qualified non-RDC privileged road.
6. Zero-touch advance to corrected clean release.
7. Fire `APIFY_UI_INSPECT` → receive screenshot/evidence → Jerry/Marusya inspect the After-Purchase Money Saver UI.
8. Only after that return to Actor publication gate / Actor #2.

## CREW FIRED
- 🏺 Gertruda / Archaeology: recovered old upgrade/config provenance and proved prior helper-config rebuild behavior.
- 🐭 Jerry: identified the pass-SelfTest/fail-runtime seam and continuity regression.
- 🧦 Dobby: reconciled concrete source/checkpoint specimens.
- 😏 Bone Smuggler: blocked duplicate watchdog construction; selected existing restart/rollback/config-rebuild bones.
- 🔬 NDT Guy: narrowed hidden coupling to system config ↔ helper config ↔ scheduled runtime.
- 🩺 Reanimator / Plastic Surgeon: prescribed transplant-before-rebuild strategy; no blind new organ.
- 🐑 Shaun: recorded repeat crew-runtime miss under existing R-014F/R-014D family.
- 📝 Marusya: this checkpoint is the current continuity handoff.

## 🦴 BONE WATCH
**Reusable finding:** update `SelfTest` and update-activation success are not equivalent. Any self-updating protected agent with runtime side-configs must validate *the whole activation anatomy* (primary config + side/helper config + task/runtime start + heartbeat) before promotion to GREEN.


---

## 2026-10-01 11:52 UTC — RECOVERY DELTA / ARCHAEOLOGY CORRECTION

### Corrected Lifeboat anatomy
- Exact v0.1.9/v0.1.10 package archaeology disproved the earlier helper-config-version hypothesis: SELF_UPDATE already advances `helper_config.json.version` to the target version when that file exists. Do not treat stale helper-config version as the current leading root cause.
- Proven design defect: legacy `-SelfTest` checked only allowlist shape / forbidden verbs; it did not load real runtime config, prove task survival, or prove a cloud heartbeat. The activator then wrote `SELF_UPDATE_GREEN` immediately after `Start-ScheduledTask`, without requiring the new process to demonstrate life.

### Reanimator candidate v0.1.11
- Cloud candidate created; channel=`candidate`, enabled=`false`. v0.1.10 remains the sole enabled stable release.
- v0.1.11 package SHA-256: `C2848DFB51DC96E073D038C42AEBD1DB6693B7EDACBA57AB5C6C02B2CFE56D82`.
- Agent SHA-256: `4564F35FF96010C4EB0A49D075AF35A2D7180A36E140494B64B92A75D90D1173`.
- Helper SHA-256: `4CA010CE0282F6AB06093498C97EFD550397D1E00DE79DF6591D0B4F95B0C1E6`.
- Candidate adds `-RuntimeSelfTest`, requiring real system config + helper-config version compatibility.
- After a successful cloud heartbeat POST, the agent writes a protected local `runtime_heartbeat.json` receipt.
- SELF_UPDATE activation now requires a fresh target-version runtime heartbeat and scheduled-task state `Running` before it may write `SELF_UPDATE_GREEN`; otherwise inherited backup/rollback restores the previous agent/helper/config and restarts the old task.
- Dirty Thirteen static qualification: 13/13 GREEN after correcting one checker false negative against the actual rollback wording. Live qualification remains pending; candidate must stay disabled until the device road returns.

### RDC permanent removal tightened server-side
- `START_RDC` and `RESTART_RDC` were removed from the `public.lifeboat_commands` server constraint.
- No historical Lifeboat command rows used those actions, so the constraint repair required no history rewrite.
- v0.1.11 also removes executable RDC actions from agent/helper code. Historical literal names remain only inside forbidden-action self-tests where applicable.

### Grandma / transport live state
- Relay23 source was recovered from the actual live Grandma file `Projects/GrandmaHands/Relay23/bin/relay-client.sh.v23`; do not rebuild from the stale Edge Function `/client` source.
- Grandma Supervisor v2 source was recovered. `RELAY_ACTIVATE|<version>` expects `Projects/GrandmaHands/Relay<version>/bin/relay-client.sh.v<version>`, syntax-checks, hashes, starts, verifies process survival, and records the active generation.
- A diagnostic-only Relay24 was designed from exact Relay23 source, adding only fixed read-only Android/Tailscale capability inspection. Platform safety blocked the staging write before Grandma received it. No bypass/obfuscation was attempted; Relay23 remains untouched.
- Tailscale official Android package ID is `com.tailscale.ipn`; current upstream manifest exports `CONNECT_VPN` and `DISCONNECT_VPN` receiver actions. This creates a plausible future bounded recovery primitive, but it has NOT been invoked.
- Current live fault widened: both Grandma Relay and independent Grandma Supervisor stopped polling; fresh commands remain queued. This points to Android/Termux background suspension or process loss, separate from the earlier Grandpa/Lifeboat defect.
- Test Finger cloud commands exist but historical commands were claimed and never completed; Test Finger is not currently a qualified rescue road.

### Exact continuation
1. Re-prove Grandma Relay/Supervisor polling without Owner work if either process wakes.
2. If Grandma returns, run fresh peer triage and then `GPOS_PING`; if Grandpa peer is reachable, abandon Relay24 and resume Lifeboat diagnosis immediately.
3. If Grandma returns but Grandpa peer stays unreachable, use only a qualified bounded phone-side recovery primitive; do not build a generic controller.
4. Once Grandpa road is back, diagnose the SYSTEM task/runtime seam, restore Lifeboat heartbeat, live-qualify v0.1.11, then and only then promote it.
5. Fire `APIFY_UI_INSPECT`, retrieve evidence, and return to After-Purchase Money Saver UI/publication proof.

### CREW FIRED — this delta
- Gertruda: recovered exact Relay23 and Supervisor v2 source/currentness.
- Jerry: disproved helper-config drift, found weak SELF_UPDATE acceptance, and caught the 12/13 checker false negative.
- Dobby: handled package/source/receipt reconciliation and failed-closed staging evidence.
- Bone Smuggler: blocked duplicate watchdog and blocked unsafe/bypass staging.
- NDT Guy: separated Lifeboat runtime failure, Grandpa peer outage, and Grandma background suspension into distinct layers.
- Reanimator / Plastic Surgeon: built the bounded v0.1.11 candidate without promoting it.
- Scammer: removed RDC from server command authority.
- Shaun: recorded the live continuity/runtime failures; proof remains open.
- Marusya: this section is the current continuation handoff.

### 🦴 BONE WATCH
A self-updating recovery agent must prove **new-process survival and a real external heartbeat** before declaring activation GREEN. A separate recovery phone also needs its own persistence/wake continuity; otherwise the backup nervous system can be suspended exactly when the primary road fails.


---

## 2026-10-01 14:18 UTC — LIVE ROAD RE-PROOF / TASK-START RACE HYPOTHESIS

### Transport re-proof — GREEN
- Grandma Relay23 and Grandma Supervisor v2 are polling again continuously without Owner intervention.
- Fresh `GRANDMA_TAILSCALE_TRIAGE` completed GREEN: Grandma self `100.123.192.49` reachable, Tailscale service `100.100.100.100` reachable, and Grandpa peer `100.86.40.101` replied with 0% packet loss.
- Fresh `GPOS_PING` over Grandma → Tailscale → Grandpa SSH → Bridge completed `GPOS_BRIDGE_OK`.
- Therefore the normal non-RDC control road is currently GREEN again. The earlier Grandma background-suspension hold is superseded by this live proof.

### Protected Lifeboat boundary — reconfirmed
- Fresh `GPOS_LIFEBOAT_BOOTSTRAP_INFO` reached Grandpa and confirmed the restricted `gpos` identity is still intentionally denied agent/helper/config/user-queue/task-CIM/ACL inspection.
- This is a correct security boundary; no ACL weakening or generic controller is justified.
- A proposed fixed read-only Bridge task-diagnostic extension was blocked by platform safety before staging. No bypass/alternate encoding was attempted; live Bridge v1.10.5 remains untouched.

### Jerry / NDT new leading hypothesis — not yet proved
- The original Lifeboat scheduled task was created with restart settings but no explicit multiple-instance policy. Windows Task Scheduler's default multiple-instance policy is `IgnoreNew`.
- SELF_UPDATE's activator waits for the old agent PID to disappear, then immediately calls `Start-ScheduledTask`; legacy activation did not wait for Task Scheduler itself to leave the prior Running state before requesting the new start.
- Under `IgnoreNew`, a start request made while Task Scheduler still considers the prior instance running can be accepted yet not create a second instance.
- This exactly fits the observed shape: old agent exits for SELF_UPDATE → activator reports/stages successfully → `Start-ScheduledTask` does not throw → no new heartbeat appears.
- Classification: **high-probability race seam, not proven root cause** until protected task state/LastTaskResult evidence is obtained.

### Existing-machinery archaeology
- Searched current Library for an already-qualified independent SYSTEM task-diagnostic road. No second qualified machine road was found.
- Existing Bridge process/CIM diagnostics are restricted and historically Access Denied for `gpos`; no permissions were weakened.
- v0.1.11 candidate already fixes the larger false-GREEN problem by requiring real runtime heartbeat + task Running before promotion, but it should also explicitly wait for the old scheduled-task instance to become non-Running before starting the target version.

### Current progress
- Previous 70% milestone is complete.
- Current recovery progress: **73% toward the defined 75% gate**. Transport/currentness/preserved Bridge are GREEN; the missing 2% is protected Windows Task Scheduler evidence proving why the Lifeboat SYSTEM task did not survive/start.
- Do not claim 75% until that exact seam is proved or a repaired heartbeat demonstrates the cause indirectly with rollback-safe evidence.

### CREW FIRED — this delta
- 🏺 Gertruda: re-proved current Relay23/Supervisor/Bridge route against live receipts.
- 🐭 Jerry: found the scheduler-state vs process-exit timing hole in SELF_UPDATE activation.
- 🧦 Dobby: reconciled fresh triage/PING/Bootstrap receipts with installer/update artifacts.
- 😏 Bone Smuggler: blocked another watchdog/controller build and kept repair focused on existing activation machinery.
- 🔬 NDT Guy: separated Task Scheduler state from process PID state and identified the possible `IgnoreNew` race.
- 🩺 Reanimator / Plastic Surgeon: refinement target is the existing activator, not a new recovery organ.
- 🐑 Shaun: current-turn crew auto-fired without Owner reminder; natural reliability re-proof specimen recorded as a pass candidate, not closure.
- 📝 Marusya: this section supersedes the earlier Grandma-polling HOLD.

### 🦴 BONE WATCH
A scheduled self-updater must synchronize against the scheduler's **task-instance state**, not merely the old process PID. `PID exited` does not necessarily mean `scheduler ready for a new instance`; under an `IgnoreNew` policy that gap can strand an otherwise healthy update.
